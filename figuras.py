"""Gráficos do README. Uso: python figuras.py (precisa dos dados completos)."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

import alerta
import banco

AZUL, LARANJA, CINZA_MEDIO = "#257de0", "#f47230", "#a3a3a3"
CINZA, TEXTO, TEXTO_2 = "#d4d4d4", "#191919", "#666666"
PASTA = banco.RAIZ / "figuras"

plt.rcParams.update({
    "savefig.dpi": 200, "font.size": 10, "text.color": TEXTO,
    "axes.edgecolor": CINZA, "axes.labelcolor": TEXTO_2, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "axes.grid.axis": "y", "axes.axisbelow": True,
    "grid.color": "#ececec", "xtick.color": TEXTO_2, "ytick.color": TEXTO_2, "legend.frameon": False,
})  # fmt: skip


def virgula(valor: float) -> str:
    return f"{valor:.1f}".replace(".", ",")


def titulo(ax, principal, detalhe, x=0.0):
    ax.set_title(principal, loc="left", fontsize=12, fontweight="bold", pad=26, x=x)
    ax.text(x, 1.04, detalhe, transform=ax.transAxes, fontsize=9, color=TEXTO_2)


def salvar(fig, nome):
    fig.savefig(PASTA / nome, bbox_inches="tight")
    plt.close(fig)


def consulta(con, nome):
    return con.execute((banco.RAIZ / "consultas" / nome).read_text(encoding="utf-8")).df()


def novo_ou_velho(con):
    d = consulta(con, "03_calote_novo_ou_velho.sql").set_index("periodo").loc[["10/2024 a 10/2025", "10/2025 a 10/2026"]]
    fig, ax = plt.subplots(figsize=(7.5, 4))
    series = [("permanencia", "Calote antigo que ficou na carteira", AZUL, -0.17), ("calote_novo", "Calote novo", LARANJA, 0.17)]
    for coluna, nome, cor, desvio in series:
        x = [i + desvio for i in range(2)]
        ax.bar(x, d[coluna], width=0.32, color=cor, label=nome)
        for xi, valor in zip(x, d[coluna]):
            ax.text(xi, valor + 0.8, f"R$ {valor:.0f} bi", ha="center", fontweight="bold")
    ax.set_xticks(range(2), ["Outubro de 2024 a outubro de 2025", "Outubro de 2025 a outubro de 2026"])
    ax.tick_params(axis="x", length=0)
    ax.set_ylabel("Efeito na inadimplência, R$ bilhões")
    ax.set_ylim(0, 56)
    fig.legend(loc="lower center", ncols=2, bbox_to_anchor=(0.5, -0.07))
    titulo(ax, "A alta começou com calote antigo e virou calote novo", "Quanto cada efeito somou ao saldo inadimplente do país")
    salvar(fig, "1-novo-ou-velho.png")


def produtos(con):
    d = consulta(con, "02_por_produto.sql").sort_values("out_2026_pct").reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hlines(d.index, d["out_2024_pct"], d["out_2026_pct"], color=CINZA, linewidth=2, zorder=1)
    ax.scatter(d["out_2024_pct"], d.index, color=CINZA_MEDIO, s=55, zorder=2, label="Outubro de 2024", edgecolor="white")
    ax.scatter(d["out_2026_pct"], d.index, color=LARANJA, s=55, zorder=3, label="Outubro de 2026", edgecolor="white")
    for i, linha in d.iterrows():
        ax.text(max(linha["out_2026_pct"], linha["out_2024_pct"]) + 0.3, i, f"{virgula(linha['out_2026_pct'])}%", va="center")
    ax.set_yticks(d.index, d["produto"])
    ax.tick_params(axis="y", length=0, labelcolor=TEXTO)
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", visible=True)
    ax.set_xlim(-0.3, 14)
    ax.set_xlabel("Carteira inadimplente, %")
    ax.legend(loc="lower right")
    titulo(ax, "O crédito rural da pessoa física foi de 2% para 9%", "Inadimplência acima de 90 dias por produto", x=-0.3)
    salvar(fig, "2-produtos.png")


def sinais(con):
    a = alerta.avaliar(alerta.grupos(con))
    fig, ax = plt.subplots(figsize=(8, 4.2))
    for coluna, nome, cor in (("atraso_curto", "Atraso curto", AZUL), ("inadimplencia", "Inadimplência", LARANJA)):
        ax.plot(a["mes"], a[coluna], color=cor, linewidth=2)
        ax.text(a["mes"].iloc[-1] + pd.Timedelta(days=12), a[coluna].iloc[-1], nome, va="center")
    ax.axhline(10, color=CINZA_MEDIO, linewidth=1.2, linestyle="--")
    ax.text(a["mes"].iloc[-1] + pd.Timedelta(days=12), 11.2, "Ao acaso", va="center", color=TEXTO_2)
    regra = pd.Timestamp("2025-01-01")
    ax.axvline(regra, color=CINZA_MEDIO, linewidth=1)
    ax.text(regra + pd.Timedelta(days=6), 33.5, "Nova regra contábil", color=TEXTO_2, fontsize=9)
    ax.set_ylim(0, 36)
    ax.set_xlim(a["mes"].iloc[0] - pd.Timedelta(days=15), a["mes"].iloc[-1] + pd.Timedelta(days=125))
    marcas = pd.to_datetime(["2024-01-31", "2024-07-31", "2025-01-31", "2025-07-31", "2025-10-31"])
    ax.set_xticks(marcas, ["jan/24", "jul/24", "jan/25", "jul/25", "out/25"])
    ax.set_ylabel("Alta dos 12 meses seguintes\nencontrada, %")
    ax.set_xlabel("Mês em que a lista foi montada")
    titulo(ax, "Depois da regra nova, a inadimplência passou a avisar menos", "Parte da alta achada revisando 10% da carteira em dia, por sinal usado")
    salvar(fig, "3-sinais.png")


if __name__ == "__main__":
    PASTA.mkdir(exist_ok=True)
    con, _ = banco.abrir()
    novo_ou_velho(con)
    produtos(con)
    sinais(con)
