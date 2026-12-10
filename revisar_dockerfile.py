"""Revisor simples de Dockerfile: busca textual, não prova segurança nem funcionamento."""
import sys
from pathlib import Path

caminho = Path(sys.argv[1] if len(sys.argv) > 1 else "Dockerfile")
if not caminho.exists():
    sys.exit(f"Arquivo não encontrado: {caminho}")

linhas = [l.strip() for l in caminho.read_text(encoding="utf-8").splitlines()
          if l.strip() and not l.strip().startswith("#")]
if not linhas:
    sys.exit("Arquivo vazio.")

instrucoes = [l.split()[0].upper() for l in linhas]
texto = "\n".join(linhas).lower()


def idx(prefixo):
    for i, l in enumerate(linhas):
        if l.lower().startswith(prefixo):
            return i
    return -1


i_req = idx("copy requirements")
i_tudo = next((i for i, l in enumerate(linhas)
               if l.upper().startswith("COPY") and l.split()[1:3] == [".", "."]), -1)

verificacoes = [
    ("Começa com FROM", instrucoes[0] == "FROM"),
    ("Usa imagem slim", any(l.upper().startswith("FROM") and "slim" in l.lower() for l in linhas)),
    ("Define WORKDIR", "WORKDIR" in instrucoes),
    ("Copia requirements.txt", "requirements.txt" in texto),
    ("Copia requirements antes do restante (cache)", i_req != -1 and (i_tudo == -1 or i_req < i_tudo)),
    ("pip com --no-cache-dir", "--no-cache-dir" in texto),
    ("Tem EXPOSE", "EXPOSE" in instrucoes),
    ("Tem CMD em formato de lista", any(l.upper().startswith("CMD") and "[" in l for l in linhas)),
    ("Sem palavras de senha", not any(p in texto for p in ("senha", "password", "secret", "token"))),
]

for nome, ok in verificacoes:
    print(f"{'OK    ' if ok else 'FALHOU'} {nome}")
