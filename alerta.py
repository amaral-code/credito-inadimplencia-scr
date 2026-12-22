"""Com fôlego para revisar 10% da carteira, onde olhar primeiro?

Cada grupo é produto x porte x estado. A regra ordena os grupos por um sinal conhecido
no mês e revisa os piores até somar 10% da carteira em dia. Doze meses depois, mede-se
que parte da alta da inadimplência estava nos grupos escolhidos.

Sinais comparados, todos calculados só com o passado:
- inadimplência: a taxa do grupo no mês. É o que a maioria dos painéis mostra.
- atraso curto: parcelas vencidas de 15 a 90 dias sobre a carteira, média de três meses.
- piora: quanto a inadimplência do grupo subiu em doze meses.
O teto escolhe já sabendo o que aconteceu. Ninguém consegue; serve de régua.
"""

import duckdb
import numpy as np
import pandas as pd

FATIA = 0.10  # parte da carteira em dia que dá para revisar
HORIZONTE = 12  # meses até conferir o resultado
MINIMO = 50e6  # grupo com menos de R$ 50 milhões em dia fica fora: a taxa oscila demais
SINAIS = {"inadimplencia": "inadimplência", "atraso_curto": "atraso curto", "piora": "piora em 12 meses"}


def grupos(con: duckdb.DuckDBPyConnection) -> pd.DataFrame:
    """Uma linha por grupo e mês, com os sinais e o que aconteceu doze meses depois."""
    return con.execute(f"""
        with malha as (
            select g.*, m.mes
            from (select distinct produto, porte, uf from credito) g
            cross join (select distinct mes from credito) m
        ),
        g as (
            select produto, porte, uf, mes,
                   coalesce(sum(c.carteira), 0) as carteira,
                   coalesce(sum(c.inadimplente), 0) as inadimplente,
                   coalesce(sum(c.atraso_curto), 0) as curto
            from malha left join credito c using (produto, porte, uf, mes)
            group by all
        )
        select produto, porte, uf, mes, carteira - inadimplente as em_dia, inadimplente,
               inadimplente / nullif(carteira, 0)                                       as inadimplencia,
               sum(curto) over tri / nullif(sum(carteira) over tri, 0)                  as atraso_curto,
               inadimplente / nullif(carteira, 0)
                   - lag(inadimplente / nullif(carteira, 0), 12) over serie             as piora,
               lead(inadimplente, {HORIZONTE}) over serie - inadimplente                as alta
        from g
        window serie as (partition by produto, porte, uf order by mes),
               tri as (partition by produto, porte, uf order by mes rows 2 preceding)
        order by produto, porte, uf, mes
    """).df()


def escolher(em_dia: np.ndarray, sinal: np.ndarray, fatia: float = FATIA) -> np.ndarray:
    """Marca os grupos de pior sinal até encher a fatia. O primeiro que não cabe encerra a lista."""
    ordem = np.argsort(-np.nan_to_num(sinal, nan=-np.inf), kind="stable")
    cabe = np.cumsum(em_dia[ordem]) <= fatia * em_dia.sum()
    escolhidos = np.zeros(len(em_dia), dtype=bool)
    escolhidos[ordem[cabe]] = True
    return escolhidos


def avaliar(g: pd.DataFrame) -> pd.DataFrame:
    """Parte da alta (%) capturada por sinal em cada mês com doze meses de passado e de futuro."""
    meses = np.sort(g["mes"].unique())
    linhas = []
    for mes in meses[12:-HORIZONTE]:
        d = g[(g["mes"] == mes) & (g["em_dia"] >= MINIMO)]
        em_dia, alta = d["em_dia"].to_numpy(), d["alta"].to_numpy()
        sinais = {nome: d[nome].to_numpy() for nome in SINAIS} | {"teto": alta / em_dia}
        parte = {nome: 100 * alta[escolher(em_dia, s)].sum() / alta.sum() for nome, s in sinais.items()}
        linhas.append({"mes": pd.Timestamp(mes), "alta_rs_bi": alta.sum() / 1e9, **parte})
    return pd.DataFrame(linhas)


def resumo(avaliacao: pd.DataFrame) -> pd.DataFrame:
    """Média das medições antes e depois da nova regra contábil, que vale desde janeiro de 2025."""
    a = avaliacao.assign(inicio=np.where(avaliacao["mes"] < "2025-01-01", "2024", "2025"))
    g = a.groupby("inicio")
    r = g[[*SINAIS, "teto"]].mean().round(1)
    r.insert(0, "meses", g.size())
    return r.reset_index()


def prova_final(avaliacao: pd.DataFrame) -> pd.DataFrame:
    """Escolhe o sinal com o que já se sabia em outubro de 2025 e confere em outubro de 2026.

    Em outubro de 2025 só estavam completas as medições iniciadas até outubro de 2024.
    """
    ultimo = avaliacao["mes"].max()
    conhecidas = avaliacao[avaliacao["mes"] <= ultimo - pd.DateOffset(months=HORIZONTE) + pd.offsets.MonthEnd(0)]
    passado = conhecidas[list(SINAIS)].mean()
    final = avaliacao[avaliacao["mes"] == ultimo].iloc[0]
    return pd.DataFrame(
        {
            "sinal": list(SINAIS.values()),
            "media_ate_a_escolha_pct": [round(passado[s], 1) for s in SINAIS],
            "escolhido": ["sim" if s == passado.idxmax() else "" for s in SINAIS],
            "resultado_12_meses_depois_pct": [round(final[s], 1) for s in SINAIS],
        }
    )


def onde_olhar(g: pd.DataFrame) -> pd.DataFrame:
    """A lista de hoje: grupos escolhidos pelo atraso curto no último mês, somados por produto."""
    d = g[(g["mes"] == g["mes"].max()) & (g["em_dia"] >= MINIMO)].copy()
    d["escolhido"] = escolher(d["em_dia"].to_numpy(), d["atraso_curto"].to_numpy())
    total = d.groupby("produto")["em_dia"].sum()
    e = d[d["escolhido"]].groupby("produto").agg(grupos=("uf", "size"), em_dia=("em_dia", "sum"))
    maior = d[d["escolhido"]].sort_values("em_dia", ascending=False).drop_duplicates("produto").set_index("produto")
    r = pd.DataFrame(
        {
            "grupos": e["grupos"],
            "em_dia_a_revisar_rs_bi": (e["em_dia"] / 1e9).round(1),
            "parte_do_produto_pct": (100 * e["em_dia"] / total[e.index]).round(1),
            "maior_grupo": maior["porte"] + ", " + maior["uf"],
        }
    )
    return r.sort_values(["em_dia_a_revisar_rs_bi", "grupos"], ascending=False).reset_index(names="produto")
