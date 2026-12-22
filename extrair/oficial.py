"""Baixa a inadimplência oficial (SGS do Banco Central) para conferir a deste projeto.

Uso: python extrair/oficial.py

São as séries da nota de crédito mensal: outra coleta (documento 3050), feita pelos
bancos com valores já somados. Se o SCR.data chega perto dela, a leitura está certa.
"""

import csv
from pathlib import Path

import requests

DESTINO = Path(__file__).resolve().parents[1] / "dados" / "oficial" / "inadimplencia_sgs.csv"
SERIES = {"total": 21082, "PJ": 21083, "PF": 21084}


def main() -> None:
    linhas = []
    for recorte, serie in SERIES.items():
        r = requests.get(
            f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{serie}/dados",
            params={"formato": "json", "dataInicial": "01/01/2023"},
            timeout=60,
        )
        r.raise_for_status()
        for p in r.json():
            _, mes, ano = p["data"].split("/")
            linhas.append((f"{ano}-{mes}", recorte, serie, p["valor"]))
    with DESTINO.open("w", encoding="utf-8", newline="") as f:
        saida = csv.writer(f, lineterminator="\n")
        saida.writerow(["mes", "recorte", "serie_sgs", "inadimplencia_pct"])
        saida.writerows(sorted(linhas))


if __name__ == "__main__":
    main()
