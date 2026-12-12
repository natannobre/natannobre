#!/usr/bin/env python3
"""Gera o banner do profile do GitHub no design system do natannobre.com.

O nome em matriz de pontos se monta (as partículas chegam espalhadas) e alguns
pontos piscam de leve depois, sobre uma malha de pontos que some nas bordas e
um fundo do mesmo tom do GitHub em cada tema. Duas versões: assets/banner-dark.svg e assets/banner-light.svg.
Só biblioteca padrão: python3 scripts/banner.py
"""

from __future__ import annotations

import random
from pathlib import Path

LARGURA, ALTURA = 1200, 300
TEXTO = "natan nobre"
LEGENDA = "AI ENGINEERING · LEARNING IN PUBLIC"

# Matriz 5x7 das letras usadas (mesmo desenho dos títulos em pontos).
FONTE = {
    "n": ["00000", "00000", "11110", "10001", "10001", "10001", "10001"],
    "a": ["00000", "00000", "01110", "00001", "01111", "10001", "01111"],
    "t": ["01000", "01000", "11110", "01000", "01000", "01000", "00110"],
    "o": ["00000", "00000", "01110", "10001", "10001", "10001", "01110"],
    "b": ["10000", "10000", "11110", "10001", "10001", "10001", "11110"],
    "r": ["00000", "00000", "10110", "11001", "10000", "10000", "10000"],
    "e": ["00000", "00000", "01110", "10001", "11111", "10000", "01111"],
}

# Cada versão tem fundo próprio (o mesmo do GitHub naquele tema): se o GitHub
# escolher a versão do tema do sistema e não a da conta, o nome continua legível.
TEMAS = {
    "dark": {"ponto": "#ededf0", "malha": "#ededf0", "legenda": "#7d8590", "fundo": "#0d1117", "borda": "#ffffff1a"},
    "light": {"ponto": "#0b0b0e", "malha": "#0b0b0e", "legenda": "#57606a", "fundo": "#ffffff", "borda": "#0000001a"},
}


def pontos_do_nome(passo: float, topo: float) -> list[tuple[float, float]]:
    colunas = sum(3 if c == " " else 6 for c in TEXTO) - 1
    # Alinhado à malha do fundo: os pontos do nome caem sobre os pontos da malha.
    inicio = round((LARGURA - colunas * passo) / 2 / passo) * passo
    saida, coluna = [], 0
    for letra in TEXTO:
        if letra == " ":
            coluna += 3
            continue
        for linha, bits in enumerate(FONTE[letra]):
            for c, bit in enumerate(bits):
                if bit == "1":
                    saida.append((inicio + (coluna + c) * passo + passo / 2, topo + linha * passo + passo / 2))
        coluna += 6
    return saida


def svg(tema: str) -> str:
    cores = TEMAS[tema]
    rnd = random.Random(7)  # sempre o mesmo desenho
    passo = 13.0
    topo = passo * 5
    lado = passo * 0.66
    malha = 13

    quadrados = []
    for x, y in pontos_do_nome(passo, topo):
        dx = rnd.uniform(-260, 260)
        dy = rnd.uniform(-90, 90)
        atraso = (x / LARGURA) * 0.9 + rnd.uniform(0, 0.25)
        pisca = ""
        if rnd.random() < 0.18:
            pisca = f";--pisca:{rnd.uniform(2.6, 5.5):.2f}s;--pd:{2 + rnd.uniform(0, 4):.2f}s"
        quadrados.append(
            f'<rect class="p" x="{x - lado / 2:.1f}" y="{y - lado / 2:.1f}" width="{lado:.1f}" height="{lado:.1f}" rx="1.6"'
            f' style="--dx:{dx:.0f}px;--dy:{dy:.0f}px;--d:{atraso:.2f}s{pisca}"/>'
        )

    estilo = f"""
    .p {{ fill: {cores['ponto']}; animation: monta 1.4s cubic-bezier(.2,.8,.2,1) var(--d) both; }}
    .p[style*="--pisca"] {{ animation: monta 1.4s cubic-bezier(.2,.8,.2,1) var(--d) both, pisca var(--pisca) ease-in-out calc(var(--d) + var(--pd)) infinite; }}
    .legenda {{ fill: {cores['legenda']}; font: 500 15px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; letter-spacing: .28em; animation: aparece 1s ease 1.4s both; }}
    @keyframes monta {{ from {{ transform: translate(var(--dx), var(--dy)); opacity: 0; }} to {{ transform: none; opacity: 1; }} }}
    @keyframes pisca {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: .35; }} }}
    @keyframes aparece {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
    @media (prefers-reduced-motion: reduce) {{ .p, .p[style*="--pisca"], .legenda {{ animation: none; }} }}
    """

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {LARGURA} {ALTURA}" width="{LARGURA}" height="{ALTURA}" role="img" aria-label="natan nobre: AI engineering, learning in public">
  <title>natan nobre: AI engineering, learning in public</title>
  <defs>
    <pattern id="malha" width="{malha}" height="{malha}" patternUnits="userSpaceOnUse">
      <circle cx="{malha / 2}" cy="{malha / 2}" r="1.05" fill="{cores['malha']}"/>
    </pattern>
    <radialGradient id="some" cx="50%" cy="45%" r="62%">
      <stop offset="0" stop-color="#fff" stop-opacity=".16"/>
      <stop offset=".55" stop-color="#fff" stop-opacity=".07"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </radialGradient>
    <mask id="borda"><rect width="{LARGURA}" height="{ALTURA}" fill="url(#some)"/></mask>
  </defs>
  <style>{estilo}</style>
  <rect x="1" y="1" width="{LARGURA - 2}" height="{ALTURA - 2}" rx="18" fill="{cores['fundo']}" stroke="{cores['borda']}" stroke-width="2"/>
  <rect width="{LARGURA}" height="{ALTURA}" fill="url(#malha)" mask="url(#borda)"/>
  {''.join(quadrados)}
  <text class="legenda" x="{LARGURA / 2}" y="{topo + 7 * passo + 58:.0f}" text-anchor="middle">{LEGENDA}</text>
</svg>
"""


def main() -> None:
    pasta = Path(__file__).resolve().parent.parent / "assets"
    pasta.mkdir(exist_ok=True)
    for tema in TEMAS:
        destino = pasta / f"banner-{tema}.svg"
        destino.write_text(svg(tema), encoding="utf-8")
        print(f"{destino} ({destino.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
