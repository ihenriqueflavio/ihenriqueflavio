"""Conteúdo do perfil. Para atualizar textos, edite aqui e rode gen_assets.py.

Cada número abaixo tem origem conhecida: publicações da EMTEC e da Prefeitura,
o painel do MAPE.IA (16/12/2026) e o repositório da dissertação.
"""

USER = "ihenriqueflavio"
MAPEIA_VIDEO_URL = (
    "https://emtecjf.com.br/videos/"
    "mape-ia-inteligencia-artificial-para-transformar-informacoes-em-oportunidades-pa-fee6f4"
)
NAME = "Flávio Henrique"
CITY = "Juiz de Fora, MG"
ROLE_LINE = "ENGENHEIRO DE SOFTWARE"
FOCUS_LINE = "GOVTECH · IA APLICADA · SAÚDE DIGITAL · SUS"
HEADER_ALT = "Flávio Henrique: engenheiro de software"
MOTTO ="Acredito em IA que mostra a fonte de cada número."

TYPED_LINES = [
    "lendo 1.906 normas da saúde com IA",
    "abrindo as filas do SUS ao cidadão",
    "tramitando processos públicos com IA",
    "levando protótipos de IA à produção",
]

CODE_LINES = [
    ("cidade", "Juiz de Fora, MG"),
    ("cargo", "Dir. de Inovação · EMTEC"),
    ("mestrado", "Saúde Digital · UERJ"),
    ("foco", ["GovTech", "IA", "SUS"]),
    ("lema", "IA que mostra a fonte"),
]

ABOUT = (
    "Comecei em 2013 como estagiário na regulação da saúde de Juiz de Fora e passei anos "
    "na gestão do SUS municipal. Hoje estou Diretor de Inovação e Comercial da EMTEC, a "
    "empresa pública de tecnologia da cidade, e mestrando em Telessaúde e Saúde Digital "
    "na UERJ. Desenho a arquitetura, escrevo o código e coloco IA em produção no setor público."
)

ABOUT_METRICS = [
    ("2013", "primeiro dia na", "regulação do SUS"),
    ("200+", "municípios com a fila", "do SUS aberta ao cidadão"),
    ("1.906", "normas da saúde lidas", "e conferidas pelo MAPE.IA"),
]

ACHIEVEMENTS = [
    {
        "year": "2026",
        "title": "Ministério da Saúde · SEIDIGI",
        "detail": "Soluções da EMTEC habilitadas para a transformação digital do SUS",
        "color": "sky",
    },
    {
        "year": "2026",
        "title": "Observatório de Boas Práticas da APS",
        "detail": "BuscaSaudeJF reconhecido pela Secretaria de Estado de Saúde de MG",
        "color": "amber",
    },
    {
        "year": "2026",
        "title": "III Encontro Rede Gov.Br",
        "detail": "MAPE.IA apresentado a convite do Governo Federal",
        "color": "emerald",
    },
    {
        "year": "2025",
        "title": "20ª Mostra Brasil, aqui tem SUS · CONASEMS",
        "detail": "BuscaSaudeJF e MAPE.IA, de minha autoria, apresentados no Congresso Nacional",
        "color": "amber",
    },
    {
        "year": "2025",
        "title": "Experiências Inovadoras em Atenção Especializada",
        "detail": "BuscaSaudeJF selecionado · Feluma, Ministério da Saúde e OPAS/OMS",
        "color": "sky",
    },
    {
        "year": "2024",
        "title": "Moção de Aplauso nº 092/2024",
        "detail": "Câmara Municipal de Juiz de Fora",
        "color": "coral",
    },
    {
        "year": "2023",
        "title": "XXXVII Congresso CONASEMS",
        "detail": "Expositor na feira do Congresso Nacional de Secretarias Municipais de Saúde",
        "color": "emerald",
    },
]

PROJECTS = [
    {
        "slug": "mapeia",
        "name": "MAPE.IA",
        "kicker": "IA · SAÚDE · EMTEC",
        "status": "EM PRODUÇÃO",
        "metric": "1.906 normas",
        "summary": (
            "IA que lê portarias e resoluções do SUS, acha o valor destinado a cada "
            "município e confronta com o que foi pago. Nenhum número sem a fonte."
        ),
        "stack": ["TypeScript", "Node", "LLM", "OpenSearch"],
        "url": MAPEIA_VIDEO_URL,
    },
    {
        "slug": "govdoqui",
        "name": "GovDoqui",
        "kicker": "GOVTECH · IA · AUTORAL",
        "status": "EM CONSTRUÇÃO",
        "metric": "13 módulos",
        "summary": (
            "Tramitação de documentos para prefeituras e câmaras. A IA lê o processo "
            "inteiro e resume o que importa, com a peça de origem ao lado."
        ),
        "stack": ["TypeScript", "Fastify", "React", "IA local"],
        "url": "https://www.govdoqui.com.br",
    },
    {
        "slug": "buscasaude",
        "name": "BuscaSaudeJF",
        "kicker": "TRANSPARÊNCIA · SUS",
        "status": "NO AR",
        "metric": "200+ municípios",
        "summary": (
            "O cidadão acompanha a sua posição na fila de consultas e exames do SUS, "
            "em Juiz de Fora e nos municípios da região atendidos pela cidade."
        ),
        "stack": ["Dados", "BI", "Web"],
        "url": "https://buscasaudejf.pjf.mg.gov.br",
    },
    {
        "slug": "infoco",
        "name": "inFoco",
        "kicker": "MESTRADO · UERJ",
        "status": "PESQUISA",
        "metric": "17.027 relatos",
        "summary": (
            "Vigilância participativa da dengue: o cidadão denuncia o foco do mosquito "
            "e o sistema ordena a fila do agente de endemias."
        ),
        "stack": ["TypeScript", "PostgreSQL", "ML"],
        "url": "",
    },
    {
        "slug": "pronto",
        "name": "PRONTO!",
        "kicker": "SAÚDE DIGITAL · GESTÃO",
        "status": "EM PRODUÇÃO",
        "metric": "gestor do projeto",
        "summary": (
            "Prontuário eletrônico e gestão integrada da rede municipal de saúde, já em "
            "toda a atenção primária e na UPA Regional Leste."
        ),
        "stack": ["Prontuário", "Rede SUS", "Gestão"],
        "url": "https://www.pjf.mg.gov.br/noticias/view.php?modo=link2&idnoticia2=86032",
    },
    {
        "slug": "edital",
        "name": "Edital de Oportunidades",
        "kicker": "INOVAÇÃO ABERTA · EMTEC",
        "status": "PERMANENTE",
        "metric": "15 eixos",
        "summary": (
            "Chamada pública para empresas e ICTs codesenvolverem soluções com a empresa "
            "pública, com receita repartida e propriedade intelectual compartilhada."
        ),
        "stack": ["Lei 13.303", "Parcerias", "GovTech"],
        "url": "https://emtecjf.com.br",
    },
    {
        "slug": "videos",
        "name": "EMTEC em Vídeos",
        "kicker": "AUDIOVISUAL · AGENTES DE IA",
        "status": "NO AR",
        "metric": "EMTEC + LinkedIn",
        "summary": (
            "Cuido de todo o audiovisual da EMTEC e do meu LinkedIn: estratégia, roteiro e "
            "edição, com agentes de IA acelerando cada etapa da produção."
        ),
        "stack": ["Agentes de IA", "Roteiro", "Motion", "Marketing"],
        "url": "https://emtecjf.com.br/videos",
    },
]

TIMELINE = [
    ("2013", "Estágio na regulação", "da saúde de JF"),
    ("2016", "Sistemas de Informação", "IF Sudeste MG"),
    ("2019", "Servidor público", "concursado"),
    ("2021", "Gestão da saúde", "municipal (SUS)"),
    ("2023", "BuscaSaudeJF", "no ar"),
    ("2024", "Mestrado em Saúde", "Digital · UERJ"),
    ("2025", "Diretor de Inovação", "e IA · EMTEC"),
    ("2026", "Diretor de Inovação", "e Comercial · EMTEC"),
]

SECTIONS = {
    "about": ("01", "whoami", "SOBRE"),
    "wins": ("02", "cat reconhecimentos.md", "RECONHECIMENTOS"),
    "projects": ("03", "ls ~/projetos", "PROJETOS"),
    "path": ("04", "git log --trajetoria", "TRAJETÓRIA"),
    "stack": ("05", "cat stack.json", "TECNOLOGIAS"),
    "stats": ("06", "gh status", "ATIVIDADE"),
    "contact": ("07", "./contato.sh", "CONTATO"),
}

VIDEO = {
    "url": MAPEIA_VIDEO_URL,
    "image": "mapeia-video.jpg",
    "kicker": "VÍDEO · 0:54",
    "title": "MAPE.IA em menos de um minuto",
    "caption": "Roteiro e edição feitos por mim, com agentes de IA",
}
