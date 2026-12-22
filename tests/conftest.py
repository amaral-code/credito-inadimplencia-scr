"""Meses do SCR.data escritos à mão: poucos números, conferíveis de cabeça."""

import duckdb
import pandas as pd
import pytest

import banco

# uma linha de cada produto: (cliente, modalidade, submodalidade)
PRODUTOS = {
    "PF cartão": ("PF", "Empréstimos", "Crédito rotativo vinculado a cartão de crédito"),
    "PF pessoal": ("PF", "Empréstimos", "Crédito pessoal - sem consignação em folha de pagam."),
    "PF habitacional": ("PF", "Financiamentos imobiliários", "Financiamento habitacional - SFH"),
    "PJ capital de giro": ("PJ", "Empréstimos", "Capital de giro com teto rotativo"),
}


def brl(valor) -> str:
    return f"{valor:.2f}".replace(".", ",")


def linha(mes, produto, carteira, inadimplente=0, curto=0, vencido_90=0, **outros):
    cliente, modalidade, submodalidade = PRODUTOS[produto]
    return {
        "data_base": str(mes)[:10], "uf": "SP", "segmento": "Banco", "cliente": cliente,
        "cnae_ocupacao": "Outros", "porte": "Médio", "modalidade": modalidade, "submodalidade": submodalidade,
        "origem": "Sem destinação específica", "indexador": "Prefixado", "numero_de_operacoes": "10",
        "carteira_a_vencer": brl(carteira - curto - vencido_90), "vencido_de_15_ate_90_dias": brl(curto),
        "vencido_acima_de_90_dias": brl(vencido_90), "carteira_ativa": brl(carteira),
        "carteira_inadimplencia": brl(inadimplente), "ativo_problematico": brl(inadimplente), **outros,
    }  # fmt: skip


@pytest.fixture
def montar(tmp_path):
    def _montar(linhas):
        con = duckdb.connect()
        con.register("quadro", pd.DataFrame(linhas).astype("string"))
        con.execute(f"copy quadro to '{(tmp_path / 'scr_teste').as_posix()}.parquet' (format parquet)")
        banco.montar(con, tmp_path)
        return con

    return _montar


@pytest.fixture
def serie():
    """Dois produtos em três meses seguidos, sem defeito."""
    meses = pd.date_range("2025-01-31", periods=3, freq="ME")
    return [linha(m, p, 1000, 50, 20, 30) for m in meses for p in ("PF cartão", "PJ capital de giro")]


@pytest.fixture(scope="session")
def amostra():
    return banco.abrir(amostra=True)[0]


@pytest.fixture(scope="session")
def completa():
    if not (banco.RAIZ / "dados/bruto/scr_2026_10.parquet").exists():
        pytest.skip("sem os dados completos")
    return banco.abrir()[0]
