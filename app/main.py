"""QualiCacao : classement d'un lot de fèves de cacao.

Règles métier (seuils simplifiés à des fins pédagogiques, bornes INCLUSES) :
  - humidité supérieure à 8 %                  -> hors_norme
  - moisies <= 3 % et ardoisées <= 3 %         -> grade_1
  - moisies <= 4 % et ardoisées <= 8 %         -> grade_2
  - sinon                                      -> hors_norme
"""
import os

from fastapi import FastAPI
from pydantic import BaseModel, Field

APP_VERSION = os.getenv("APP_VERSION", "dev")
app = FastAPI(title="QualiCacao", version=APP_VERSION)


class Lot(BaseModel):
    humidite: float = Field(ge=0, le=100)
    moisies: float = Field(ge=0, le=100)
    ardoisees: float = Field(ge=0, le=100)


def classer(lot: Lot) -> str:
    if lot.humidite > 8:
        return "hors_norme"
    if lot.moisies <= 3 and lot.ardoisees <= 3:
        return "grade_1"
    if lot.moisies <= 4 and lot.ardoisees <= 8:
        return "grade_2"
    return "hors_norme"


@app.get("/health")
def health():
    return {"status": "ok", "version": APP_VERSION}


@app.post("/classer")
def classer_lot(lot: Lot):
    return {"grade": classer(lot), "version": APP_VERSION}
