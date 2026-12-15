from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any, Iterator

import duckdb


_INSERT_BATCH_SIZE = 1_000
_MEASUREMENT_COLUMNS = (
    "experiment_id, service_name, timestamp, metric_name, value, "
    "source_section, dimensions"
)


def initialize_database(database_path: Path) -> None:
    database_path = Path(database_path)
    database_path.parent.mkdir(parents=True, exist_ok=True)
    connection = duckdb.connect(str(database_path))
    try:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS experiments (
                experiment_id VARCHAR PRIMARY KEY,
                name VARCHAR NOT NULL,
                start_at TIMESTAMP,
                end_at TIMESTAMP,
                duration_seconds DOUBLE
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS measurements (
                experiment_id VARCHAR NOT NULL,
                service_name VARCHAR NOT NULL,
                timestamp TIMESTAMP NOT NULL,
                metric_name VARCHAR NOT NULL,
                value DOUBLE NOT NULL,
                source_section VARCHAR NOT NULL,
                dimensions JSON NOT NULL
            )
            """
        )
    finally:
        connection.close()


def _parse_timestamp(value: Any, context: str) -> datetime:
    if not isinstance(value, str) or not value:
        raise ValueError(f"Missing timestamp in {context}")
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).replace(
            tzinfo=None
        )
    except ValueError as error:
        raise ValueError(f"Invalid timestamp in {context}: {value!r}") from error


def _numeric_metrics(value: Any, prefix: str = "") -> Iterator[tuple[str, float]]:
    if isinstance(value, dict):
        for key, nested_value in value.items():
            if key in {"id", "rawData", "assignedPartitions"}:
                continue
            name = f"{prefix}.{key}" if prefix else str(key)
            yield from _numeric_metrics(nested_value, name)
    elif isinstance(value, list):
        for index, nested_value in enumerate(value):
            name = f"{prefix}.{index}" if prefix else str(index)
            yield from _numeric_metrics(nested_value, name)
    elif isinstance(value, (int, float)) and not isinstance(value, bool):
        if prefix:
            yield prefix, float(value)


def _measurements(data: dict[str, Any]) -> Iterator[tuple[Any, ...]]:
    for section in (
        "prometheus_data_by_group",
        "consumer_count_samples_by_group",
    ):
        groups = data.get(section, {})
        if not isinstance(groups, dict):
            raise ValueError(f"{section!r} must be an object")
        for service_name, samples in groups.items():
            if not isinstance(samples, list):
                raise ValueError(f"Samples for {service_name!r} must be a list")
            for sample in samples:
                if not isinstance(sample, dict):
                    raise ValueError(f"Sample for {service_name!r} must be an object")
                timestamp = _parse_timestamp(
                    sample.get("timestamp"), f"{section}/{service_name}"
                )
                dimensions = (
                    {"name": sample["name"]}
                    if isinstance(sample.get("name"), str)
                    else {}
                )
                for metric_name, metric_value in _numeric_metrics(sample):
                    yield (
                        service_name,
                        timestamp,
                        metric_name,
                        metric_value,
                        section,
                        json.dumps(dimensions, ensure_ascii=False),
                    )

    events_by_group = data.get("consumer_latency_events", {})
    if not isinstance(events_by_group, dict):
        raise ValueError("'consumer_latency_events' must be an object")
    for service_name, consumers in events_by_group.items():
        if not isinstance(consumers, dict):
            raise ValueError(f"Consumers for {service_name!r} must be an object")
        for consumer_id, events in consumers.items():
            if not isinstance(events, list):
                raise ValueError(f"Events for {consumer_id!r} must be a list")
            for event in events:
                if not isinstance(event, dict):
                    raise ValueError(f"Event for {consumer_id!r} must be an object")
                timestamp = _parse_timestamp(
                    event.get("insertion_date"),
                    f"consumer_latency_events/{service_name}/{consumer_id}",
                )
                dimensions = {
                    key: value
                    for key, value in event.items()
                    if key not in {"insertion_date", "latency", "process_time"}
                }
                for metric_name in ("latency", "process_time"):
                    metric_value = event.get(metric_name)
                    if isinstance(metric_value, (int, float)) and not isinstance(
                        metric_value, bool
                    ):
                        yield (
                            service_name,
                            timestamp,
                            metric_name,
                            float(metric_value),
                            "consumer_latency_events",
                            json.dumps(dimensions, ensure_ascii=False),
                        )


def import_experiment(source_path: Path, database_path: Path) -> dict[str, Any]:
    source_path = Path(source_path)
    database_path = Path(database_path)
    with source_path.open(encoding="utf-8") as source_file:
        data = json.load(source_file)
    if not isinstance(data, dict):
        raise ValueError("Experiment JSON must contain an object at the root")

    time_range = data.get("analysis_time_range", {})
    if not isinstance(time_range, dict):
        raise ValueError("'analysis_time_range' must be an object")
    start_at = (
        _parse_timestamp(time_range["start"], "analysis_time_range/start")
        if time_range.get("start") is not None
        else None
    )
    end_at = (
        _parse_timestamp(time_range["end"], "analysis_time_range/end")
        if time_range.get("end") is not None
        else None
    )
    duration = time_range.get("duration_seconds")
    if duration is None and start_at is not None and end_at is not None:
        duration = (end_at - start_at).total_seconds()

    initialize_database(database_path)
    connection = duckdb.connect(str(database_path))
    experiment_id = source_path.stem
    batch: list[tuple[Any, ...]] = []
    measurement_count = 0
    try:
        connection.execute("BEGIN TRANSACTION")
        connection.execute(
            "DELETE FROM measurements WHERE experiment_id = ?", [experiment_id]
        )
        connection.execute(
            "DELETE FROM experiments WHERE experiment_id = ?", [experiment_id]
        )
        connection.execute(
            "INSERT INTO experiments VALUES (?, ?, ?, ?, ?)",
            [experiment_id, source_path.name, start_at, end_at, duration],
        )

        for measurement in _measurements(data):
            batch.append((experiment_id, *measurement))
            if len(batch) >= _INSERT_BATCH_SIZE:
                connection.executemany(
                    f"INSERT INTO measurements ({_MEASUREMENT_COLUMNS}) "
                    f"VALUES ({', '.join('?' for _ in range(7))})",
                    batch,
                )
                measurement_count += len(batch)
                batch.clear()

        if batch:
            connection.executemany(
                f"INSERT INTO measurements ({_MEASUREMENT_COLUMNS}) "
                f"VALUES ({', '.join('?' for _ in range(7))})",
                batch,
            )
            measurement_count += len(batch)
        connection.execute("COMMIT")
    except Exception:
        connection.execute("ROLLBACK")
        raise
    finally:
        connection.close()

    return {
        "experiment_id": experiment_id,
        "name": source_path.name,
        "measurement_count": measurement_count,
    }
