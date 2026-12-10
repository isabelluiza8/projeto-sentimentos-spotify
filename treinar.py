from pathlib import Path

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from preprocessamento import preparar

BASE = Path(__file__).resolve().parent

dados = pd.read_csv(BASE / "avaliacoes_spotify.csv").dropna()
dados["texto"] = dados["Review"].apply(preparar)
dados["sentimento"] = dados["label"].str.lower().map({"positive": "positivo", "negative": "negativo"})

X_treino, X_teste, y_treino, y_teste = train_test_split(
    dados["texto"], dados["sentimento"],
    test_size=0.2, random_state=42, stratify=dados["sentimento"],
)

modelo = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=3, sublinear_tf=True,
                              token_pattern=r"(?u)\b\w+\b")),
    ("classificador", LogisticRegression(max_iter=1000, class_weight="balanced")),
])
modelo.fit(X_treino, y_treino)
print("Acurácia no teste:", round(modelo.score(X_teste, y_teste), 3))

# Ajuste final com toda a base para gerar o artefato.
modelo.fit(dados["texto"], dados["sentimento"])
joblib.dump(modelo, BASE / "modelo_sentimentos.joblib", compress=3)
print("Modelo salvo em modelo_sentimentos.joblib")
