"""Gera os diagramas da apresentação (SVG -> PNG via Chrome headless).

Uso: python3 apresentacao/src/diagramas.py
Saída: apresentacao/img/*.svg e *.png (2x)
"""
import pathlib, subprocess, textwrap
from xml.sax.saxutils import escape

OUT = pathlib.Path(__file__).resolve().parent.parent / "img"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
GREEN, TINT, ORANGE, INK, GRAY, LINE = "#1F5C3F", "#E6F0E9", "#E8772E", "#1D2A24", "#5B6B63", "#3D4A44"
FONT = "Arial, Helvetica, sans-serif"


def text(x, y, s, size=24, weight="normal", fill=INK, anchor="middle", style=""):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {style}>{escape(s)}</text>')


def svg(w, h, body):
    defs = f"""<defs>
  <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse">
    <path d="M0,0 L10,5 L0,10 z" fill="{LINE}"/></marker>
  <marker id="open" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="11" markerHeight="11" orient="auto">
    <path d="M0,0 L12,6 L0,12" fill="none" stroke="{LINE}" stroke-width="1.6"/></marker>
</defs>"""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect width="{w}" height="{h}" fill="#FFFFFF"/>{defs}{"".join(body)}</svg>')


def actor(x, y, label):
    """Boneco UML; (x, y) = altura dos braços. Retorna partes SVG."""
    s = f'stroke="{LINE}" stroke-width="3" fill="none"'
    return [f'<circle cx="{x}" cy="{y-44}" r="20" {s} fill="#FFFFFF"/>',
            f'<line x1="{x}" y1="{y-24}" x2="{x}" y2="{y+28}" {s}/>',
            f'<line x1="{x-32}" y1="{y}" x2="{x+32}" y2="{y}" {s}/>',
            f'<line x1="{x}" y1="{y+28}" x2="{x-26}" y2="{y+76}" {s}/>',
            f'<line x1="{x}" y1="{y+28}" x2="{x+26}" y2="{y+76}" {s}/>',
            text(x, y + 112, label, 25, "bold")]


def line(x1, y1, x2, y2, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{LINE}" stroke-width="2.4" {extra}/>'


def ellipse(cx, cy, rx, ry, code, label):
    return [f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{TINT}" stroke="{GREEN}" stroke-width="2.4"/>',
            f'<text x="{cx}" y="{cy+9}" font-family="{FONT}" font-size="25" fill="{INK}" text-anchor="middle">'
            f'<tspan font-weight="bold" fill="{GREEN}">{code}</tspan> {escape(label)}</text>']


def casos_de_uso():
    W, H = 1660, 800
    b = [f'<rect x="275" y="18" width="1030" height="764" rx="14" fill="none" stroke="{GREEN}" stroke-width="3"/>',
         text(790, 60, "Palpite", 32, "bold", GREEN)]
    ax, arx, bx, brx, ry = 550, 238, 1060, 226, 37
    col_a = [("UC01", "Vincular aluno à assessoria", 120), ("UC02", "Inativar vínculo do aluno", 210),
             ("UC03", "Cadastrar perfil", 330), ("UC04", "Cadastrar lista de compras", 420),
             ("UC05", "Registrar refeição por voz", 510), ("UC06", "Informar treino semanal", 600),
             ("UC10", "Consultar relatório semanal", 690)]
    col_b = [("UC07", "Revisar relatório semanal", 150), ("UC08", "Editar metas semanais", 290),
             ("UC09", "Validar relatório semanal", 410)]
    y = {c: yy for c, _, yy in col_a + col_b}
    # associações (desenhadas antes das elipses)
    for c in ("UC01", "UC02"):
        b.append(line(165, 165, ax - arx, y[c]))
    for c in ("UC03", "UC04", "UC05", "UC06", "UC10"):
        b.append(line(165, 510, ax - arx, y[c]))
    for c in ("UC07", "UC08", "UC09"):
        b.append(line(1430, 290, bx + brx, y[c]))
    b.append(line(ax + arx, 510, 1330, 510))  # UC05 -> serviço externo
    # «extend»: UC08 -> UC07
    b.append(line(bx, y["UC08"] - ry, bx, y["UC07"] + ry + 2, 'stroke-dasharray="9 7" marker-end="url(#open)"'))
    b.append(text(bx + 14, (y["UC07"] + y["UC08"]) // 2 + 8, "«extend»", 23, "normal", GRAY, "start",
                  'font-style="italic"'))
    for c, lbl, yy in col_a:
        b += ellipse(ax, yy, arx, ry, c, lbl)
    for c, lbl, yy in col_b:
        b += ellipse(bx, yy, brx, ry, c, lbl)
    b += actor(130, 165, "Assessoria (CNPJ)") + actor(130, 510, "Corredor (CPF)") + actor(1466, 290, "Nutricionista")
    b += [f'<rect x="1330" y="462" width="300" height="96" rx="12" fill="#FFFFFF" stroke="{LINE}" stroke-width="2.4"/>',
          text(1480, 500, "«serviço externo»", 23, "normal", GRAY),
          text(1480, 535, "Transcrição de voz", 25, "bold")]
    return W, H, b


def contexto():
    W, H = 1660, 760
    b = [f'<rect x="660" y="110" width="340" height="540" rx="22" fill="{GREEN}"/>',
         text(830, 368, "Palpite", 46, "bold", "#FFFFFF"),
         text(830, 412, "App Mobile + Portal Web", 24, "normal", "#DDEBE1")]
    parts = [  # (rótulo, x da caixa, y centro, fluxo entrando no Palpite, fluxo saindo do Palpite)
        ("Assessoria (CNPJ)", 20, 210, "CPFs dos alunos", "Status do vínculo"),
        ("Corredor (CPF)", 20, 550, "Perfil, compras e áudio", "Relatório validado"),
        ("Nutricionista", 1310, 210, "Edição e validação", "Relatório preliminar"),
        ("Serviço de transcrição", 1310, 550, "Transcrição", "Áudio"),
    ]
    for lbl, bx, cy, entra, sai in parts:
        left = bx < 660
        b.append(f'<rect x="{bx}" y="{cy-60}" width="330" height="120" rx="16" fill="{TINT}" stroke="{GREEN}" stroke-width="2.6"/>')
        b.append(text(bx + 165, cy + 10, lbl, 27, "bold"))
        near, far = (bx + 330, 660) if left else (bx, 1000)
        mid = (near + far) // 2
        # fluxo de entrada (participante -> Palpite), acima
        b.append(line(near, cy - 26, far, cy - 26, 'marker-end="url(#arr)"'))
        b.append(text(mid, cy - 42, entra, 24))
        # fluxo de saída (Palpite -> participante), abaixo
        b.append(line(far, cy + 26, near, cy + 26, 'marker-end="url(#arr)"'))
        b.append(text(mid, cy + 64, sai, 24))
    return W, H, b


def background():
    W, H = 1660, 760
    cards = [
        ("Objetivos", "Alinhar treino e nutrição; foco em baixa renda; não mudar a rotina"),
        ("Stakeholders", "Corredor (App), Nutricionista e Assessoria CNPJ (Portal), Belkis, CFN/ANPD"),
        ("Funcionalidades", "Login CNPJ↔CPF, perfil, lista de compras, voz (speech-to-text), relatório semanal"),
        ("Domínio e regras", "Guia Alimentar (Gov.); Qtd × Compra;\nvalidação obrigatória da nutricionista"),
        ("Restrições e RNFs", "Não é white-label; sigilo LGPD; ética CFN; baixa fricção no app"),
        ("Integrações e exceções", "API de voz (MVP); fora do MVP: Strava, Maps e exames; falha de áudio"),
        ("Dúvidas a validar", "Quem custeia a nutricionista? Treino sem Strava? Alergias no cadastro?"),
    ]
    cw, ch = 560, 150
    lx, rx = 20, W - 20 - cw
    left = [(lx, 30 + i * 180) for i in range(4)]          # 4 à esquerda
    right = [(rx, 120 + i * 180) for i in range(3)]        # 3 à direita
    pos = left + right
    rcx, rcy, rw, rh = W // 2, H // 2, 300, 150
    b = []
    for (x, y) in pos:  # ramos
        ex = x + cw if x == lx else x
        sx = rcx - rw // 2 if x == lx else rcx + rw // 2
        b.append(f'<path d="M{sx},{rcy} C{(sx+ex)//2},{rcy} {(sx+ex)//2},{y+ch//2} {ex},{y+ch//2}" '
                 f'fill="none" stroke="{GREEN}" stroke-width="3"/>')
    b += [f'<rect x="{rcx-rw//2}" y="{rcy-rh//2}" width="{rw}" height="{rh}" rx="75" fill="{GREEN}"/>',
          text(rcx, rcy - 2, "Palpite", 44, "bold", "#FFFFFF"),
          text(rcx, rcy + 38, "FoodTech B2B2C", 24, "normal", "#DDEBE1")]
    for (x, y), (title, body) in zip(pos, cards):
        b.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="16" fill="{TINT}" stroke="{GREEN}" stroke-width="2"/>')
        b.append(text(x + 26, y + 42, title, 27, "bold", ORANGE if title == "Dúvidas a validar" else GREEN, "start"))
        for i, ln in enumerate(body.split("\n") if "\n" in body else textwrap.wrap(body, 42)):
            b.append(text(x + 26, y + 84 + i * 32, ln, 24, anchor="start"))
    return W, H, b


def render(name, w, h, body):
    OUT.mkdir(parents=True, exist_ok=True)
    s = svg(w, h, body)
    (OUT / f"{name}.svg").write_text(s, encoding="utf-8")
    html = OUT / f".{name}.html"
    html.write_text(f'<!doctype html><meta charset="utf-8"><style>html,body{{margin:0}}</style>{s}', encoding="utf-8")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                    f"--window-size={w},{h}", f"--screenshot={OUT / (name + '.png')}", html.as_uri()],
                   check=True, capture_output=True)
    html.unlink()
    print("ok", OUT / f"{name}.png")


if __name__ == "__main__":
    render("background-mapa-mental", *background())
    render("casos-de-uso", *casos_de_uso())
    render("contexto-de-trabalho", *contexto())
