import sys

import requests

URL_API = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "http://localhost:8000"


def testar_api(url):
    try:
        print("Saúde:", requests.get(f"{url}/saude", timeout=5).json())
        r = requests.post(f"{url}/sentimento", json={"texto": "I love this app"}, timeout=5)
        print("Sentimento:", r.json())
    except requests.exceptions.ConnectionError:
        print("Não foi possível conectar. O container está rodando nesse endereço?")


testar_api(URL_API)
