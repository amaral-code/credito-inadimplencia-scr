[English](README.en.md)

[![CI](https://github.com/amaral-code/credito-inadimplencia-scr/actions/workflows/ci.yml/badge.svg)](https://github.com/amaral-code/credito-inadimplencia-scr/actions/workflows/ci.yml)

# Calote novo ou calote velho? A alta da inadimplência no Brasil

> **Resposta curta:** em 2026, a alta virou calote novo: R$ 47 bilhões, contra R$ 24 bilhões de dívida antiga.
> Para escolher que crédito rever, o atraso de 15 a 90 dias acha 5 pontos a mais da alta seguinte que a
> inadimplência (intervalo de 95%: 2,8 a 7,9).

A inadimplência do crédito foi de 3,1% para 5,1% em dois anos. Parte disso é
gente e empresa que parou de pagar. Outra parte é dívida antiga que passou a
ficar mais tempo na carteira, depois que a regra contábil mudou em janeiro de
2025. Este projeto usa os dados do Banco Central (14,3 milhões de linhas, de
janeiro de 2023 a outubro de 2026) para separar as duas e responder **onde um
banco deve apertar o crédito e que sinal deve olhar**.

![Calote novo e antigo](figuras/1-novo-ou-velho.png)

## Como explicar em 1 minuto

1. **Problema:** o saldo inadimplente cresceu R$ 197 bilhões entre outubro de
   2024 e outubro de 2026. Apertar o crédito só resolve a parte que é calote
   novo.
2. **Decisão:** separar calote novo de calote antigo, achar os produtos em que
   cada um domina e testar que sinal avisa onde a inadimplência vai subir.
3. **Engenharia:** download por ETag, 46 meses em parquet e DuckDB. São seis
   checagens que param a carga, onze consultas em SQL, uma decomposição que soma
   sem resíduo e uma regra de alerta testada só com o passado.
4. **Prova:** 57 testes, com arquivos escritos à mão, erros plantados e contas
   refeitas em pandas. O resultado de outubro de 2026, 5,10%, é o mesmo da
   [série oficial 21082](https://api.bcb.gov.br/dados/serie/bcdata.sgs.21082/dados?formato=json&dataInicial=01/01/2023),
   que vem de outra coleta.
5. **O que deu errado:** a primeira conta punha R$ 16 bilhões de calote novo no
   crédito habitacional. O atraso curto desse produto sobe em degraus em 2025,
   mas a inadimplência não acompanha nem mais de um ano depois. O sinal não serve
   ali, e o produto saiu da separação.

## O que os dados mostram

- **A causa da alta trocou.** De outubro de 2024 a outubro de 2025, o calote
  antigo que ficou na carteira somou R$ 44 bilhões, e o novo, R$ 26 bilhões. No
  ano seguinte foi o contrário: R$ 24 bilhões e R$ 47 bilhões.
- **O segundo ano é mais firme que o primeiro.** A conta depende de quantos meses de
  atraso eu olho para trás. Em quatro janelas testadas, o calote novo de 2026 fica
  entre R$ 47 e R$ 59 bilhões, sempre maior que o antigo. O de 2025 vai de zero a
  R$ 34 bilhões, e na janela mais curta quase empata com o antigo.
- **O campo foi o que mais piorou.** O crédito rural da pessoa física foi de 2,0%
  para 8,7%. Ele é 9% da carteira e 24% da alta.
- **A renda alta também piorou, e é onde está o dinheiro.** Acima de 20 salários
  mínimos, a taxa triplicou, de 2,0% para 6,2%, e somou R$ 46 bilhões. Dois terços
  vieram do crédito rural. Até 1 salário mínimo, ela foi de 5,0% para 9,7%, com
  R$ 13 bilhões.
- **No cartão, o problema é estoque.** Dos R$ 40 bilhões de alta, R$ 24 bilhões
  são calote que demora mais a sair da carteira. O calote novo não cresceu.
- **Tocantins e Maranhão lideram a alta.** Sem o crédito rural, a do Tocantins cai de
  6,0 para 2,9 pontos.

![Inadimplência por produto](figuras/2-produtos.png)

## A decisão: onde apertar e que sinal olhar

| Produto | O que domina a alta | O que fazer |
|---|---|---|
| Crédito pessoal e consignado (PF) | Calote novo: R$ 25 bi de R$ 41 bi | Rever a concessão |
| Rural (PF) | Metade novo, metade antigo | Rever a concessão e renegociar |
| Cartão (PF) | Calote antigo: R$ 24 bi de R$ 40 bi | Cobrança e baixa, não corte de limite |
| Capital de giro (PJ) | Calote antigo: R$ 9 bi de R$ 17 bi | Cobrança e baixa |

**O sinal importa.** Um banco que só consegue revisar 10% da carteira em dia
precisa escolher por onde começar. A tabela mostra que parte da alta dos doze
meses seguintes cada sinal teria encontrado:

| Lista montada em | Pela inadimplência | Pelo atraso de 15 a 90 dias | Teto, conhecendo o futuro |
|---|---|---|---|
| 2024 | 23,4% | 23,6% | 51,8% |
| 2025 | 17,8% | **22,8%** | 49,6% |

- **A inadimplência passou a avisar menos.** Com dívida antiga acumulada, ela mostra
  onde o calote esteve, não onde vai aparecer.
- **O histórico teria enganado.** Em outubro de 2025, a inadimplência tinha o melhor
  passado, por 0,3 ponto. Um ano depois ela encontrou 14,4% da alta, e o atraso
  curto, 22,7%.
- **A vantagem do atraso curto passa do acaso; a da piora, não.** Sorteando estados, o atraso curto acha de 2,8
  a 7,9 pontos a mais que a inadimplência nas listas de 2025. Para a piora em 12 meses, o intervalo
  vai de −1,8 a 7,7. Ele não cobre a mudança de um ano para o outro.
- **Quanto vale.** Para cada R$ 100 bilhões em dia, a lista pelo atraso curto contém
  R$ 360 milhões de alta, contra R$ 284 milhões na da inadimplência. Se 40% desse
  saldo não volta, a perda esperada na lista é de R$ 144 milhões.
- **É lista para revisar, não para cortar.** Essa perda equivale a 1,4% do que foi
  revisado. Cortar tudo só compensaria em crédito com margem menor do que isso.
- **Vale para outros tamanhos de equipe.** Revisando de 5% a 20% da carteira, o atraso
  curto ganha da inadimplência. Com 5%, porém, a piora em 12 meses passa um pouco à
  frente dele.
- **A regra ajuda, mas não resolve.** O atraso curto acha pouco mais que o dobro do
  acaso (10%) e menos da metade do teto.

![Sinais](figuras/3-sinais.png)

## Arquitetura

```mermaid
flowchart LR
    A[Banco Central<br/>4 pacotes, 46 meses] -->|ETag mudou?| B[dados/bruto<br/>parquet, tudo texto]
    B --> C[pouso<br/>conversão estrita]
    C --> D[(credito<br/>13 produtos)]
    C --> F{6 checagens<br/>que param a carga}
    D --> F
    F --> E[efeitos<br/>volume, mistura,<br/>novo, permanência]
    F --> G[11 consultas]
    F --> H[regra de alerta]
    S[SGS<br/>série oficial] --> G
    E --> G
    G --> I[RESPOSTAS.md]
    H --> I
```

## Técnicas

| Técnica | Onde |
| --- | --- |
| Decomposição LMDI, que soma a variação sem resíduo | [camadas/30_efeitos.sql](camadas/30_efeitos.sql) |
| Macro de tabela com janela de datas por parâmetro | [camadas/30_efeitos.sql](camadas/30_efeitos.sql), usada em [consultas/11](consultas/11_janela_da_entrada.sql) |
| Teste no passado sem enxergar o futuro | [alerta.py](alerta.py) |
| Comparação com o mesmo produto, porte e estado (janela) | [consultas/08](consultas/08_tipo_de_instituicao.sql) |
| Duas aberturas numa passada só com `GROUPING SETS` | [consultas/09](consultas/09_empresas.sql) |
| Download que só repete o que o servidor mudou (ETag) | [extrair/scr.py](extrair/scr.py) |

## Qualidade dos dados

- **Duas colunas parecidas, resultados bem diferentes.** "Vencido acima de 90 dias" é
  só a parcela atrasada; a inadimplência é o contrato inteiro. Trocar uma pela
  outra daria 2,7% no lugar de 5,1%.
- **Número de operações igual a `-1`.** Acontece em 26% das linhas de outubro de 2026,
  que somam 6,5% do saldo, e o dicionário não explica. Somar a coluna daria errado,
  e por isso nenhuma conta usa valor médio por operação.
- **"Cartão não migrado" não é um produto.** É a fatura que venceu, não foi paga nem
  parcelada: R$ 84 bilhões, 80% inadimplentes. Aqui ela fica junto do cartão.
- **O ativo problemático mudou de definição** em janeiro de 2025, então não serve
  para comparar os anos.
- **Uma linha em 14,3 milhões não fecha** (diferença de R$ 3 mil). Fica, e a
  checagem `q07` avisa.

## Como rodar

Precisa de Python 3.13 e uns 900 MB de disco para os dados.

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt   # Windows: .venv/Scripts/pip
python extrair/scr.py                       # baixa 680 MB do Banco Central
python extrair/oficial.py                   # série oficial, para conferir
python banco.py                             # monta e confere (~30 s)
pytest -q                                   # 57 testes
python responder.py                         # regera RESPOSTAS.md (~40 s)
python figuras.py                           # regera os gráficos
```

Sem baixar nada, `python responder.py --amostra` usa a amostra do repositório (o
Amapá inteiro, em todos os meses). É o que o CI faz.

O Banco Central regrava até meses antigos, então os números podem mudar. A
versão usada aqui está em [dados/versoes.csv](dados/versoes.csv).

Uma vez por mês, o [GitHub Actions](.github/workflows/fonte.yml) baixa a série completa e roda
as checagens, para avisar se a fonte mudar de formato.

## Estrutura

```
extrair/     download do SCR.data, série oficial e amostra
camadas/     leitura, crédito por produto e decomposição
qualidade/   9 checagens, 6 delas param a carga
consultas/   11 perguntas, uma por arquivo
alerta.py    regra de alerta e teste no passado
tests/       arquivos à mão, erros plantados e conferência em pandas
docs/        decisões, conclusões e perguntas de entrevista
```

## Fonte

[SCR.data](https://dadosabertos.bcb.gov.br/dataset/scr_data) e
[SGS](https://www3.bcb.gov.br/sgspub/), do Banco Central do Brasil. Dados públicos e
agregados, sem informação de pessoa ou empresa.

## Treino

[docs/perguntas-de-entrevista.md](docs/perguntas-de-entrevista.md) tem as
perguntas que este projeto costuma gerar, com resposta.
