import numpy as np
import pandas as pd
import pytest

import alerta
import banco


def test_escolhe_os_piores_ate_encher_a_fatia():
    em_dia = np.array([50.0, 5, 5, 40])
    sinal = np.array([0.01, 0.09, 0.08, 0.02])
    assert alerta.escolher(em_dia, sinal, 0.10).tolist() == [False, True, True, False]


def test_nunca_passa_da_fatia_nem_escolhe_sem_sinal():
    sorteio = np.random.default_rng(0)
    em_dia, sinal = sorteio.exponential(1, 500), sorteio.random(500)
    sinal[:50] = np.nan
    escolhidos = alerta.escolher(em_dia, sinal)
    assert 0 < em_dia[escolhidos].sum() <= alerta.FATIA * em_dia.sum()
    assert not escolhidos[:50].any()


def test_sinais_nao_enxergam_o_futuro(amostra):
    """Apagar tudo depois de outubro de 2025 não pode mudar nenhum sinal até lá."""
    corte = "2025-10-31"
    antes = alerta.grupos(amostra)
    amostra.execute("begin")
    try:
        amostra.execute(f"delete from credito where mes > '{corte}'")
        depois = alerta.grupos(amostra)
    finally:
        amostra.execute("rollback")
    chave, sinais = ["produto", "porte", "uf", "mes"], ["em_dia", *alerta.SINAIS]
    a = antes[antes["mes"] <= corte].set_index(chave)[sinais].sort_index()
    d = depois.set_index(chave)[sinais].sort_index()
    pd.testing.assert_frame_equal(a.loc[d.index], d)
    # grupo que só aparece depois do corte tem que estar vazio até lá
    assert a.drop(d.index)["em_dia"].eq(0).all()


def test_sinal_e_alta_batem_com_pandas(amostra):
    g = alerta.grupos(amostra)
    c = amostra.execute("select mes, sum(carteira) c, sum(inadimplente) i, sum(atraso_curto) a from credito "
                        "where produto = 'PF consignado' and porte = 'Mais de 5 a 10 salários mínimos' group by 1 order by 1").df()  # fmt: skip
    r = g[(g["produto"] == "PF consignado") & (g["porte"] == "Mais de 5 a 10 salários mínimos")].reset_index(drop=True)
    assert len(r) == len(c) == 46
    assert r["atraso_curto"][2:].tolist() == pytest.approx((c["a"].rolling(3).sum() / c["c"].rolling(3).sum())[2:].tolist())
    assert r["alta"][:-12].tolist() == pytest.approx((c["i"].shift(-12) - c["i"])[:-12].tolist())
    assert r["piora"][12:].tolist() == pytest.approx((c["i"] / c["c"]).diff(12)[12:].tolist())


def test_teto_ganha_de_todos_os_sinais(completa):
    a = alerta.avaliar(alerta.grupos(completa))
    assert (a["teto"] >= a[list(alerta.SINAIS)].max(axis=1)).all()


def test_prova_final_so_usa_medicao_ja_conhecida():
    meses = pd.date_range("2024-01-31", "2025-10-31", freq="ME")
    a = pd.DataFrame({"mes": meses, "inadimplencia": 20.0, "atraso_curto": 10.0, "piora": 5.0, "teto": 50.0})
    # depois de outubro de 2024 o atraso curto dispara, mas em outubro de 2025 ninguém sabia
    a.loc[a["mes"] > "2024-10-31", "atraso_curto"] = 90.0
    r = alerta.prova_final(a).set_index("sinal")
    assert r["escolhido"].to_dict() == {"inadimplência": "sim", "atraso curto": "", "piora em 12 meses": ""}
    assert r.loc["atraso curto", "media_ate_a_escolha_pct"] == 10.0


def test_valor_conferido_a_mao():
    """R$ 7 tri em dia e alta de R$ 70 bi: 1% da carteira. Uma lista que acha 20% dela acha 0,2%."""
    a = pd.DataFrame({"mes": pd.to_datetime(["2024-12-31", "2025-01-31"]), "em_dia_rs_bi": 7000.0, "alta_rs_bi": [999.0, 70.0],
                      "inadimplencia": 15.0, "atraso_curto": 20.0, "piora": 10.0})  # fmt: skip
    r = alerta.valor(a).set_index("lista")
    # R$ 200 mi na lista; 40% de perda = 80; 20% evitados = 16; 80 sobre R$ 10 bi revisados = 0,8%
    assert r.loc["atraso curto"].tolist() == [200, 80, 16, 0.8]
    assert r.loc["ao acaso", "alta_na_lista_rs_mi"] == r.loc["piora em 12 meses", "alta_na_lista_rs_mi"] == 100


def test_revisar_mais_carteira_acha_mais(completa):
    r = alerta.por_fatia(alerta.grupos(completa))
    assert (r[list(alerta.SINAIS)].diff().iloc[1:] > 0).all().all()


def test_calote_novo_domina_o_segundo_ano_em_qualquer_janela(completa):
    r = completa.execute((banco.RAIZ / "consultas" / "11_janela_da_entrada.sql").read_text(encoding="utf-8")).df()
    assert (r["novo_ate_out_2026"] > r["permanencia_ate_out_2026"]).all()
    assert (r["novo_ate_out_2025"] < r["permanencia_ate_out_2025"]).all()


def test_incerteza_parte_da_mesma_conta_do_resumo(completa):
    g = alerta.grupos(completa)
    r = alerta.resumo(alerta.avaliar(g)).set_index("inicio").loc["2025"]
    i = alerta.incerteza(g, 200).set_index("sinal")
    curto = i.loc["atraso curto"]
    assert curto["a_mais_que_a_inadimplencia_pp"] == pytest.approx(r["atraso_curto"] - r["inadimplencia"], abs=0.11)
    assert 0 < curto["intervalo_de_pp"] < curto["a_mais_que_a_inadimplencia_pp"] < curto["intervalo_ate_pp"]


def test_um_estado_so_nao_tem_o_que_sortear(amostra):
    i = alerta.incerteza(alerta.grupos(amostra), 20)
    assert (i["intervalo_de_pp"] == i["intervalo_ate_pp"]).all()
