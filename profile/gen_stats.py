"""Gera os cards de atividade com dados reais da conta, incluindo repositórios privados.

Requer GH_TOKEN: token do próprio dono do perfil com escopos `repo` e `read:org`
(o calendário só inclui contribuições privadas quando o token é do próprio usuário).
"""
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

from theme import (
    AMBER, BORDER, EMERALD, MONO, MUTED, PANEL_HI, SANS, SKY, TEXT, CORAL, document, panel, text,
)

OUT = Path(__file__).parent
USER = os.environ.get("GH_USER", "ihenriqueflavio")
API = "https://api.github.com/graphql"
TIMEOUT_S = 60

# Linguagens de marcação, configuração ou geradas, que distorcem o gráfico.
IGNORED_LANGS = {
    "HTML", "CSS", "SCSS", "Less", "Dockerfile", "Shell", "PowerShell", "Batchfile", "Makefile",
    "Procfile", "Jupyter Notebook", "TeX", "Handlebars", "EJS", "Mustache", "Hack", "Scheme", "XSLT",
}
HEAT_LEVELS = ["#16201d", "#0f4d3a", "#0f766e", "#10b981", "#6ee7b7"]

Q_YEAR = """query($login:String!,$from:DateTime!,$to:DateTime!){
  user(login:$login){ createdAt
    contributionsCollection(from:$from,to:$to){
      contributionCalendar{ totalContributions weeks{ contributionDays{ date contributionCount } } }
    } } }"""

Q_REPOS = """query($login:String!,$cursor:String){
  user(login:$login){
    repositories(first:100, after:$cursor, ownerAffiliations:[OWNER,COLLABORATOR,ORGANIZATION_MEMBER]){
      pageInfo{ hasNextPage endCursor }
      nodes{ isFork languages(first:15, orderBy:{field:SIZE,direction:DESC}){
        edges{ size node{ name color } } } } } } }"""


# ------------------------------------------------------------------ coleta
def graphql(query: str, variables: dict, token: str) -> dict:
    request = urllib.request.Request(
        API,
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=TIMEOUT_S) as response:
        payload = json.load(response)
    if payload.get("errors"):
        raise RuntimeError(f"GraphQL: {payload['errors']}")
    return payload["data"]


def contributions(token: str, start: datetime, end: datetime) -> dict:
    variables = {"login": USER, "from": start.isoformat(), "to": end.isoformat()}
    return graphql(Q_YEAR, variables, token)["user"]


def language_shares(token: str) -> tuple[list[tuple[str, str, float]], int]:
    """Média da participação de cada linguagem por repositório: um repo enorme não domina."""
    shares, colors, projects, cursor = {}, {}, 0, None
    while True:
        page = graphql(Q_REPOS, {"login": USER, "cursor": cursor}, token)["user"]["repositories"]
        for repo in page["nodes"]:
            if repo["isFork"]:
                continue
            edges = [e for e in repo["languages"]["edges"] if e["node"]["name"] not in IGNORED_LANGS]
            repo_total = sum(e["size"] for e in edges)
            if not repo_total:
                continue
            projects += 1
            for edge in edges:
                name = edge["node"]["name"]
                shares[name] = shares.get(name, 0.0) + edge["size"] / repo_total
                colors[name] = edge["node"]["color"] or MUTED
        if not page["pageInfo"]["hasNextPage"]:
            break
        cursor = page["pageInfo"]["endCursor"]
    total = sum(shares.values()) or 1.0
    ranked = sorted(((n, colors[n], v * 100 / total) for n, v in shares.items()), key=lambda x: -x[2])
    return ranked, projects


def collect(token: str) -> dict:
    now = datetime.now(timezone.utc)
    recent = contributions(token, now - timedelta(days=365), now)
    created = datetime.fromisoformat(recent["createdAt"].replace("Z", "+00:00"))
    calendar = [[(d["date"], d["contributionCount"]) for d in week["contributionDays"]]
                for week in recent["contributionsCollection"]["contributionCalendar"]["weeks"]]
    total = 0
    for year in range(created.year, now.year + 1):
        start = datetime(year, 1, 1, tzinfo=timezone.utc)
        end = min(datetime(year, 12, 31, 23, 59, 59, tzinfo=timezone.utc), now)
        year_data = contributions(token, start, end)["contributionsCollection"]
        total += year_data["contributionCalendar"]["totalContributions"]
    langs, projects = language_shares(token)
    return {
        "total": total, "since": created.year, "years": now.year - created.year, "projects": projects,
        "last_year": recent["contributionsCollection"]["contributionCalendar"]["totalContributions"],
        "langs": langs, "calendar": calendar,
    }


# ------------------------------------------------------------------ desenho
def thousands(value: int) -> str:
    return f"{value:,}".replace(",", ".")


def stats_card(data: dict) -> str:
    width, height = 880, 150
    tiles = [
        (thousands(data["total"]), "CONTRIBUIÇÕES", "inclui privadas", EMERALD),
        (str(data["years"]), "ANOS NO GITHUB", f"desde {data['since']}", AMBER),
        (thousands(data["last_year"]), "NO ÚLTIMO ANO", "contribuições", SKY),
        (thousands(data["projects"]), "PROJETOS", "com código", CORAL),
    ]
    tile_w, gap, x0 = 197, 14, 20
    body = [panel(width, height)]
    for i, (value, label, note, color) in enumerate(tiles):
        x = x0 + i * (tile_w + gap)
        body.append(
            f'<rect x="{x}" y="20" width="{tile_w}" height="110" rx="10" fill="{PANEL_HI}" stroke="{BORDER}"/>'
            f'<rect x="{x}" y="20" width="3" height="110" rx="1.5" fill="{color}"/>'
            + text(x + 22, 70, value, 34, TEXT, SANS, 800)
            + text(x + 22, 96, label, 11.5, color, MONO, 700, "start", 'letter-spacing="1.5"')
            + text(x + 22, 114, note, 11.5, MUTED, MONO)
        )
    title = (f"{data['total']} contribuições desde {data['since']}, {data['years']} anos no GitHub, "
             f"{data['last_year']} no último ano, {data['projects']} projetos com código")
    return document(width, height, "".join(body), title)


def langs_card(data: dict, top: int = 8) -> str:
    width, height = 880, 150
    langs = [lang for lang in data["langs"][:top] if lang[2] >= 1.0]  # abaixo de 1% vira ruído
    if not langs:
        body = panel(width, height) + text(width / 2, 80, "sem dados de linguagens", 14, MUTED, MONO, 400, "middle")
        return document(width, height, body, "Sem dados de linguagens")
    shown = sum(p for _, _, p in langs) or 1.0
    bar_x, bar_w, x = 28, width - 56, 28.0
    segments, legend = [], []
    for i, (name, color, pct) in enumerate(langs):
        seg_w = bar_w * pct / shown
        segments.append(f'<rect x="{x:.1f}" y="36" width="{max(seg_w - 2, 1):.1f}" height="14" fill="{color}"/>')
        x += seg_w
        col, row = i % 4, i // 4
        lx, ly = 28 + col * 210, 88 + row * 30
        legend.append(
            f'<circle cx="{lx + 6}" cy="{ly - 4}" r="5" fill="{color}"/>'
            + text(lx + 20, ly, name, 13.5, TEXT, SANS, 600)
            + text(lx + 190, ly, f"{pct * 100 / shown:.1f}%", 12, MUTED, MONO, 400, "end")
        )
    body = (
        panel(width, height)
        + f'<clipPath id="bar"><rect x="{bar_x}" y="36" width="{bar_w}" height="14" rx="7"/></clipPath>'
        + text(28, 26, "LINGUAGENS MAIS USADAS · média por projeto, inclui privados", 11, MUTED, MONO,
               400, "start", 'letter-spacing="1.2"')
        + f'<g clip-path="url(#bar)">{"".join(segments)}</g>'
        + "".join(legend)
    )
    title = ", ".join(f"{n} {p * 100 / shown:.0f}%" for n, _, p in langs)
    return document(width, height, body, f"Linguagens mais usadas: {title}")


def heat_level(count: int, thresholds: list[int]) -> str:
    if count <= 0:
        return HEAT_LEVELS[0]
    level = 1 + sum(count > t for t in thresholds)
    return HEAT_LEVELS[min(level, len(HEAT_LEVELS) - 1)]


def quartiles(values: list[int]) -> list[int]:
    positive = sorted(v for v in values if v > 0)
    if not positive:
        return [0, 0, 0]
    return [positive[int(len(positive) * q)] for q in (0.25, 0.5, 0.75)]


def heatmap_card(data: dict) -> str:
    width, height, cell, gap = 880, 176, 12, 3
    weeks = data["calendar"][-53:]
    thresholds = quartiles([n for week in weeks for _, n in week])
    x0, y0 = 40, 44
    cells, months, last_month = [], [], None
    for w, week in enumerate(weeks):
        x = x0 + w * (cell + gap)
        for day, count in week:
            weekday = (datetime.fromisoformat(day).weekday() + 1) % 7  # domingo = 0
            y = y0 + weekday * (cell + gap)
            cells.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2.5" '
                         f'fill="{heat_level(count, thresholds)}"><title>{day}: {count}</title></rect>')
        month = week[0][0][5:7]
        if month != last_month and w < len(weeks) - 2:
            months.append(text(x, y0 - 10, MONTHS[int(month) - 1], 10.5, MUTED, MONO))
            last_month = month
    legend_x = width - 40 - len(HEAT_LEVELS) * 15
    legend = "".join(f'<rect x="{legend_x + i * 15}" y="{height - 28}" width="11" height="11" rx="2" fill="{c}"/>'
                     for i, c in enumerate(HEAT_LEVELS))
    body = (
        panel(width, height) + "".join(months) + "".join(cells)
        + text(40, height - 18, f"{thousands(data['last_year'])} contribuições no último ano", 12, TEXT, MONO)
        + text(legend_x - 8, height - 18, "menos", 10.5, MUTED, MONO, 400, "end")
        + legend
        + text(legend_x + len(HEAT_LEVELS) * 15 + 4, height - 18, "mais", 10.5, MUTED, MONO)
    )
    return document(width, height, body, f"{data['last_year']} contribuições no último ano")


MONTHS = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]


def main() -> int:
    token = os.environ.get("GH_TOKEN", "").strip()
    if not token:
        print("GH_TOKEN ausente: defina um token do dono do perfil.", file=sys.stderr)
        return 1
    try:
        data = collect(token)
    except (urllib.error.URLError, RuntimeError, KeyError, TypeError) as error:
        print(f"falha ao consultar a API do GitHub: {error}", file=sys.stderr)
        return 1
    outputs = {"stats.svg": stats_card(data), "langs.svg": langs_card(data), "heatmap.svg": heatmap_card(data)}
    for name, svg in outputs.items():
        (OUT / name).write_text(svg, encoding="utf-8")
        print(f"gerado {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
