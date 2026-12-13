#!/usr/bin/env python3
"""Atualiza a lista "Latest writing" do README com os textos publicados no blog.

Lê https://natannobre.com/api/writing.json (artigos e notas, do mais novo ao
mais antigo), fica com as 3 notas e os 2 artigos mais recentes, em ordem de
data, e reescreve o trecho entre os marcadores
<!-- latest-writing:start --> e <!-- latest-writing:end -->.
Roda na GitHub Action .github/workflows/latest-writing.yml; localmente:
python3 scripts/latest_writing.py
Com BLOG_COMMIT (o commit do blog que disparou a Action), antes espera a API
dizer que esse commit está no ar, por até 15 minutos; depois disso segue com o
que estiver publicado.
Se o blog não responder ou vier sem itens, sai com erro e não mexe no README.
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

FONTE = "https://natannobre.com/api/writing.json"
POR_TIPO = {"note": 3, "article": 2}
README = Path(__file__).resolve().parent.parent / "README.md"
INICIO, FIM = "<!-- latest-writing:start -->", "<!-- latest-writing:end -->"


ESPERA_MAXIMA = 15 * 60
INTERVALO = 20


def ler() -> dict:
    pedido = urllib.request.Request(
        f"{FONTE}?t={int(time.time())}",
        headers={"User-Agent": "natannobre-profile-readme", "Cache-Control": "no-cache"},
    )
    with urllib.request.urlopen(pedido, timeout=30) as resposta:
        return json.load(resposta)


def esperar_commit(commit: str) -> dict:
    """Lê a API até ela dizer que o commit está no ar (ou até ESPERA_MAXIMA)."""
    limite = time.monotonic() + ESPERA_MAXIMA
    while True:
        dados = ler()
        no_ar = dados.get("commit") or ""
        if no_ar.startswith(commit) or commit.startswith(no_ar or "-"):
            print(f"O blog já serve o commit {commit[:7]}.")
            return dados
        if time.monotonic() >= limite:
            print(f"O commit {commit[:7]} não apareceu em 15 minutos (no ar: {no_ar[:7] or 'nenhum'}); sigo com o que está publicado.")
            return dados
        time.sleep(INTERVALO)


def itens() -> list[dict]:
    commit = os.environ.get("BLOG_COMMIT", "").strip().lower()
    if commit and not re.fullmatch(r"[0-9a-f]{7,40}", commit):
        raise SystemExit(f"BLOG_COMMIT inválido: {commit!r}")
    dados = esperar_commit(commit) if commit else ler()
    validos = [i for i in dados.get("items", []) if i.get("title") and i.get("url", "").startswith("https://")]
    if not validos:
        raise SystemExit("A API do blog veio sem itens; o README não foi alterado.")
    return escolher(validos)


def escolher(validos: list[dict]) -> list[dict]:
    """As mais recentes de cada tipo (POR_TIPO), na ordem em que a API manda."""
    restantes = dict(POR_TIPO)
    escolhidos = []
    for i in validos:
        if restantes.get(i.get("type"), 0) > 0:
            restantes[i["type"]] -= 1
            escolhidos.append(i)
    return escolhidos


def bloco(lista: list[dict]) -> str:
    def linha(i: dict) -> str:
        titulo = i["title"].replace("[", "\\[").replace("]", "\\]")
        return f"- [{titulo}]({i['url']}) · {i.get('type', 'article')}"

    return "\n".join([INICIO, *map(linha, lista), FIM])


def main() -> None:
    texto = README.read_text(encoding="utf-8")
    padrao = re.compile(re.escape(INICIO) + r".*?" + re.escape(FIM), re.S)
    if not padrao.search(texto):
        raise SystemExit(f"Marcadores {INICIO} / {FIM} não encontrados no README.")
    novo = padrao.sub(lambda _: bloco(itens()), texto, count=1)
    if novo == texto:
        print("Latest writing já está em dia.")
        return
    README.write_text(novo, encoding="utf-8")
    print("Latest writing atualizado.")


if __name__ == "__main__":
    try:
        main()
    except OSError as erro:
        sys.exit(f"Não consegui ler {FONTE}: {erro}")
