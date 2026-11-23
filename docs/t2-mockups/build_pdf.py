"""Gera docs/T2-SRS-Palpite.pdf a partir do Markdown (Markdown -> HTML -> Chrome headless, mesmo processo do PDF do T1).

Uso (na raiz do repo): python3 docs/t2-mockups/build_pdf.py
Requer: pip install markdown pypdf; Google Chrome instalado.
"""
import pathlib, subprocess, sys, tempfile
import markdown

DOCS = pathlib.Path(__file__).resolve().parent.parent
SRC, OUT = DOCS / "T2-SRS-Palpite.md", DOCS / "T2-SRS-Palpite.pdf"
CHROME = {"darwin": "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
          "win32": r"C:\Program Files\Google\Chrome\Application\chrome.exe"}.get(sys.platform, "google-chrome")

CSS = """
@page { size: A4; margin: 18mm 16mm; }
body { font-family: -apple-system, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 10.5pt; line-height: 1.5; color: #1d2733; }
h1 { font-size: 19pt; border-bottom: 2px solid #1f8a5b; padding-bottom: 4px; margin-top: 26px; page-break-after: avoid; }
h2 { font-size: 14pt; margin-top: 20px; page-break-after: avoid; }
h3 { font-size: 11.5pt; margin-top: 16px; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 8px 0; font-size: 9.5pt; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th, td { border: 1px solid #cfd6dc; padding: 5px 7px; text-align: left; vertical-align: top; }
th { background: #e7f4ee; }
pre { background: #f6f8fa; border: 1px solid #dde3e8; border-left: 4px solid #1f8a5b; padding: 10px 12px; font-size: 8.8pt; line-height: 1.4; white-space: pre-wrap; page-break-inside: avoid; }
code { font-family: Menlo, Consolas, monospace; font-size: 9pt; }
img { max-width: 100%; max-height: 105mm; display: block; margin: 10px auto 2px; border: 1px solid #dde3e8; }
blockquote { border-left: 4px solid #1f8a5b; margin: 8px 0; padding: 2px 12px; color: #44505c; }
hr { border: none; border-top: 1px solid #dde3e8; margin: 18px 0; }
figure { margin: 10px 0; page-break-inside: avoid; break-inside: avoid; }
figcaption { text-align: center; color: #6b7785; font-size: 9pt; font-style: italic; }
.page-break { page-break-before: always; }
"""

body = markdown.markdown(SRC.read_text(encoding="utf-8"), extensions=["tables", "fenced_code", "sane_lists"])
html = f'<!doctype html><html lang="pt-br"><head><meta charset="utf-8"><base href="{DOCS.as_uri()}/"><title>SRS Palpite</title><style>{CSS}</style></head><body>{body}</body></html>'
with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
    f.write(html)
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                "--allow-file-access-from-files", f"--print-to-pdf={OUT}", pathlib.Path(f.name).as_uri()],
               check=True, capture_output=True)

# Anexa o protótipo funcional dentro do PDF (o Moodle só aceita um .pdf).
from pypdf import PdfReader, PdfWriter
w = PdfWriter(clone_from=PdfReader(OUT))
w.add_attachment("Palpite-prototipo.html", (DOCS / "t2-prototipo" / "index.html").read_bytes())
w.write(OUT)
print("PDF gerado:", OUT)
