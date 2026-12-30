from datetime import date
from typing import Literal

from pydantic import BaseModel


class Montant(BaseModel):
    valeur: float
    nature: Literal["maximum", "estimation", "fixe"]
    periode: Literal["an", "total"]


class Lot(BaseModel):
    titre: str
    date_limite: date | None
    montant: Montant | None


class Annonce(BaseModel):
    acheteur: str
    objet: str
    lots: list[Lot]
