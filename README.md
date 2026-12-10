# Fase 2 - Classificador de sentimento (Spotify) com Docker e Swagger

API FastAPI que classifica avaliações do Spotify (em inglês) como **positivo** ou **negativo**,
usando o modelo da Fase 1 (TF-IDF + Regressão Logística, ~89% de acurácia).

## Executar com Docker
```bash
docker build -t api_spotify:1.0 .
docker run -d -p 8000:8000 --name api api_spotify:1.0
docker logs api
```
Swagger: **http://localhost:8000/docs**

Parar e remover: `docker stop api` e `docker rm api`.

## Endpoints
| Método | Rota | Descrição |
|---|---|---|
| GET | /saude | status da API |
| GET | /modelo | tipo do modelo e classes |
| POST | /sentimento | `{"texto": "I love this app"}` |
| POST | /sentimento/lote | `{"textos": ["Great", "Awful"]}` |

## Sem Docker (opcional)
```bash
python3 -m venv .venv && source .venv/bin/activate   # Windows: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python treinar.py
python -m uvicorn main:app --reload
```

## Testes
```bash
python testar_local.py                      # sem servidor
python testar_api.py http://localhost:8000  # com a API rodando
```

O modelo (`modelo_sentimentos.joblib`) é gerado por `treinar.py` durante o `docker build`.
O dataset de origem é de avaliações em inglês: use frases em inglês.
