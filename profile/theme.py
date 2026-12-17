"""Paleta, fontes e primitivas SVG usadas pelos geradores do perfil.

Os SVGs são exibidos pelo GitHub como <img>: não carregam fontes externas,
por isso as pilhas de fonte terminam em fontes de sistema.
"""
from html import escape

BG = "#0b0f0e"
PANEL = "#111816"
PANEL_HI = "#16201d"
BORDER = "#22302c"
TEXT = "#e8eeec"
BODY = "#b4c0bc"
MUTED = "#7b8a85"
FAINT = "#3a4a45"

EMERALD = "#34d399"
EMERALD_DEEP = "#059669"
AMBER = "#fbbf24"
CORAL = "#fb7185"
SKY = "#7dd3fc"

SANS = "'Segoe UI',Inter,Roboto,'Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Cascadia Code',Consolas,'SF Mono',Menlo,monospace"

# Largura média de um caractere mono em relação ao tamanho da fonte (estimativa
# usada para dimensionar etiquetas sem medir texto, o que SVG estático não faz).
MONO_ADVANCE = 0.62


def esc(value) -> str:
    return escape(str(value), quote=True)


def document(width: int, height: int, body: str, title: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img">\n'
        f"<title>{esc(title)}</title>\n{body}\n</svg>\n"
    )


def text(x, y, content, size=16, fill=TEXT, font=SANS, weight=400, anchor="start", extra=""):
    return (
        f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}" {extra}>{esc(content)}</text>'
    )


def panel(width: int, height: int, radius: int = 12) -> str:
    return (
        f'<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="{radius}" '
        f'fill="{PANEL}" stroke="{BORDER}"/>'
    )


def pill(x, y, label, color=EMERALD, size=11) -> tuple[str, float]:
    """Etiqueta arredondada; devolve o SVG e a largura ocupada."""
    width = round(len(label) * size * MONO_ADVANCE + 20, 1)
    body = (
        f'<rect x="{x}" y="{y}" width="{width}" height="24" rx="12" fill="{color}" '
        f'fill-opacity=".10" stroke="{color}" stroke-opacity=".45"/>'
        + text(round(x + width / 2, 1), y + 16.5, label, size, color, MONO, 600, "middle")
    )
    return body, width


def pills(x, y, labels, color=EMERALD, gap=8, size=11) -> str:
    out = []
    for label in labels:
        body, width = pill(x, y, label, color, size)
        out.append(body)
        x += width + gap
    return "".join(out)


def wrap(content: str, max_chars: int) -> list[str]:
    """Quebra texto em linhas de até max_chars, sem cortar palavras."""
    lines, current = [], ""
    for word in content.split():
        candidate = f"{current} {word}".strip()
        if len(candidate) > max_chars and current:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    return lines
