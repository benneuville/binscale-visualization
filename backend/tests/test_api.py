import json
import tempfile
import unittest
from pathlib import Path

import api
from import_duckdb import import_experiment, initialize_database


class ApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)
        self.original_database_path = api.DATABASE_PATH
        api.DATABASE_PATH = self.root / "api.duckdb"
        initialize_database(api.DATABASE_PATH)

        self.source_path = self.root / "experiment-api.json"
        self.source_path.write_text(
            json.dumps(
                {
                    "prometheus_data_by_group": {
                        "service-a": [
                            {
                                "timestamp": "2026-10-27T15:15:23",
                                "lag": 2,
                            },
                            {
                                "timestamp": "2026-10-27T15:15:24",
                                "lag": 3,
                            },
                        ]
                    }
                }
            ),
            encoding="utf-8",
        )
        import_experiment(self.source_path, api.DATABASE_PATH)

    def tearDown(self) -> None:
        api.DATABASE_PATH = self.original_database_path
        self.temporary_directory.cleanup()

    def test_metric_search_filtering_and_paginated_series(self) -> None:
        services = api.list_services(experiment_ids=["experiment-api"])
        self.assertEqual(
            services,
            [{"experiment_id": "experiment-api", "service_name": "service-a"}],
        )

        metrics = api.list_metrics(
            experiment_ids=["experiment-api"],
            service_names=["service-a"],
            search="lag",
        )
        self.assertEqual(len(metrics), 1)
        self.assertEqual(metrics[0]["metric_name"], "lag")
        self.assertEqual(metrics[0]["source_section"], "prometheus_data_by_group")

        series = api.get_series(
            metric_name="lag",
            experiment_ids=["experiment-api"],
            service_names=["service-a"],
            limit=1,
            offset=1,
        )
        self.assertEqual(series["total"], 2)
        self.assertEqual(len(series["points"]), 1)
        self.assertEqual(series["points"][0]["value"], 3.0)

    def test_fastapi_openapi_includes_query_routes(self) -> None:
        paths = api.app.openapi()["paths"]
        self.assertIn("/api/v1/experiments/import", paths)
        self.assertIn("/api/v1/metrics", paths)
        self.assertIn("/api/v1/series", paths)


if __name__ == "__main__":
    unittest.main()
