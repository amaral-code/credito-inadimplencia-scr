"""Roda as checagens, as consultas e a regra de alerta, e escreve as respostas em markdown.

Uso: python responder.py               (dados completos -> RESPOSTAS.md)
     python responder.py --amostra     (amostra -> RESPOSTAS_AMOSTRA.md)

O CI regera o arquivo da amostra e falha se ele mudar: é a prova de que o código
publicado é o que produz os números.
"""

import sys
from decimal import Decimal

import alerta
import banco
from titulos import titulo


def cabecalho(sql: str) -> str:
    linhas = [linha[2:].strip() for linha in sql.splitlines() if linha.startswith("--")]
    return " ".join(linhas)


def formatar(valor) -> str:
    """Número no jeito brasileiro. Milhar só a partir de 10 mil, para o ano 2026 não virar 2.026."""
    if valor is None or valor != valor:
        return ""
    if isinstance(valor, float | Decimal):
        inteiro, _, decimal = str(valor).partition(".")
        if float(valor) == 0:
            inteiro = "0"
        return f"{inteiro},{decimal or '0'}"
    if isinstance(valor, int) and abs(valor) >= 10000:
        return f"{valor:,}".replace(",", ".")
    return str(valor).replace("|", "/").strip()


def tabela(colunas: list[str], linhas: list[tuple]) -> str:
    saida = ["| " + " | ".join(titulo(c) for c in colunas) + " |", "|" + "---|" * len(colunas)]
    saida += ["| " + " | ".join(formatar(v) for v in linha) + " |" for linha in linhas]
    return "\n".join(saida)


def de_pandas(df) -> str:
    return tabela(list(df.columns), [tuple(linha) for linha in df.astype(object).itertuples(index=False)])


def gerar(amostra: bool) -> str:
    con, contagem = banco.abrir(amostra)
    origem = (
        "Amostra: só o Amapá, em todos os meses. **Não cite estes números**: servem ao CI."
        if amostra
        else "Série completa do SCR.data, na versão listada em [dados/versoes.csv](dados/versoes.csv)."
    )
    opcao = " --amostra" if amostra else ""
    partes = [f"# Respostas\n\n{origem} Não edite à mão: regere com `python responder.py{opcao}`."]
    partes.append(
        "## Qualidade dos dados\n\nLinhas que cada checagem encontrou. De q01 a q06, qualquer valor acima de zero para a carga.\n\n"
        + tabela(["checagem", "linhas"], [(f"`{n}`", q) for n, q in contagem.items()])
    )
    for arquivo in sorted((banco.RAIZ / "consultas").glob("*.sql")):
        sql = arquivo.read_text(encoding="utf-8")
        r = con.execute(sql)
        colunas = [c[0] for c in r.description]
        partes.append(
            f"## {arquivo.stem.replace('_', ' ')}\n\n{cabecalho(sql)}\n\n"
            f"[SQL](consultas/{arquivo.name})\n\n{tabela(colunas, r.fetchall())}"
        )
    grupos = alerta.grupos(con)
    avaliacao = alerta.avaliar(grupos)
    partes.append(
        "## 12 regra de alerta\n\nPergunta: revisando 10% da carteira em dia, que sinal acha a maior parte da alta "
        "dos doze meses seguintes? Valores em % da alta capturada, média dos meses de início em cada ano. Escolher "
        "ao acaso acharia cerca de 10%. O teto conhece o futuro.\n\n[Código](alerta.py)\n\n"
        + de_pandas(alerta.resumo(avaliacao))
        + "\n\nProva final: o sinal é escolhido com o que já se sabia em outubro de 2025 e conferido em outubro de 2026.\n\n"
        + de_pandas(alerta.prova_final(avaliacao))
        + "\n\nE se a equipe der conta de mais ou de menos carteira? Listas montadas em 2025.\n\n"
        + de_pandas(alerta.por_fatia(grupos))
        + f"\n\nA vantagem pode ser acaso? Listas de 2025, intervalo de 95% com {alerta.SORTEIOS} sorteios de estados inteiros. "
        "Cobre a diferença entre estados, não a mudança de um ano para o outro.\n\n"
        + de_pandas(alerta.incerteza(grupos))
    )
    partes.append(
        "## 13 valor da decisão\n\nPergunta: quanto vale escolher o sinal certo? Para cada R$ 100 bilhões em dia, com a "
        "mistura do país, revisando 10%, na média das listas de 2025. Premissas: 40% do saldo inadimplente não volta e a "
        "revisão evita 20% da alta que encontra. A margem de equilíbrio é a perda por real revisado: só compensa cortar "
        "crédito que rende menos do que ela.\n\n[Código](alerta.py)\n\n" + de_pandas(alerta.valor(avaliacao))
    )
    partes.append(
        "## 14 onde olhar agora\n\nPergunta: pelo atraso curto de outubro de 2026, que 10% da carteira em dia revisar "
        "primeiro? Grupo é produto, porte e estado.\n\n[Código](alerta.py)\n\n" + de_pandas(alerta.onde_olhar(grupos))
    )
    return "\n\n".join(partes) + "\n"


if __name__ == "__main__":
    amostra = "--amostra" in sys.argv
    destino = banco.RAIZ / ("RESPOSTAS_AMOSTRA.md" if amostra else "RESPOSTAS.md")
    destino.write_text(gerar(amostra), encoding="utf-8", newline="\n")
    print(f"{destino.name} gravado")
