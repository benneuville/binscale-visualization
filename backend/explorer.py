"""Affiche la structure du fichier JSON d’exemple."""
import json
from pathlib import Path


def decrire(valeur):
    """Résumé court d'une valeur (type + taille ou exemple)."""
    if isinstance(valeur, dict):
        return f"dict ({len(valeur)} clés)"
    if isinstance(valeur, list):
        return f"list ({len(valeur)} éléments)"
    return f"{type(valeur).__name__} = {valeur!r}"[:80]


def explorer(valeur, nom="racine", niveau=0, max_niveau=5, max_cles=30):
    indent = "    " * niveau
    print(f"{indent}{nom}: {decrire(valeur)}")

    if niveau >= max_niveau:
        return

    if isinstance(valeur, dict):
        cles = list(valeur.keys())
        for cle in cles[:max_cles]:
            explorer(valeur[cle], str(cle), niveau + 1, max_niveau, max_cles)
        if len(cles) > max_cles:
            print(f"{indent}    ... et {len(cles) - max_cles} autres clés")

    elif isinstance(valeur, list) and valeur:
        # on regarde seulement le premier élément comme exemple
        explorer(valeur[0], "[0]", niveau + 1, max_niveau, max_cles)


if __name__ == "__main__":
    chemin = Path(__file__).resolve().parents[1] / "data_sample" / "27-10-sample-example.json"
    max_niveau = 4
    max_cles = 5

    with open(chemin, encoding="utf-8") as f:
        donnees = json.load(f)

    print("=== Clés principales ===")
    if isinstance(donnees, dict):
        for cle in donnees:
            print(f"- {cle}")
    print()
    print("=== Structure ===")
    explorer(donnees, max_niveau=max_niveau, max_cles=max_cles)

    # Détail complet d'un relevé de prometheus_data_by_group (latency-1)
    print()
    print("=== Clés d'un relevé prometheus (latency-1) ===")
    releve = donnees["prometheus_data_by_group"]["latency-1"][0]
    for cle, valeur in releve.items():
        if isinstance(valeur, dict):
            print(cle, "-> dict avec les clés :", list(valeur.keys()))
        else:
            print(cle, "->", valeur)

    print()
    print("=== Détails des dictionnaires (latency-1, relevé 0) ===")
    print("consumerGroup :", releve["consumerGroup"])
    print("partitionsMetaData['0'] :", releve["partitionsMetaData"]["0"])
    print("consumersMetaData['0'] :", releve["consumersMetaData"]["0"])

    print()
    print("=== Le relevé 100 de latency-2 (propagatedMetaData) ===")
    autre = donnees["prometheus_data_by_group"]["latency-2"][100]
    print("propagatedMetaData :", autre["propagatedMetaData"])

    print()
    print("=== rawData identique au relevé ? ===")
    for cle in ["wsla", "lag", "dynamicWsla", "totalExternalArrivalRate"]:
        print(cle, releve[cle], releve["rawData"][cle])
