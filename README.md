# Classificador de Sentimento — Avaliações do Spotify

Neste projeto criamos uma API que lê uma avaliação do Spotify e diz se ela é **positiva** ou **negativa**. A API roda dentro de um **container Docker** e tem uma página de testes (o **Swagger**), onde dá para digitar uma frase e ver a resposta.

**Disciplina:** Projetar Aplicações Baseadas em IA na Nuvem
**Professora:** Rayana Rocha
**Autores:** Isabel e Raul Ramsés

---

## Sobre o projeto

O trabalho teve duas fases:

- **Fase 1:** fizemos a análise de sentimentos em um notebook. Limpamos os textos, testamos uma abordagem por léxico (lista de palavras) e treinamos um modelo de Machine Learning.
- **Fase 2 (este repositório):** pegamos o modelo da fase 1 e transformamos em uma API com FastAPI, empacotada com Docker para rodar em qualquer computador do mesmo jeito.

## Como o modelo funciona

Usamos uma base de avaliações reais do Spotify, com cerca de 52 mil comentários já classificados como positivos ou negativos. O modelo aprende com esses exemplos:

1. **Limpeza do texto:** deixamos tudo em letras minúsculas, tiramos pontuação e palavras comuns que não ajudam (como "the" e "and"). Mantivemos as palavras de negação (`not`, `no`, `never`), porque elas mudam o sentido da frase. "Good" é positivo, mas "not good" não é.
2. **TF-IDF:** transforma cada texto em números, dando mais peso às palavras que mais ajudam a diferenciar um comentário do outro.
3. **Regressão Logística:** com esses números, o modelo aprende a separar positivo de negativo. No teste, ele acertou cerca de **89%** das avaliações.

### Por que as frases precisam estar em inglês?

A base de dados que usamos é de avaliações **em inglês**, então o modelo só aprendeu palavras em inglês. Se você escrever uma frase em português, ele não conhece as palavras e o resultado não é confiável. Por isso, na hora de testar, **use sempre frases em inglês**, como:

- `I love this app, the music is great` → deve dar **positivo**
- `The app keeps crashing, terrible` → deve dar **negativo**

---

## Como rodar com Docker

Você precisa do Docker instalado e aberto. No Windows, é o Docker Desktop, e é preciso esperar aparecer **Engine running**.

No terminal, dentro da pasta do projeto (a que tem o `Dockerfile`):

```bash
# 1. Construir a imagem (instala as bibliotecas e treina o modelo)
docker build -t api_spotify:1.0 .

# 2. Iniciar o container
docker run -d -p 8000:8000 --name api api_spotify:1.0

# 3. Conferir se está rodando
docker ps
```

O primeiro `docker build` demora alguns minutos, porque ele baixa o Python, instala as bibliotecas e treina o modelo.

Depois abra o Swagger no navegador:

**http://localhost:8000/docs**

Para parar e remover o container:

```bash
docker stop api
docker rm api
```

---

## Como usar o Swagger

1. Abra http://localhost:8000/docs.
2. Clique em **POST /sentimento** e depois em **Try it out**.
3. Troque o texto da caixa por uma frase em inglês, neste formato:

```json
{ "texto": "I love this app, the music is great" }
```

4. Clique em **Execute**. A resposta aparece logo abaixo:

```json
{
  "texto": "I love this app, the music is great",
  "sentimento": "positivo",
  "confianca": 0.999
}
```

A **confiança** mostra o quanto o modelo tem certeza da resposta, de 0 a 1. É só uma estimativa e não garante que ele acertou.

## Endpoints da API

| Método | Rota | Para que serve |
|--------|------|----------------|
| `GET` | `/saude` | Confere se a API está funcionando |
| `GET` | `/modelo` | Mostra o tipo de modelo e as classes (positivo e negativo) |
| `POST` | `/sentimento` | Classifica **uma** avaliação |
| `POST` | `/sentimento/lote` | Classifica **várias** avaliações de uma vez (de 1 a 50) |

---

## Testes

Criamos dois scripts de teste:

```bash
# Testa a aplicação direto, sem precisar de servidor
python testar_local.py

# Testa a API de verdade (com o container rodando, em outro terminal)
python testar_api.py http://localhost:8000
```

Também tem um script que revisa o `Dockerfile` e confere se ele segue boas práticas. O `Dockerfile_ruim` é um exemplo de propósito errado, para ver o revisor apontando os problemas:

```bash
python revisar_dockerfile.py                   # o nosso Dockerfile
python revisar_dockerfile.py Dockerfile_ruim   # o exemplo com problemas

---

## Arquivos do projeto

```text
projeto_sentimentos_spotify/
├── .vscode/                  # configurações do VS Code
├── avaliacoes_spotify.csv    # base de dados (avaliações do Spotify, em inglês)
├── preprocessamento.py       # limpeza do texto, usada no treino e na API
├── treinar.py                # treina e salva o modelo
├── main.py                   # a API (endpoints)
├── testar_local.py           # testes sem servidor
├── testar_api.py             # testes com a API rodando
├── revisar_dockerfile.py     # revisor de Dockerfile
├── Dockerfile                # receita para construir a imagem
├── Dockerfile_ruim           # exemplo de Dockerfile com problemas
├── requirements.txt          # bibliotecas necessárias
├── .dockerignore
├── .gitignore
└── README.md
```
