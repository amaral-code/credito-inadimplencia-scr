"""Gera dados/amostra: o Amapá inteiro, em todos os meses. É o que o CI carrega.

O estado com menos linhas cabe no repositório sem cortar nada do que as contas usam:
comparação com o ano anterior, média de três meses e todos os produtos. Uma amostra
de linhas soltas quebraria as três.
"""

from pathlib import Path

import duckdb

RAIZ = Path(__file__).resolve().parents[1]
CHAVE = "segmento, cliente, cnae_ocupacao, porte, modalidade, submodalidade, origem, indexador, data_base"


def main() -> None:
    # ordenar pela chave deixa linhas parecidas juntas, e o arquivo comprime melhor
    duckdb.connect().execute(f"""
        copy (
            select * from read_parquet('{(RAIZ / "dados" / "bruto").as_posix()}/scr_*.parquet')
            where uf = 'AP' order by {CHAVE}
        ) to '{(RAIZ / "dados" / "amostra").as_posix()}/scr_amostra.parquet'
        (format parquet, compression zstd, compression_level 19, row_group_size 1000000)
    """)


if __name__ == "__main__":
    main()
