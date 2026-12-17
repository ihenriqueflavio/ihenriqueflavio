"""Gera os SVGs estáticos do perfil (cabeçalho, seções, cards) a partir de content.py."""
import base64
from pathlib import Path

import content as c
from theme import (
    AMBER, BG, BODY, BORDER, CORAL, EMERALD, EMERALD_DEEP, FAINT, MONO, MONO_ADVANCE, MUTED,
    PANEL, PANEL_HI, SANS, SKY, TEXT, document, esc, panel, pill, pills, text, wrap,
)

OUT = Path(__file__).parent
ACCENTS = {"emerald": EMERALD, "amber": AMBER, "sky": SKY, "coral": CORAL}
STATUS_COLORS = {"EM PRODUÇÃO": EMERALD, "NO AR": EMERALD, "EM CONSTRUÇÃO": AMBER,
                 "PESQUISA": SKY, "PERMANENTE": CORAL}


# ------------------------------------------------------------------ cabeçalho
def typing_clip(index: int, total: int, width: float, cycle: float) -> str:
    """Clip que digita, segura e apaga a linha `index` dentro de um ciclo de `total` linhas."""
    start, end = index / total, (index + 1) / total
    slot = end - start
    frames = [(0.0, 0), (start, 0), (start + slot * 0.38, width), (start + slot * 0.9, width),
              (end, 0), (1.0, 0)]
    unique = []
    for key, value in frames:
        if unique and abs(unique[-1][0] - key) < 1e-9:
            unique[-1] = (key, value)
        else:
            unique.append((key, value))
    key_times = ";".join(f"{k:.4f}" for k, _ in unique)
    values = ";".join(f"{v:.1f}" for _, v in unique)
    return (
        f'<clipPath id="type{index}"><rect x="96" y="226" height="34" width="0">'
        f'<animate attributeName="width" dur="{cycle}s" repeatCount="indefinite" calcMode="linear" '
        f'keyTimes="{key_times}" values="{values}"/></rect></clipPath>'
    )


def code_value(value) -> str:
    if isinstance(value, list):
        inner = ", ".join(f"&quot;{esc(v)}&quot;" for v in value)
        return f"[{inner}]"
    return f"&quot;{esc(value)}&quot;"


def code_window() -> str:
    x0, y0, width, height = 690, 70, 456, 224
    rows = [f'<tspan fill="{CORAL}">const</tspan><tspan fill="{TEXT}"> flavio</tspan>'
            f'<tspan fill="{MUTED}"> = {{</tspan>']
    rows += [f'<tspan fill="{SKY}">  {key}</tspan><tspan fill="{MUTED}">: </tspan>'
             f'<tspan fill="{EMERALD}">{code_value(value)}</tspan><tspan fill="{MUTED}">,</tspan>'
             for key, value in c.CODE_LINES]
    rows.append(f'<tspan fill="{MUTED}">}}</tspan>')
    lines = []
    for i, row in enumerate(rows):
        y = 128 + i * 25
        lines.append(
            f'<text x="{x0 + 52}" y="{y}" font-family="{MONO}" font-size="13.5" opacity="0" '
            f'xml:space="preserve">{row}<animate attributeName="opacity" from="0" to="1" '
            f'dur=".35s" begin="{0.6 + i * 0.22:.2f}s" fill="freeze"/></text>'
            + text(x0 + 32, y, i + 1, 12, FAINT, MONO, 400, "end")
        )
    cursor_y = 128 + (len(rows) - 1) * 25 - 13
    return (
        f'<rect x="{x0}" y="{y0}" width="{width}" height="{height}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>'
        f'<path d="M{x0} {y0 + 12} a12 12 0 0 1 12 -12 h{width - 24} a12 12 0 0 1 12 12 v18 h-{width}z" '
        f'fill="{PANEL_HI}"/>'
        f'<circle cx="{x0 + 20}" cy="{y0 + 16}" r="5.5" fill="#ff5f57"/>'
        f'<circle cx="{x0 + 38}" cy="{y0 + 16}" r="5.5" fill="#febc2e"/>'
        f'<circle cx="{x0 + 56}" cy="{y0 + 16}" r="5.5" fill="#28c840"/>'
        + text(x0 + width / 2, y0 + 20, "flavio.ts", 12, MUTED, MONO, 400, "middle")
        + "".join(lines)
        + f'<rect x="{x0 + 66}" y="{cursor_y}" width="9" height="16" fill="{EMERALD}" opacity="0">'
        f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.01;.5;.51;1" dur="1s" '
        f'begin="{0.6 + len(rows) * 0.22:.2f}s" repeatCount="indefinite"/></rect>'
    )


def header() -> str:
    width, height, cycle = 1200, 360, 14
    clips = "".join(
        typing_clip(i, len(c.TYPED_LINES), round(len(line) * 19 * MONO_ADVANCE + 4, 1), cycle)
        for i, line in enumerate(c.TYPED_LINES)
    )
    typed = "".join(
        f'<g clip-path="url(#type{i})">{text(96, 250, line, 19, TEXT, MONO)}</g>'
        for i, line in enumerate(c.TYPED_LINES)
    )
    body = f"""<defs>
  <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">
    <path d="M28 0H0V28" fill="none" stroke="{EMERALD}" stroke-opacity=".06"/>
  </pattern>
  <radialGradient id="glowA" cx=".14" cy=".18" r=".55"><stop offset="0" stop-color="{EMERALD_DEEP}" stop-opacity=".32"/><stop offset="1" stop-color="{EMERALD_DEEP}" stop-opacity="0"/></radialGradient>
  <radialGradient id="glowB" cx=".88" cy=".95" r=".5"><stop offset="0" stop-color="{AMBER}" stop-opacity=".12"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>
  <linearGradient id="nameFill" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="{EMERALD}"/><stop offset="1" stop-color="{AMBER}"/></linearGradient>
  <clipPath id="reveal"><rect x="0" y="0" width="0" height="{height}"><animate attributeName="width" from="0" to="680" dur="1.3s" begin=".15s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 .7 .2 1"/></rect></clipPath>
  {clips}
</defs>
<rect width="{width}" height="{height}" rx="14" fill="{BG}"/>
<rect width="{width}" height="{height}" rx="14" fill="url(#grid)"/>
<rect width="{width}" height="{height}" rx="14" fill="url(#glowA)"/>
<rect width="{width}" height="{height}" rx="14" fill="url(#glowB)"/>
<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="14" fill="none" stroke="{BORDER}"/>
<circle cx="66" cy="52" r="4.5" fill="{EMERALD}"><animate attributeName="opacity" values="1;.25;1" dur="1.8s" repeatCount="indefinite"/></circle>
{text(80, 57, f"~/{c.USER}  ·  online  ·  {c.CITY}", 12.5, MUTED, MONO, 400, "start", 'letter-spacing="1.5"')}
<g clip-path="url(#reveal)">{text(58, 150, c.NAME, 70, "url(#nameFill)", SANS, 800, "start", 'letter-spacing="-2"')}</g>
<rect x="62" y="170" width="0" height="4" rx="2" fill="{EMERALD}"><animate attributeName="width" from="0" to="120" dur=".9s" begin=".9s" fill="freeze"/></rect>
<rect x="188" y="170" width="0" height="4" rx="2" fill="{AMBER}"><animate attributeName="width" from="0" to="36" dur=".6s" begin="1.3s" fill="freeze"/></rect>
{text(62, 206, c.ROLE_LINE, 14, EMERALD, MONO, 600, "start", 'letter-spacing="2"')}
{text(64, 250, "›", 22, AMBER, MONO, 700)}
{typed}
{text(64, 292, c.FOCUS_LINE, 12, MUTED, MONO, 400, "start", 'letter-spacing="2.5"')}
{code_window()}"""
    return document(width, height, body, c.HEADER_ALT)


# ------------------------------------------------------------------ seções
def section_title(number: str, command: str, label: str) -> str:
    width, height = 880, 50
    prompt = f"flavio@github:~$ {command}"
    cursor_x = round(52 + len(prompt) * 15 * MONO_ADVANCE + 4, 1)
    body = (
        panel(width, height, 10)
        + f'<rect x="0" y="12" width="4" height="26" rx="2" fill="{EMERALD}"/>'
        + text(22, 31, number, 13, AMBER, MONO, 700)
        + f'<text x="52" y="31" font-family="{MONO}" font-size="15">'
        f'<tspan fill="{EMERALD}">flavio@github</tspan><tspan fill="{MUTED}">:</tspan>'
        f'<tspan fill="{SKY}">~</tspan><tspan fill="{MUTED}">$ </tspan>'
        f'<tspan fill="{TEXT}" font-weight="700">{esc(command)}</tspan></text>'
        + f'<rect x="{cursor_x}" y="18" width="9" height="17" fill="{EMERALD}">'
        f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" '
        f'repeatCount="indefinite"/></rect>'
        + text(858, 30, label, 11, MUTED, MONO, 400, "end", 'letter-spacing="2"')
    )
    return document(width, height, body, f"{number} / {label.capitalize()}")


def about_card() -> str:
    width = 880
    lines = wrap(c.ABOUT, 96)
    text_top = 46
    para = "".join(text(36, text_top + i * 25, line, 15.5, BODY) for i, line in enumerate(lines))
    motto_y = text_top + len(lines) * 25 + 18
    tiles_y = motto_y + 30
    tile_w, gap = 260, 22
    tiles = []
    for i, (value, line1, line2) in enumerate(c.ABOUT_METRICS):
        x = 36 + i * (tile_w + gap)
        tiles.append(
            f'<rect x="{x}" y="{tiles_y}" width="{tile_w}" height="92" rx="10" fill="{PANEL_HI}" stroke="{BORDER}"/>'
            + text(x + 20, tiles_y + 42, value, 30, EMERALD if i != 1 else AMBER, SANS, 800)
            + text(x + 20, tiles_y + 64, line1, 12.5, MUTED, MONO)
            + text(x + 20, tiles_y + 80, line2, 12.5, MUTED, MONO)
        )
    height = tiles_y + 92 + 32
    body = (
        panel(width, height)
        + f'<rect x="36" y="{motto_y - 17}" width="3" height="24" rx="1.5" fill="{AMBER}"/>'
        + para
        + text(50, motto_y, c.MOTTO, 16, TEXT, SANS, 600, "start", 'font-style="italic"')
        + "".join(tiles)
    )
    return document(width, height, body, c.ABOUT)


def achievements() -> str:
    width, card_w, card_h, gap = 880, 419, 112, 18
    cards = []
    for i, item in enumerate(c.ACHIEVEMENTS):
        x = (i % 2) * (card_w + gap) + 12
        y = (i // 2) * (card_h + gap) + 12
        color = ACCENTS[item["color"]]
        title_lines = wrap(item["title"], 34)
        detail_lines = wrap(item["detail"], 44)
        title_svg = "".join(text(x + 86, y + 34 + j * 20, t, 15.5, TEXT, SANS, 700)
                            for j, t in enumerate(title_lines))
        detail_top = y + 34 + len(title_lines) * 20 + 2
        detail_svg = "".join(text(x + 86, detail_top + j * 18, d, 12.5, MUTED, SANS)
                             for j, d in enumerate(detail_lines))
        cards.append(
            f'<rect x="{x}" y="{y}" width="{card_w}" height="{card_h}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>'
            f'<circle cx="{x + 44}" cy="{y + card_h / 2}" r="24" fill="{color}" fill-opacity=".10" '
            f'stroke="{color}" stroke-opacity=".55"/>'
            f'<circle cx="{x + 44}" cy="{y + card_h / 2}" r="24" fill="none" stroke="{color}" stroke-opacity=".5">'
            f'<animate attributeName="r" values="24;30;24" dur="3s" begin="{i * 0.4:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="stroke-opacity" values=".5;0;.5" dur="3s" begin="{i * 0.4:.1f}s" '
            f'repeatCount="indefinite"/></circle>'
            + text(x + 44, y + card_h / 2 + 5, item["year"], 13, color, MONO, 700, "middle")
            + title_svg + detail_svg
        )
    rows = (len(c.ACHIEVEMENTS) + 1) // 2
    height = rows * card_h + (rows - 1) * gap + 24
    summary = "; ".join(f"{a['title']} ({a['year']}): {a['detail']}" for a in c.ACHIEVEMENTS)
    return document(width, height, "".join(cards), summary)


def project_card(project: dict) -> str:
    width, height = 430, 250
    status_color = STATUS_COLORS[project["status"]]
    status_w = round(len(project["status"]) * 10.5 * MONO_ADVANCE + 34, 1)
    status_x = width - 24 - status_w
    metric_body, _ = pill(24, 86, project["metric"], AMBER, 10.5)
    summary = "".join(text(24, 136 + i * 22, line, 14, BODY)
                      for i, line in enumerate(wrap(project["summary"], 52)))
    arrow = text(width - 24, 226, "↗", 16, MUTED, SANS, 700, "end") if project["url"] else ""
    body = f"""<defs>
<linearGradient id="scan" x1="0" x2="1"><stop offset="0" stop-color="{EMERALD}" stop-opacity="0"/><stop offset=".5" stop-color="{EMERALD}"/><stop offset="1" stop-color="{EMERALD}" stop-opacity="0"/></linearGradient>
<clipPath id="frame"><rect width="{width}" height="{height}" rx="12"/></clipPath>
<radialGradient id="corner" cx="1" cy="0" r=".9"><stop offset="0" stop-color="{status_color}" stop-opacity=".14"/><stop offset="1" stop-color="{status_color}" stop-opacity="0"/></radialGradient>
</defs>
{panel(width, height)}
<rect width="{width}" height="{height}" rx="12" fill="url(#corner)"/>
<g clip-path="url(#frame)"><rect x="-160" y="0" width="160" height="3" fill="url(#scan)"><animate attributeName="x" values="-160;{width};{width}" keyTimes="0;.6;1" dur="4.5s" repeatCount="indefinite"/></rect></g>
{text(24, 36, project["kicker"], 11, EMERALD, MONO, 700, "start", 'letter-spacing="2.5"')}
{text(24, 72, project["name"], 25, TEXT, SANS, 800)}
{metric_body}
<rect x="{status_x}" y="20" width="{status_w}" height="22" rx="11" fill="{status_color}" fill-opacity=".10" stroke="{status_color}" stroke-opacity=".5"/>
<circle cx="{status_x + 12}" cy="31" r="3.5" fill="{status_color}"><animate attributeName="opacity" values="1;.3;1" dur="1.6s" repeatCount="indefinite"/></circle>
{text(round(status_x + 12 + (status_w - 12) / 2, 1), 35, project["status"], 10.5, status_color, MONO, 700, "middle", 'letter-spacing=".5"')}
{summary}
{pills(24, 206, project["stack"], EMERALD, 7, 11)}
{arrow}"""
    return document(width, height, body, f"{project['name']}: {project['summary']}")


def timeline() -> str:
    width, height, axis_y = 880, 250, 125
    margin = 90  # espaço para o rótulo centralizado do primeiro e do último marco
    step = (width - 2 * margin) / (len(c.TIMELINE) - 1)
    nodes = []
    for i, (year, line1, line2) in enumerate(c.TIMELINE):
        x = round(margin + i * step, 1)
        above = i % 2 == 0
        color = AMBER if i == len(c.TIMELINE) - 1 else EMERALD
        stem_end = axis_y - 34 if above else axis_y + 34
        year_y = axis_y - 44 if above else axis_y + 56
        label_y = axis_y - 82 if above else axis_y + 76
        begin = f"{0.3 + i * 0.25:.2f}s"
        nodes.append(
            f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".4s" begin="{begin}" fill="freeze"/>'
            f'<line x1="{x}" y1="{axis_y}" x2="{x}" y2="{stem_end}" stroke="{BORDER}" stroke-width="1.5"/>'
            f'<circle cx="{x}" cy="{axis_y}" r="7" fill="{BG}" stroke="{color}" stroke-width="2.5"/>'
            f'<circle cx="{x}" cy="{axis_y}" r="2.5" fill="{color}"/>'
            + text(x, year_y, year, 15, color, MONO, 700, "middle")
            + text(x, label_y, line1, 12, TEXT, SANS, 600, "middle")
            + text(x, label_y + 16, line2, 11.5, MUTED, SANS, 400, "middle")
            + "</g>"
        )
    body = (
        panel(width, height)
        + f'<defs><linearGradient id="axis" x1="0" x2="1"><stop offset="0" stop-color="{EMERALD_DEEP}"/>'
        f'<stop offset="1" stop-color="{AMBER}"/></linearGradient></defs>'
        + f'<rect x="40" y="{axis_y - 1.5}" width="0" height="3" rx="1.5" fill="url(#axis)">'
        f'<animate attributeName="width" from="0" to="{width - 80}" dur="2.2s" begin=".2s" fill="freeze" '
        f'calcMode="spline" keyTimes="0;1" keySplines=".3 .6 .3 1"/></rect>'
        + "".join(nodes)
    )
    summary = "; ".join(f"{y}: {a} {b}" for y, a, b in c.TIMELINE)
    return document(width, height, body, summary)


def video_card(video: dict) -> str:
    """Card de vídeo no mesmo formato dos cards de projeto, para fechar a grade de dois em dois.

    A miniatura vai embutida (SVG em <img> não carrega URL externa) e recebe a mesma camada
    escura (mais forte nas capas claras, via "shade"), para que todas fiquem com o mesmo peso no tema.
    """
    width, height = 430, 250
    data = base64.b64encode((OUT / video["image"]).read_bytes()).decode()
    cx, cy = width - 74, 112
    tag = "FEITO COM IA"
    tag_w = round(len(tag) * 10.5 * MONO_ADVANCE + 24, 1)
    kicker = f"▶ VÍDEO · {video['duration']}"
    kicker_w = round(len(kicker) * 11 * MONO_ADVANCE + 40, 1)
    body = f"""<defs>
<clipPath id="frame"><rect width="{width}" height="{height}" rx="12"/></clipPath>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset=".35" stop-color="{BG}" stop-opacity=".25"/><stop offset=".95" stop-color="{BG}" stop-opacity=".96"/></linearGradient>
</defs>
<g clip-path="url(#frame)">
<rect width="{width}" height="{height}" fill="{PANEL}"/>
<image href="data:image/jpeg;base64,{data}" width="{width}" height="{height}" preserveAspectRatio="xMidYMid slice"/>
<rect width="{width}" height="{height}" fill="{BG}" fill-opacity="{video["shade"]}"/>
<rect width="{width}" height="{height}" fill="url(#fade)"/>
</g>
<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="12" fill="none" stroke="{BORDER}"/>
<rect x="20" y="20" width="{kicker_w}" height="24" rx="12" fill="{BG}" fill-opacity=".75"/>
{text(32, 36.5, kicker, 11, EMERALD, MONO, 700, "start", 'letter-spacing="1.5"')}
<rect x="{width - 20 - tag_w}" y="20" width="{tag_w}" height="24" rx="12" fill="{BG}" fill-opacity=".75" stroke="{AMBER}" stroke-opacity=".5"/>
{text(width - 20 - tag_w / 2, 36, tag, 10.5, AMBER, MONO, 700, "middle", 'letter-spacing=".5"')}
<circle cx="{cx}" cy="{cy}" r="26" fill="none" stroke="{EMERALD}" stroke-opacity=".6"><animate attributeName="r" values="26;38;26" dur="2.4s" repeatCount="indefinite"/><animate attributeName="stroke-opacity" values=".6;0;.6" dur="2.4s" repeatCount="indefinite"/></circle>
<circle cx="{cx}" cy="{cy}" r="26" fill="{EMERALD}"/>
<path d="M{cx - 8} {cy - 12} L{cx + 13} {cy} L{cx - 8} {cy + 12} Z" fill="{BG}"/>
{text(24, 200, video["title"], 22, TEXT, SANS, 800)}
{text(24, 226, video["caption"], 13.5, BODY)}
{text(width - 24, 226, "↗", 16, MUTED, SANS, 700, "end")}"""
    return document(width, height, body, f"Vídeo: {video['title']}. {video['caption']}.")


def footer() -> str:
    width, height = 1200, 110
    body = (
        f'<defs><linearGradient id="line" x1="0" x2="1"><stop offset="0" stop-color="{EMERALD}" stop-opacity="0"/>'
        f'<stop offset=".5" stop-color="{EMERALD}"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/>'
        f'</linearGradient></defs>'
        f'<rect x="200" y="20" width="800" height="2" fill="url(#line)"/>'
        + text(600, 62, "obrigado pela visita", 22, TEXT, SANS, 700, "middle")
        + text(600, 88, f"feito em {c.CITY}  ·  tecnologia pública, com fonte", 12, MUTED, MONO,
               400, "middle", 'letter-spacing="1.5"')
    )
    return document(width, height, body, "Obrigado pela visita")


def build() -> dict[str, str]:
    files = {
        "header.svg": header(),
        "about-card.svg": about_card(),
        "achievements.svg": achievements(),
        "timeline.svg": timeline(),
        "footer.svg": footer(),
    }
    files.update({f"title-{key}.svg": section_title(*value) for key, value in c.SECTIONS.items()})
    files.update({f"project-{p['slug']}.svg": project_card(p) for p in c.PROJECTS})
    files.update({f"video-{v['slug']}.svg": video_card(v) for v in c.VIDEOS})
    return files


def main() -> None:
    for name, svg in build().items():
        (OUT / name).write_text(svg, encoding="utf-8")
        print(f"gerado {name}")


if __name__ == "__main__":
    main()
