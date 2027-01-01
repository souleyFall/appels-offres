import json

import httpx

ADRESSE = "https://boamp-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/boamp/records"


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
    for lot in avis["cac:ProcurementProjectLot"]:
        projet = lot["cac:ProcurementProject"]
        delai = lot["cac:TenderingProcess"]["cac:TenderSubmissionDeadlinePeriod"]
        lignes.append(projet["cbc:Name"]["#text"])
        lignes.append(projet["cbc:Note"]["#text"])
        lignes.append(f"Date limite : {delai['cbc:EndDate']}")
    return "\n".join(lignes)
