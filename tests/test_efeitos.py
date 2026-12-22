"""A decomposição conferida em casos em que a resposta é conhecida antes da conta."""

import math

import pandas as pd
import pytest
from conftest import linha

MESES = pd.date_range("2024-07-31", periods=16, freq="ME")
DE, ATE = "2024-10-31", "2025-10-31"


def efeitos(con):
    return con.execute(f"select * from efeitos('{DE}'::date, '{ATE}'::date)").df().set_index("produto")


def cenario(montar, carteira=(1000, 1000), inad=(50, 50), curto=(20, 20), produto="PF pessoal"):
    """Valores constantes no primeiro período e outros, também constantes, a partir de janeiro de 2025."""
    return efeitos(montar([
        linha(m, produto, *(v[int(m.year == 2025)] for v in (carteira, inad, curto))) for m in MESES
    ])).loc[produto]  # fmt: skip


def test_mais_atraso_e_a_mesma_permanencia_e_calote_novo(montar):
    e = cenario(montar, inad=(50, 100), curto=(20, 40))
    assert (e["calote_novo"], e["permanencia"], e["volume"]) == pytest.approx((50, 0, 0), abs=1e-9)


def test_mesmo_atraso_e_mais_inadimplencia_e_permanencia(montar):
    e = cenario(montar, inad=(50, 100))
    assert (e["calote_novo"], e["permanencia"], e["volume"]) == pytest.approx((0, 50, 0), abs=1e-9)


def test_carteira_maior_com_a_mesma_taxa_e_volume(montar):
    e = cenario(montar, carteira=(1000, 2000), inad=(50, 100), curto=(20, 40))
    assert (e["volume"], e["calote_novo"], e["permanencia"]) == pytest.approx((50, 0, 0), abs=1e-9)


def test_habitacional_nao_separa_novo_de_velho(montar):
    e = cenario(montar, inad=(50, 100), curto=(20, 80), produto="PF habitacional")
    assert (e["sem_separacao"], e["calote_novo"], e["permanencia"]) == pytest.approx((50, 0, 0), abs=1e-9)


def test_nada_mudou_nao_divide_por_zero(montar):
    e = cenario(montar)
    assert e[["variacao", "volume", "mistura", "calote_novo", "permanencia"]].tolist() == pytest.approx([0] * 5, abs=1e-9)


def test_efeitos_somam_a_variacao_na_amostra(amostra):
    e = efeitos(amostra)
    partes = e[["volume", "mistura", "calote_novo", "permanencia", "sem_separacao"]].sum(axis=1)
    assert partes.tolist() == pytest.approx(e["variacao"].tolist(), abs=0.01)


def test_janela_muda_a_entrada_e_nao_a_soma(montar):
    """O atraso dobra só no último mês antes do fim: a janela de um mês vê tudo, a de três vê parte."""
    linhas = [linha(m, "PF pessoal", 1000, 50 if m < pd.Timestamp(ATE) else 100,
                    40 if m == pd.Timestamp("2025-09-30") else 20) for m in MESES]  # fmt: skip
    con = montar(linhas)
    sql = "select calote_novo, permanencia from efeitos(date '2024-10-31', date '2025-10-31', inicio := ?)"
    um, tres = (con.execute(sql.replace("?", dias)).fetchone() for dias in ("40", "100"))
    assert um == pytest.approx((50, 0), abs=1e-9)
    # média de (20, 20, 40) é 4/3 da anterior, e o efeito do ano inteiro continua 50
    assert tres[0] == pytest.approx(50 * math.log(4 / 3) / math.log(2))
    assert sum(tres) == pytest.approx(50)
