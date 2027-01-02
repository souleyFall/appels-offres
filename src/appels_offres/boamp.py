import json
from typing import Any

import httpx

ADRESSE = "https://boamp-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/boamp/records"


def en_liste(valeur: Any) -> list[Any]:
    if isinstance(valeur, dict):
        return [valeur]
    return valeur


def recuperer(idweb: str) -> dict[str, str]:
    reponse = httpx.get(
        ADRESSE,
        params={"where": f'idweb="{idweb}"', "limit": 1},
        timeout=30,
    )
    reponse.raise_for_status()
    return reponse.json()["results"][0]


def texte_utile(annonce: dict[str, str]) -> str:
    avis = json.loads(annonce["donnees"])["EFORMS"]["ContractNotice"]
    lignes = [
        f"Acheteur : {annonce['nomacheteur']}",
        f"Objet : {annonce['objet']}",
    ]
    for lot in en_liste(avis["cac:ProcurementProjectLot"]):
        projet = lot["cac:ProcurementProject"]
        delai = lot["cac:TenderingProcess"].get("cac:TenderSubmissionDeadlinePeriod")
        lignes.append(projet["cbc:Name"]["#text"])
        if "cbc:Note" in projet:
            lignes.append(projet["cbc:Note"]["#text"])
        if delai:
            lignes.append(f"Date limite : {delai['cbc:EndDate']}")
        else:
            lignes.append("Date limite : absente")
    return "\n".join(lignes)
