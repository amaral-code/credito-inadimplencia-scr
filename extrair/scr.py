"""Baixa do Banco Central o SCR.data e guarda cada mês em parquet.

Uso: python extrair/scr.py             (de 2023 até o ano atual)
     python extrair/scr.py 2026        (só a partir de um ano)

O BC regrava meses antigos: o arquivo de um ano só é baixado de novo quando o ETag
do servidor muda, e dados/versoes.csv registra a versão usada na análise.

O parquet guarda tudo como texto, igual ao CSV. A conversão para número fica na
camada de pouso, onde um valor inválido para a carga.
"""

import csv
import re
import shutil
import sys
import zipfile
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

import duckdb
import requests

RAIZ = Path(__file__).resolve().parents[1]
BRUTO = RAIZ / "dados" / "bruto"
VERSOES = RAIZ / "dados" / "versoes.csv"
SERVIDOR = "https://www.bcb.gov.br/pda/desig"
INICIO = 2023
MES = re.compile(r"scrdata_(\d{4})(\d{2})\.csv")


def ler_versoes() -> dict[str, dict]:
    if not VERSOES.exists():
        return {}
    with VERSOES.open(encoding="utf-8", newline="") as f:
        return {linha["arquivo"]: linha for linha in csv.DictReader(f)}


def converter(origem: Path, destino: Path) -> None:
    """CSV do BC (UTF-8 com BOM, `;`) para parquet, coluna por coluna como texto."""
    parcial = destino.with_suffix(".parcial")
    with duckdb.connect(config={"threads": 2}) as con:
        con.execute(f"""
            copy (from read_csv('{origem.as_posix()}', delim = ';', quote = '"', header = true, all_varchar = true))
            to '{parcial.as_posix()}' (format parquet, compression zstd)
        """)
    parcial.replace(destino)


def extrair_mes(pacote: Path, membro: str) -> str:
    ano, mes = MES.fullmatch(membro).groups()
    texto = BRUTO / membro
    try:
        with zipfile.ZipFile(pacote) as z, z.open(membro) as entrada, texto.open("wb") as saida:
            shutil.copyfileobj(entrada, saida, 1 << 20)
        converter(texto, BRUTO / f"scr_{ano}_{mes}.parquet")
    finally:
        texto.unlink(missing_ok=True)
    return f"{ano}-{mes}"


def baixar(ano: int, conhecida: dict | None, hoje: date) -> dict | None:
    nome = f"scrdata_{ano}.zip"
    url = f"{SERVIDOR}/{nome}"
    cabeca = requests.head(url, timeout=60)
    # o BC publica com dois meses de atraso: no começo do ano o arquivo novo ainda não existe
    if cabeca.status_code == 404 and ano == hoje.year:
        print(f"ainda não publicado: {nome}")
        return None
    cabeca.raise_for_status()
    etag = cabeca.headers["ETag"].strip('"')
    if conhecida and conhecida["etag"] == etag and any(BRUTO.glob(f"scr_{ano}_*.parquet")):
        return conhecida

    pacote = BRUTO / nome
    with requests.get(url, timeout=600, stream=True) as resposta:
        resposta.raise_for_status()
        # o arquivo pode ser trocado entre o HEAD e o GET: vale a versão que foi baixada
        etag = resposta.headers["ETag"].strip('"')
        publicado = resposta.headers["Last-Modified"]
        with pacote.open("wb") as f:
            shutil.copyfileobj(resposta.raw, f, 1 << 20)
    tamanho = pacote.stat().st_size
    with zipfile.ZipFile(pacote) as z:
        membros = sorted(m for m in z.namelist() if MES.fullmatch(m))
    with ThreadPoolExecutor(4) as fila:
        meses = list(fila.map(lambda m: extrair_mes(pacote, m), membros))
    pacote.unlink()
    print(f"{nome}: {len(meses)} meses, de {meses[0]} a {meses[-1]}")
    return {"arquivo": nome, "publicado_em": publicado, "bytes": tamanho, "etag": etag, "meses": len(meses)}


def main() -> None:
    inicio = int(sys.argv[1]) if len(sys.argv) > 1 else INICIO
    BRUTO.mkdir(parents=True, exist_ok=True)
    versoes, hoje = ler_versoes(), date.today()
    for ano in range(inicio, hoje.year + 1):
        nova = baixar(ano, versoes.get(f"scrdata_{ano}.zip"), hoje)
        if nova:
            versoes[nova["arquivo"]] = nova
    with VERSOES.open("w", encoding="utf-8", newline="") as f:
        saida = csv.DictWriter(f, ["arquivo", "publicado_em", "bytes", "etag", "meses"], lineterminator="\n")
        saida.writeheader()
        saida.writerows(versoes[nome] for nome in sorted(versoes))


if __name__ == "__main__":
    main()
