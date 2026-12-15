# Pour lancer l’API, exécuter main.py.
import json
from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Lock
from typing import Annotated

import duckdb
from fastapi import Body, FastAPI, HTTPException, Query

from import_duckdb import import_experiment


DATABASE_PATH = Path(__file__).with_name("binscale.duckdb")
# Un seul accès à la base à la fois.
_database_lock = Lock()

# Filtres par expérience et par service.
ExperimentFilter = Annotated[list[str] | None, Query()]
ServiceFilter = Annotated[list[str] | None, Query()]


app = FastAPI(
    title="BinScale experiments API",
    description="Consultation des expérimentations et de leurs séries temporelles.",
    version="0.1.0",
)


@app.get("/")
def accueil() -> dict[str, str]:
    return {"message": "ça marche"}


def _selection(
    experiment_ids: list[str] | None, service_names: list[str] | None
) -> tuple[list[str], list]:
    # Préparer les filtres SQL.
    clauses = []
    parameters = []
    if experiment_ids:
        clauses.append("experiment_id IN (SELECT unnest(?))")
        parameters.append(experiment_ids)
    if service_names:
        clauses.append("service_name IN (SELECT unnest(?))")
        parameters.append(service_names)
    return clauses, parameters


def _rows(connection, sql: str, parameters: list) -> list[dict]:
    result = connection.execute(sql, parameters)
    # Convertir chaque ligne en dictionnaire.
    columns = [column[0] for column in result.description]
    return [dict(zip(columns, row)) for row in result.fetchall()]


@app.get("/api/v1/experiments")
def list_experiments() -> list[dict]:
    with _database_lock, duckdb.connect(str(DATABASE_PATH), read_only=True) as db:
        return _rows(
            db,
            "SELECT experiment_id, name, start_at, end_at, duration_seconds "
            "FROM experiments ORDER BY start_at NULLS LAST, experiment_id",
            [],
        )


@app.get("/api/v1/services")
def list_services(experiment_ids: ExperimentFilter = None) -> list[dict]:
    clauses, parameters = _selection(experiment_ids, None)
    where = " WHERE " + " AND ".join(clauses) if clauses else ""
    with _database_lock, duckdb.connect(str(DATABASE_PATH), read_only=True) as db:
        return _rows(
            db,
            "SELECT DISTINCT experiment_id, service_name FROM measurements"
            + where + " ORDER BY experiment_id, service_name",
            parameters,
        )


@app.get("/api/v1/metrics")
def list_metrics(
    experiment_ids: ExperimentFilter = None,
    service_names: ServiceFilter = None,
    search: str | None = None,
) -> list[dict]:
    clauses, parameters = _selection(experiment_ids, service_names)
    if search:
        clauses.append("contains(lower(metric_name), lower(?))")
        parameters.append(search)
    where = " WHERE " + " AND ".join(clauses) if clauses else ""
    with _database_lock, duckdb.connect(str(DATABASE_PATH), read_only=True) as db:
        return _rows(
            db,
            "SELECT DISTINCT experiment_id, service_name, metric_name, source_section "
            "FROM measurements" + where
            + " ORDER BY metric_name, source_section, experiment_id, service_name",
            parameters,
        )


@app.get("/api/v1/series")
def get_series(
    metric_name: str,
    experiment_ids: ExperimentFilter = None,
    service_names: ServiceFilter = None,
    source_section: str | None = None,
    start: datetime | None = None,
    end: datetime | None = None,
    limit: Annotated[int, Query(ge=1, le=10000)] = 1000,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> dict:
    clauses, parameters = _selection(experiment_ids, service_names)
    clauses.append("metric_name = ?")
    parameters.append(metric_name)
    for clause, value in (
        ("source_section = ?", source_section),
        ("timestamp >= ?", start),
        ("timestamp <= ?", end),
    ):
        if value is not None:
            clauses.append(clause)
            parameters.append(value)
    where = " WHERE " + " AND ".join(clauses)

    with _database_lock, duckdb.connect(str(DATABASE_PATH), read_only=True) as db:
        # Compter les points avant la pagination.
        total = db.execute(
            "SELECT count(*) FROM measurements" + where, parameters
        ).fetchone()[0]
        points = _rows(
            db,
            "SELECT experiment_id, service_name, timestamp, metric_name, value, "
            "source_section, dimensions FROM measurements" + where
            + " ORDER BY timestamp, experiment_id, service_name, source_section, "
            "dimensions, value LIMIT ? OFFSET ?",
            [*parameters, limit, offset],
        )
    # Décoder les dimensions au format JSON.
    for point in points:
        point["dimensions"] = json.loads(point["dimensions"])
    return {"total": total, "limit": limit, "offset": offset, "points": points}


@app.post("/api/v1/experiments/import")
def upload_experiment(
    filename: str,
    content: Annotated[bytes, Body(media_type="application/octet-stream")],
) -> dict:
    if (
        any(character in filename for character in '/\\:<>|?*"')
        or not Path(filename).stem
        or Path(filename).suffix.lower() != ".json"
    ):
        raise HTTPException(422, "Indique un nom de fichier JSON.")
    # Enregistrer le fichier le temps de l’import.
    with TemporaryDirectory() as directory:
        source = Path(directory) / filename
        source.write_bytes(content)
        try:
            with _database_lock:
                return import_experiment(source, DATABASE_PATH)
        except ValueError as error:
            raise HTTPException(422, str(error)) from error
