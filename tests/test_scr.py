import csv
import zipfile
from datetime import date

import duckdb
import pytest
import requests

import scr


class Resposta:
    def __init__(self, status, etag='"abc"'):
        self.status_code, self.headers = status, {"ETag": etag}

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(self.status_code)


def test_ano_corrente_ainda_nao_publicado_nao_derruba(monkeypatch):
    monkeypatch.setattr(scr.requests, "head", lambda *a, **k: Resposta(404))
    assert scr.baixar(2027, None, date(2027, 1, 5)) is None


def test_ano_antigo_que_sumiu_derruba(monkeypatch):
    monkeypatch.setattr(scr.requests, "head", lambda *a, **k: Resposta(404))
    with pytest.raises(requests.HTTPError):
        scr.baixar(2025, None, date(2027, 1, 5))


def test_mesmo_etag_nao_baixa_de_novo(monkeypatch, tmp_path):
    (tmp_path / "scr_2025_01.parquet").touch()
    monkeypatch.setattr(scr, "BRUTO", tmp_path)
    monkeypatch.setattr(scr.requests, "head", lambda *a, **k: Resposta(200))
    monkeypatch.setattr(scr.requests, "get", lambda *a, **k: pytest.fail("baixou sem precisar"))
    conhecida = {"etag": "abc"}
    assert scr.baixar(2025, conhecida, date(2026, 1, 5)) is conhecida


def test_csv_vira_parquet_sem_mudar_o_texto(monkeypatch, tmp_path):
    monkeypatch.setattr(scr, "BRUTO", tmp_path)
    pacote = tmp_path / "scrdata_2025.zip"
    with zipfile.ZipFile(pacote, "w") as z:
        z.writestr("scrdata_202501.csv", '\ufeffdata_base;setor;valor\n"2025-01-31";"Comércio; reparação";"1234,50"\n')
    assert scr.extrair_mes(pacote, "scrdata_202501.csv") == "2025-01"
    r = duckdb.read_parquet(str(tmp_path / "scr_2025_01.parquet"))
    assert r.columns == ["data_base", "setor", "valor"]
    # o ponto e vírgula dentro das aspas e a vírgula decimal chegam intactos
    assert r.fetchall() == [("2025-01-31", "Comércio; reparação", "1234,50")]
    assert not (tmp_path / "scrdata_202501.csv").exists()


def test_versoes_cobrem_a_serie_sem_buraco():
    with scr.VERSOES.open(encoding="utf-8") as f:
        meses = {linha["arquivo"][8:12]: int(linha["meses"]) for linha in csv.DictReader(f)}
    anos = sorted(meses)
    assert anos == [str(a) for a in range(scr.INICIO, int(anos[-1]) + 1)]
    assert all(meses[a] == 12 for a in anos[:-1])
