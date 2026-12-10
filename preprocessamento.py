"""Pré-processamento da Fase 1 (limpeza + stop words em inglês, mantendo negações)."""
import re
import unicodedata

from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

STOP_EN = set(ENGLISH_STOP_WORDS) - {"no", "not", "never", "very", "without", "nor"}


def limpar_texto(texto):
    texto = unicodedata.normalize("NFKD", str(texto).lower())
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    texto = re.sub(r"[^a-z\s]", " ", texto)
    return re.sub(r"\s+", " ", texto).strip()


def preparar(texto):
    return " ".join(t for t in limpar_texto(texto).split() if t not in STOP_EN)
