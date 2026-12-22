# Decisões

Cada escolha do projeto, o que ela evita e o que custa.

## 1. Separar calote novo de calote antigo

Desde janeiro de 2025, com a Resolução CMN 4.966, a baixa a prejuízo depende da perda
que o banco espera, e não mais de um prazo fixo. Um contrato inadimplente pode ficar
mais tempo na carteira e sobe a taxa sem que ninguém novo tenha parado de pagar.

O saldo inadimplente de cada produto é escrito como um produto de quatro fatores:

> carteira total × participação do produto × entrada × permanência

- **Entrada:** parcelas vencidas de 15 a 90 dias sobre a carteira, média dos três
  meses anteriores. Quem está inadimplente hoje passou por aí.
- **Permanência:** inadimplência dividida pela entrada. Mostra quanto calote se
  acumula para cada real que entra em atraso.

**Custo:** a permanência não é só a regra contábil. Renegociar menos, cobrar pior ou
ter contratos maiores entrando em atraso também aparecem nela.

**Um viés conhecido:** um contrato antigo que fica na carteira continua gerando parcelas
de 15 a 90 dias. Isso infla a entrada, então o calote novo provavelmente está
superestimado. Não é um limite garantido, porque outros fatores, como a renegociação,
podem empurrar para o outro lado.

**A janela é uma escolha.** Três meses cobrem o caminho de quem passa de 15 a 90 dias de
atraso. A consulta [11](../consultas/11_janela_da_entrada.sql) refaz a conta com quatro
janelas. O resultado de 2026 resiste a todas. O de 2025 varia de zero a R$ 34 bilhões de
calote novo, e o texto diz isso.

## 2. Decomposição LMDI, e não "um fator de cada vez"

Mudar um fator de cada vez deixa um resíduo que depende da ordem escolhida. A LMDI
usa a média logarítmica e os efeitos somam exatamente a variação em reais. Por isso
dá para somar produtos.

**Custo:** não aceita zero. Um produto sem saldo inadimplente numa das pontas ficaria
de fora. Com os 13 produtos daqui isso não acontece nos dados completos.

## 3. Sempre o mesmo mês

O atraso curto do crédito rural mais que dobra entre março e maio, época de vencimento. Comparar
dezembro com junho misturaria estação com tendência. Todas as comparações são de
outubro com outubro, menos uma, de junho com junho, feita para conferir com o
estudo do Banco Central.

## 4. O habitacional fica fora da separação

O atraso curto do crédito habitacional foi de 0,14% para 0,35% da carteira, em degraus
(janeiro, junho e agosto de 2025). A inadimplência ficou entre 1,1% e 1,5%. Se fosse
calote novo, teria chegado a ela meses depois.

Pode ser mudança na forma de informar ou de cobrar: os dados não dizem qual. Dizem que,
nesse produto, o atraso curto deixou de antecipar a inadimplência.

**O que evitou:** contar R$ 16 bilhões de calote novo que não apareceram na inadimplência.

**Sinal que levou à descoberta:** dois efeitos enormes e opostos no mesmo produto. Quando
os efeitos se cancelam, vale desconfiar do dado antes de explicar o resultado.

## 5. Cartão é um produto só

O Banco Central separa "cartão não migrado": a fatura que venceu, não foi paga nem
financiada. Sozinha, ela parece um produto que quase dobrou e tem 80% de
inadimplência. A decomposição chamaria isso de crescimento da carteira. Junto com o
resto do cartão, aparece como permanência, que é o que é.

## 6. Sinal econômico acima do melhor histórico

Em outubro de 2025, o histórico apontava a inadimplência como melhor sinal, por 0,3
ponto. A recomendação aqui é o atraso curto, por outro motivo: ele não depende de
quando o banco dá baixa, e a regra da baixa tinha acabado de mudar.

**Honestidade:** quem seguisse só o teste no passado teria escolhido errado. O projeto
mostra essa conta em vez de apresentar o atraso curto como se fosse óbvio.

## 7. Dez por cento da carteira em dia

O limite representa o fôlego da equipe de crédito. Ele é medido sobre a carteira em
dia porque não adianta revisar a concessão de um contrato que já está perdido.

Grupos com menos de R$ 50 milhões em dia ficam de fora, porque a taxa deles oscila
demais.

Com 5%, 15% ou 20%, o atraso curto continua ganhando da inadimplência nas listas de 2025.
Com 5%, a piora em 12 meses acha um pouco mais: 11,4% contra 10,9%.

O valor em reais usa duas premissas, no topo de [alerta.py](../alerta.py):

- **40% do saldo inadimplente não volta.** É o valor que
  [Basileia](https://www.bis.org/committees/bcbs/basel-framework/standard/cre/32/inforce/2023-01-01/published/2020-03-27)
  usa para dívida de empresa sem garantia. Crédito com garantia perde menos, e cartão
  pode perder mais.
- **A revisão evita 20% da alta que encontra.** Não há dado público para isso. A margem de
  equilíbrio, que sustenta a recomendação, não depende dela.

## 8. Texto no bruto, conversão estrita no pouso

O parquet guarda os valores como vieram, com vírgula. A conversão acontece numa camada
só, sem `try_cast`: um valor inválido para a carga em vez de virar nulo e sumir da soma.

## 9. A checagem que vigia nomes

O produto sai do texto da submodalidade. Se o Banco Central renomear uma delas, as linhas
cairiam em "outros" sem erro nenhum. A checagem `q06` para a carga quando um produto
some em algum mês.

## 10. Amostra de um estado inteiro

O Amapá tem o menor número de linhas. Com todos os meses dele, o CI exercita a
comparação anual, a média de três meses e a regra de alerta.

**Custo:** os números não representam o país, e o arquivo avisa isso.

## O que ficou de fora

- **Perda esperada por contrato:** pede garantia e recuperação de cada operação, que são
  dados internos dos bancos. Aqui há só uma conta por carteira, com premissa declarada.
- **Taxa de juros:** o SCR.data não traz. Sem ela, dá para dizer a margem
  mínima que cobre a perda, mas não se cada produto a tem.
- **Previsão da taxa do país:** a pergunta aqui é onde olhar, não qual será o número.
