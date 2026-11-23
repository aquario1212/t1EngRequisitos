"""Gera docs/T1-Relatorio-Final-Palpite.pdf a partir do Markdown.

Os blocos ```mermaid do .md são substituídos, na ordem, pelos SVGs desta pasta
(mapa mental, casos de uso, contexto). O PDF é impresso pelo Chrome headless.
Uso: python3 docs/diagramas/gerar_pdf.py
"""
import re
import subprocess
import tempfile
from pathlib import Path

import markdown

AQUI = Path(__file__).resolve().parent
MD = AQUI.parent / "T1-Relatorio-Final-Palpite.md"
PDF = AQUI.parent / "T1-Relatorio-Final-Palpite.pdf"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FIGURAS = [
    ("mapa-mental.svg", "Mapa mental da elicitação"),
    ("uc-palpite.svg", "Diagrama UML de casos de uso do Palpite"),
    ("contexto.svg", "Diagrama de contexto de trabalho"),
]

CSS = """
@page { size: A4; margin: 16mm 17mm 18mm;
  @bottom-center { content: counter(page); font: 9pt Arial, sans-serif; color: #4b5563; } }
body { font-family: Arial, Helvetica, sans-serif; font-size: 14.1px; line-height: 1.42; color: #1f2937; margin: 0; }
h1, h2, h3, h4 { color: #111827; line-height: 1.25; margin: 1.1em 0 .45em; break-after: avoid; }
h1 { font-size: 26.7px; }
h1:first-child { font-size: 33.3px; margin-top: 0; }
h1.quebra { break-before: page; }
body > table:first-of-type td, body > table:first-of-type th { padding: 2px 8px; }
body > table:nth-of-type(2) td, body > table:nth-of-type(2) th { padding: 4px 8px; }
h2 { font-size: 18.7px; } h3 { font-size: 16px; } h4 { font-size: 14.4px; }
p { margin: .5em 0 .8em; }
ul, ol { padding-left: 1.6em; margin: .4em 0 .8em; } li { margin: .15em 0; }
hr { border: 0; border-top: 1px solid #d1d5db; margin: .7em 0; }
table { border-collapse: collapse; width: 100%; font-size: 12.5px; line-height: 1.45; margin: .6em 0 1em; }
th, td { border: 1px solid #cbd5e1; padding: 6px 8px; vertical-align: top; text-align: left; }
th { background: #edf2f7; font-weight: bold; }
tr { break-inside: avoid; }
code { font-family: Consolas, Menlo, monospace; font-size: .9em; }
pre { background: #f3f5f9; padding: 12px 14px; font-size: 12.8px; line-height: 1.5; }
figure { margin: 1.2em 0 1em; text-align: center; break-inside: avoid; }
figure img { width: 100%; }
figcaption { font-size: 12.5px; color: #4b5563; margin-top: .5em; }
"""


def main():
    texto = MD.read_text(encoding="utf-8")
    blocos = re.findall(r"```mermaid\n.*?```", texto, flags=re.S)
    assert len(blocos) == len(FIGURAS), f"{len(blocos)} blocos mermaid, esperava {len(FIGURAS)}"
    for bloco, (svg, legenda) in zip(blocos, FIGURAS):
        uri = (AQUI / svg).as_uri()
        texto = texto.replace(bloco, f'<figure><img src="{uri}"><figcaption>{legenda}</figcaption></figure>', 1)
    corpo = markdown.markdown(texto, extensions=["tables", "fenced_code", "sane_lists"], tab_length=2)
    corpo = re.sub(r"<h1>(1\. |Anexo )", r'<h1 class="quebra">\1', corpo)
    html = f'<!doctype html><html lang="pt-br"><meta charset="utf-8"><title>Documento de Visão e Escopo — Palpite</title><style>{CSS}</style><body>{corpo}</body></html>'
    with tempfile.NamedTemporaryFile("w", suffix=".html", encoding="utf-8", delete=False) as f:
        f.write(html)
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    "--allow-file-access-from-files", f"--print-to-pdf={PDF}", Path(f.name).as_uri()],
                   check=True, capture_output=True)
    print("PDF gerado:", PDF)


if __name__ == "__main__":
    main()
