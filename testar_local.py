from fastapi.testclient import TestClient
from main import app

cliente = TestClient(app)

assert cliente.get('/saude').json() == {'status': 'ok'}
assert len(cliente.get('/modelo').json()['classes']) == 2

r = cliente.post('/sentimento', json={'texto': 'I love this app, great music'})
assert r.status_code == 200 and r.json()['sentimento'] == 'positivo'
print(r.json())

r = cliente.post('/sentimento', json={'texto': 'The app keeps crashing, terrible'})
assert r.status_code == 200 and r.json()['sentimento'] == 'negativo'
print(r.json())

r = cliente.post('/sentimento/lote', json={'textos': ['Great sound quality', 'Too many ads, awful']})
assert r.status_code == 200 and len(r.json()) == 2
assert cliente.post('/sentimento', json={'texto': ''}).status_code == 422
print('Testes concluídos com sucesso.')
