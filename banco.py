"""Monta o DuckDB a partir dos meses do SCR.data e roda as checagens.

Uso: python banco.py              (dados/bruto, série completa)
     python banco.py --amostra    (dados/amostra, a que está no repositório)
"""

import sys
from pathlib import Path

import duckdb

RAIZ = Path(__file__).resolve().parent
DEVEM_SER_ZERO = (
    "q01_duplicada", "q02_mes_nao_fecha", "q03_mes_faltando", "q04_valor_ausente",
    "q05_valor_impossivel", "q06_produto_sumiu",
)  # fmt: skip


class DadoInvalido(Exception):
    """Uma checagem que deve ser zero achou linhas."""


def montar(con: duckdb.DuckDBPyConnection, pasta: Path) -> None:
    for arquivo in sorted((RAIZ / "camadas").glob("*.sql")) + sorted((RAIZ / "qualidade").glob("*.sql")):
        sql = arquivo.read_text(encoding="utf-8")
        con.execute(sql.replace("{pasta}", pasta.as_posix()).replace("{raiz}", RAIZ.as_posix()))


def checar(con: duckdb.DuckDBPyConnection) -> dict[str, int]:
    nomes = [n for (n,) in con.execute(
        "select view_name from duckdb_views() where view_name like 'q0%' order by 1").fetchall()]  # fmt: skip
    contagem = {n: con.execute(f"select count(*) from {n}").fetchone()[0] for n in nomes}
    erros = {n: q for n, q in contagem.items() if n in DEVEM_SER_ZERO and q}
    if erros:
        raise DadoInvalido(f"Checagens que deviam ser zero: {erros}")
    return contagem


def abrir(amostra: bool = False) -> tuple[duckdb.DuckDBPyConnection, dict[str, int]]:
    """Banco montado e quantas linhas cada checagem achou. Para com erro se uma obrigatória falhar."""
    con = duckdb.connect()
    con.execute("set enable_progress_bar = false")
    montar(con, RAIZ / "dados" / ("amostra" if amostra else "bruto"))
    return con, checar(con)


if __name__ == "__main__":
    con, contagem = abrir(amostra="--amostra" in sys.argv)
    linhas, meses, inicio, fim, bi = con.execute(
        "select count(*), count(distinct mes), min(mes), max(mes), sum(carteira) filter (mes = (select max(mes) from pouso)) / 1e9 from pouso").fetchone()  # fmt: skip
    print(f"{linhas:,} linhas, {meses} meses, de {inicio} a {fim}; carteira final de R$ {bi:,.0f} bilhões")
    for nome, quantas in contagem.items():
        print(f"{nome:32} {quantas:>10,}")
