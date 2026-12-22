# Perguntas de entrevista sobre este projeto

Cada resposta aponta onde dá para conferir.

## Negócio

**A inadimplência subiu. O banco deve apertar o crédito?**
Depende do produto. No crédito pessoal e no consignado, sim, porque a alta é calote
novo. No cartão, a alta é dívida antiga que demora a sair, e o remédio é cobrança e
baixa. Ver a [consulta 04](../consultas/04_efeitos_por_produto.sql).

**O que mudou em janeiro de 2025?**
A Resolução CMN 4.966 trocou a provisão por atraso pela provisão por perda esperada. A
baixa a prejuízo deixou de ter prazo fixo, e contratos inadimplentes passaram a ficar
mais tempo na carteira. A taxa sobe mesmo sem calote novo.

**Por que a inadimplência da renda alta triplicou?**
Porque quase metade da carteira de quem ganha acima de 20 salários mínimos é crédito
rural, que foi de 2,0% para 8,7%. Sem ele a taxa ainda dobrou, de 2,2% para 4,6%. Ver a
[consulta 06](../consultas/06_renda_e_rural.sql).

**Quanto a regra de alerta ajuda?**
Revisando 10% da carteira, ela acha cerca de 23% da alta do ano seguinte. É pouco mais
que o dobro do acaso e menos da metade do máximo possível. Serve para ordenar o
trabalho, não para decidir sozinha.

**Quanto dinheiro essa lista vale?**
Para cada R$ 100 bilhões em dia, ela contém R$ 144 milhões de perda esperada, supondo que
40% não volta. Isso é 1,4% do que se revisa. Por isso recomendo revisar caso a caso: cortar
tudo destruiria crédito bom que rende mais do que isso.

## Dados

**Como você sabe que o número está certo?**
Por três caminhos. A taxa do país bate com a série oficial 21082, de outra coleta: desde
2025 a distância máxima é de 0,11 ponto. Os testes recalculam consultas em pandas, sem
passar pelo meu SQL. E a alta até junho de 2025 dá 0,74 ponto, contra 0,78 no estudo do
Banco Central.

**Por que antes de 2025 a distância é maior?**
Em 2023 e 2024 ela fica perto de 0,2 ponto, com máximo de 0,26, e vem das empresas. O
próprio Banco Central avisa que as fontes têm escopos diferentes e podem divergir. Não
investiguei a causa exata, e nenhuma conclusão depende dela.

**Qual foi o seu maior erro?**
Aceitar o atraso curto do crédito habitacional. A primeira conta dava R$ 16 bilhões de
calote novo num produto em que a inadimplência quase não mudou. Olhei mês a mês e vi
degraus que nunca viraram inadimplência. Ver a [decisão 4](decisoes.md#4-o-habitacional-fica-fora-da-separação).

**O que acontece se o Banco Central mudar o arquivo?**
Coluna nova ou fora de ordem, a leitura por nome absorve. Valor que não é número para a
carga. Submodalidade renomeada faz um produto sumir, e a checagem `q06` para.

## Método

**E se você tivesse escolhido outra janela para medir o calote novo?**
O segundo ano não muda: o novo ganha do antigo nas quatro janelas que testei. O primeiro
muda bastante, de zero a R$ 34 bilhões, e eu digo isso no texto. Ver a
[consulta 11](../consultas/11_janela_da_entrada.sql).

**O que é LMDI?**
Uma decomposição que usa a média logarítmica para repartir a variação entre fatores
que se multiplicam. Os efeitos somam a variação exata, sem resíduo e sem depender da
ordem.

**Como garante que a regra não enxerga o futuro?**
Um teste apaga todos os dados depois de outubro de 2025 e confere que nenhum sinal até lá
muda. Outro garante que a escolha do sinal só usa medições já concluídas na data. Ver
[tests/test_alerta.py](../tests/test_alerta.py).

**Seu teste no passado teria escolhido o sinal que você recomenda?**
Não. Em outubro de 2025 a inadimplência ganhava por 0,3 ponto, praticamente um empate, e
depois achou 14,4% contra 22,7%. Recomendo o atraso curto porque ele não depende da regra
de baixa, que tinha acabado de mudar.

**Por que não usou machine learning?**
Porque um sinal só, fácil de explicar a um comitê de crédito, já mostra quanto dá para
ganhar. O teto de 50% diz o espaço que sobra. Com dados por contrato, um modelo
seria o próximo passo.

**A diferença entre os sinais é significativa?**
Entre estados, sim. As 22 medições se sobrepõem, então um teste comum exageraria a certeza. Por isso
sorteio estados inteiros: a vantagem de 5,0 pontos em 2025 fica entre 2,8 e 7,9. O que o intervalo não cobre é
outro ano ser diferente, e em 2024 os dois sinais empataram.

## Engenharia

**Por que guardar texto no parquet?**
Para o bruto ser igual à fonte. Se a conversão tiver erro, corrijo a camada e rodo de
novo, sem baixar 680 MB.

**Como o CI testa sem os dados completos?**
Com o Amapá inteiro, que está no repositório. Ele regera `RESPOSTAS_AMOSTRA.md` e falha se
o arquivo mudar.
