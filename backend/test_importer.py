from pathlib import Path

import duckdb

from import_duckdb import import_experiment


def afficher_apercu(base: Path, experiment_id: str) -> None:
    with duckdb.connect(str(base), read_only=True) as connexion:
        experience = connexion.execute(
            """
            SELECT experiment_id, name, start_at, end_at, duration_seconds
            FROM experiments
            WHERE experiment_id = ?
            """,
            [experiment_id],
        ).fetchone()
        lignes = connexion.execute(
            """
            SELECT service_name, timestamp, metric_name, value, source_section
            FROM measurements
            WHERE experiment_id = ?
            ORDER BY timestamp, service_name, source_section, metric_name, value
            LIMIT 10
            """,
            [experiment_id],
        ).fetchall()

    print("\nAperçu de la table experiments")
    if experience is None:
        print("  Aucune expérimentation trouvée.")
    else:
        print("  Identifiant | Fichier | Début | Fin | Durée (s)")
        print("  " + " | ".join(str(champ) if champ is not None else "—" for champ in experience))

    print("\nAperçu de la table measurements")
    if not lignes:
        print("  Aucune mesure enregistrée pour cette expérimentation.")
        return

    print("  Microservice | Horodatage | Métrique | Valeur | Bloc JSON")
    for service, timestamp, metrique, valeur, section in lignes:
        print(f"  {service} | {timestamp} | {metrique} | {valeur} | {section}")


if __name__ == "__main__":
    dossier = Path(__file__).resolve().parent
    source = dossier.parent / "data_sample" / "27-10-sample-example.json"
    # DuckDB crée ce fichier s'il n'existe pas et y enregistre les mesures importées.
    base = dossier / "binscale.duckdb"

    print(f"Import de {source.name} dans {base.name} en cours…", flush=True)
    resultat = import_experiment(source, base)
    print(f"Import terminé. {resultat['measurement_count']:,} mesures enregistrées.")
    afficher_apercu(base, resultat["experiment_id"])
