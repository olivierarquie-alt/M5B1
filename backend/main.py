from fastapi import FastAPI
from pydantic import BaseModel
from loguru import logger

from modules.calcul import calcul

app = FastAPI(title="FastIA API", version="1.0.0")


class CalculRequest(BaseModel):
    nombre: int


class CalculResponse(BaseModel):
    nombre: int
    resultat: int


@app.get("/")
def root():
    logger.info("Route / appelée")
    return {"message": "Bienvenue sur l'API FastIA"}


@app.get("/health")
def health():
    logger.info("Route /health appelée")
    return {"status": "ok"}


@app.post("/calcul", response_model=CalculResponse)
def calcul_route(payload: CalculRequest):
    logger.info(f"Calcul demandé pour : {payload.nombre}")
    resultat = calcul(payload.nombre)
    logger.info(f"Résultat calculé : {resultat}")
    return {"nombre": payload.nombre, "resultat": resultat}
