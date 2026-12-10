from pathlib import Path

import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field

from preprocessamento import preparar

CAMINHO_MODELO = Path(__file__).parent / "modelo_sentimentos.joblib"
modelo = joblib.load(CAMINHO_MODELO)

app = FastAPI(
    title="API de Análise de Sentimentos - Avaliações do Spotify",
    description="Classifica avaliações do Spotify (em inglês) em positivas ou negativas. "
                "Modelo da Fase 1: TF-IDF + Regressão Logística.",
    version="1.0",
)


class TextoEntrada(BaseModel):
    texto: str = Field(min_length=1, max_length=500, examples=["I love this app, the music is great"])


class LoteEntrada(BaseModel):
    textos: list[str] = Field(min_length=1, max_length=50)


class SentimentoSaida(BaseModel):
    texto: str
    sentimento: str
    confianca: float


def analisar(texto):
    probabilidades = modelo.predict_proba([preparar(texto)])[0]
    indice = probabilidades.argmax()
    return {
        "texto": texto,
        "sentimento": modelo.classes_[indice],
        "confianca": round(float(probabilidades[indice]), 3),
    }


@app.get("/saude")
def saude():
    return {"status": "ok"}


@app.get("/modelo")
def informacoes_modelo():
    return {"tipo": "TF-IDF com Regressão Logística", "classes": list(modelo.classes_)}


@app.post("/sentimento", response_model=SentimentoSaida)
def sentimento(entrada: TextoEntrada):
    return analisar(entrada.texto)


@app.post("/sentimento/lote", response_model=list[SentimentoSaida])
def sentimento_lote(entrada: LoteEntrada):
    return [analisar(texto) for texto in entrada.textos]
