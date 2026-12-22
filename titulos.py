"""Transforma o nome de coluna do SQL em título de tabela: `corte_pct` vira `corte (%)`."""

import re

UNIDADES = {
    "rs_mil_por_mw": "R$ mil por MW", "rs_por_kwh": "R$ por kWh", "rs_tri": "R$ tri", "rs_bi": "R$ bi", "rs_mi": "R$ mi",
    "pct": "%", "pp": "p.p.", "twh": "TWh", "gwh": "GWh", "gw": "GW", "min": "min",
}  # fmt: skip
ACENTOS = {
    "ate": "até",
    "equilibrio": "equilíbrio",
    "hipotese": "hipótese",
    "inadimplencia": "inadimplência",
    "inicio": "início",
    "maximo": "máximo",
    "media": "média",
    "mes": "mês",
    "operacoes": "operações",
    "pais": "país",
    "participacao": "participação",
    "periodo": "período",
    "permanencia": "permanência",
    "pf": "PF",
    "pj": "PJ",
    "problematico": "problemático",
    "rs": "R$",
    "separacao": "separação",
    "so": "só",
    "uf": "UF",
    "variacao": "variação",
}
INTEIROS = {
    "linhas_com_operacoes_menos_um_pct": "linhas com operações = −1 (%)",
}


def titulo(coluna: str) -> str:
    """Só mexe em nome de coluna: um título já escrito para leitura passa direto."""
    if coluna in INTEIROS:
        return INTEIROS[coluna]
    if not re.fullmatch(r"[a-z0-9_]+", coluna):
        return coluna
    unidade = next((u for u in UNIDADES if coluna.endswith("_" + u)), None)
    nome = coluna.removesuffix("_" + unidade) if unidade else coluna
    texto = " ".join(ACENTOS.get(p, p) for p in nome.split("_"))
    return f"{texto} ({UNIDADES[unidade]})" if unidade else texto
