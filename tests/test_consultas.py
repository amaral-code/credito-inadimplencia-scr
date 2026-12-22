"""As consultas recalculadas em pandas, direto do parquet da amostra, sem passar pelas camadas."""

import duckdb
import pandas as pd
import pytest

import banco


@pytest.fixture(scope="module")
def bruto():
    df = duckdb.read_parquet(str(banco.RAIZ / "dados/amostra/scr_amostra.parquet")).df()
    for coluna in ("carteira_ativa", "carteira_inadimplencia", "vencido_acima_de_90_dias"):
        df[coluna] = pd.to_numeric(df[coluna].str.replace(",", "."))
    df["mes"] = df["data_base"].str[:7]
    return df


def rodar(con, nome):
    return con.execute((banco.RAIZ / "consultas" / nome).read_text(encoding="utf-8")).df()


def taxa(df, chave, coluna="carteira_inadimplencia"):
    g = df.groupby(chave)[[coluna, "carteira_ativa"]].sum()
    return 100 * g[coluna] / g["carteira_ativa"]


def test_mensal(amostra, bruto):
    r = rodar(amostra, "01_inadimplencia_mensal.sql").set_index("mes")
    assert r["inadimplencia_pct"].to_dict() == pytest.approx(taxa(bruto, "mes").to_dict(), abs=0.0051)
    assert r["pf_pct"].to_dict() == pytest.approx(taxa(bruto[bruto["cliente"] == "PF"], "mes").to_dict(), abs=0.0051)


def test_renda_sem_rural(amostra, bruto):
    b = bruto[(bruto["cliente"] == "PF") & (bruto["mes"] == "2026-10") & ~bruto["modalidade"].str.contains("rurais")]
    r = rodar(amostra, "06_renda_e_rural.sql").set_index("renda")["sem_rural_2026_pct"]
    assert r.to_dict() == pytest.approx(taxa(b, "porte").to_dict(), abs=0.051)


def test_participacao_na_alta_soma_cem(amostra):
    assert rodar(amostra, "02_por_produto.sql")["participacao_na_alta_pct"].sum() == pytest.approx(100, abs=0.7)


def test_excesso_das_instituicoes_se_anula(amostra):
    """O esperado redistribui a inadimplência entre vizinhos; no total não pode sobrar nem faltar."""
    sobra = amostra.execute("""
        with b as (select carteira, inadimplente,
                          sum(inadimplente) over w / nullif(sum(carteira) over w, 0) as t
                   from credito where mes = '2026-10-31'
                   window w as (partition by produto, porte, uf))
        select (sum(inadimplente) - sum(carteira * t)) / sum(carteira) from b where t is not null""").fetchone()[0]
    assert sobra == pytest.approx(0, abs=1e-12)


def test_parcela_vencida_nao_e_inadimplencia(amostra, bruto):
    r = rodar(amostra, "10_armadilhas.sql").set_index("mes")
    esperado = taxa(bruto, "mes", "vencido_acima_de_90_dias")
    assert r["so_parcela_vencida_pct"].to_dict() == pytest.approx(esperado[r.index].to_dict(), abs=0.0051)
    assert (r["so_parcela_vencida_pct"] < r["inadimplencia_pct"]).all()


@pytest.mark.parametrize("arquivo", sorted(p.name for p in (banco.RAIZ / "consultas").glob("*.sql")))
def test_toda_consulta_responde(amostra, arquivo):
    assert len(rodar(amostra, arquivo)) > 0


def test_total_bate_com_a_serie_oficial(completa):
    """SGS 21082, outra coleta do BC. Desde 2025 a distância não passa de 0,12 ponto; antes, de 0,3."""
    r = rodar(completa, "01_inadimplencia_mensal.sql").set_index("mes")
    distancia = (r["inadimplencia_pct"] - r["oficial_pct"]).abs()
    assert distancia["2025-01":].max() <= 0.12
    assert distancia.max() <= 0.30


def test_alta_de_2025_bate_com_o_estudo_do_bc(completa):
    """O Relatório de Política Monetária de setembro de 2025 mediu alta de 0,78 ponto de dezembro a junho."""
    r = rodar(completa, "01_inadimplencia_mensal.sql").set_index("mes")["inadimplencia_pct"]
    assert r["2025-06"] - r["2024-12"] == pytest.approx(0.78, abs=0.05)
