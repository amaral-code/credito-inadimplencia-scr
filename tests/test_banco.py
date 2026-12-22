import duckdb
import pytest
from conftest import linha

import banco


def test_virgula_decimal_vira_numero_exato(montar):
    con = montar([linha("2025-01-31", "PF cartão", 1234.56, 0.07)])
    assert con.execute("select carteira::varchar, inadimplente::varchar from pouso").fetchone() == ("1234.56", "0.07")


@pytest.mark.parametrize("ruim", ["n/d", "1.234,56", ""])
def test_valor_que_nao_e_numero_para_a_carga(montar, serie, ruim):
    serie[0]["carteira_ativa"] = ruim
    with pytest.raises(duckdb.ConversionException):
        montar(serie)


def test_dado_limpo_passa(montar, serie):
    assert not any(banco.checar(montar(serie)).values())


@pytest.mark.parametrize(
    ("estragar", "checagem"),
    [
        (lambda s: s + [s[0]], "q01_duplicada"),
        (lambda s: [{**s[0], "carteira_a_vencer": "1,00"}, *s[1:]], "q02_mes_nao_fecha"),
        (lambda s: s[:2] + s[4:], "q03_mes_faltando"),
        (lambda s: [{**s[0], "carteira_inadimplencia": None}, *s[1:]], "q04_valor_ausente"),
        (lambda s: [{**s[0], "carteira_inadimplencia": "1000,01"}, *s[1:]], "q05_valor_impossivel"),
        # o BC muda o nome da submodalidade no último mês: o cartão cairia em "PF outros"
        (lambda s: [*s[:4], {**s[4], "submodalidade": "Cartao rotativo"}, s[5]], "q06_produto_sumiu"),
    ],
)
def test_erro_plantado_para_a_carga(montar, serie, estragar, checagem):
    with pytest.raises(banco.DadoInvalido, match=checagem):
        banco.checar(montar(estragar(serie)))


def test_operacoes_menos_um_avisa_mas_nao_para(montar, serie):
    serie[0]["numero_de_operacoes"] = "-1"
    assert banco.checar(montar(serie))["q08_operacoes_menos_um"] == 1


def test_fatura_parada_entra_no_cartao(montar):
    con = montar([linha("2025-01-31", "PF cartão", 100, submodalidade="Cartão de crédito - não migrado")])
    assert con.execute("select produto, nao_migrado from credito").fetchall() == [("PF cartão", True)]
