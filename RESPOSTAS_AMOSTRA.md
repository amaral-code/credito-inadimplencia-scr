# Respostas

Amostra: só o Amapá, em todos os meses. **Não cite estes números**: servem ao CI. Não edite à mão: regere com `python responder.py --amostra`.

## Qualidade dos dados

Linhas que cada checagem encontrou. De q01 a q06, qualquer valor acima de zero para a carga.

| checagem | linhas |
|---|---|
| `q01_duplicada` | 0 |
| `q02_mes_nao_fecha` | 0 |
| `q03_mes_faltando` | 0 |
| `q04_valor_ausente` | 0 |
| `q05_valor_impossivel` | 0 |
| `q06_produto_sumiu` | 0 |
| `q07_linha_nao_fecha` | 0 |
| `q08_operacoes_menos_um` | 105.503 |
| `q09_problematico_menor` | 2 |

## 01 inadimplencia mensal

Pergunta: a inadimplência subiu mesmo, e o número daqui bate com o oficial? Por que importa: se a leitura da base não chega perto do número divulgado, nada depois dela vale. Técnica: razão de somas, FILTER por cliente, junção com a série 21082 do SGS (outra coleta do BC).

[SQL](consultas/01_inadimplencia_mensal.sql)

| mês | carteira (R$ tri) | inadimplência (%) | oficial (%) | PF (%) | PJ (%) | atraso curto (%) |
|---|---|---|---|---|---|---|
| 2023-01 | 0,01 | 4,04 | 3,24 | 4,42 | 3,28 | 1,13 |
| 2023-02 | 0,01 | 4,3 | 3,36 | 4,42 | 4,05 | 1,14 |
| 2023-03 | 0,01 | 4,29 | 3,35 | 4,39 | 4,09 | 1,31 |
| 2023-04 | 0,01 | 4,5 | 3,54 | 4,46 | 4,6 | 1,14 |
| 2023-05 | 0,01 | 4,93 | 3,65 | 4,72 | 5,37 | 0,9 |
| 2023-06 | 0,01 | 4,84 | 3,61 | 4,55 | 5,45 | 0,82 |
| 2023-07 | 0,01 | 4,83 | 3,63 | 4,55 | 5,41 | 0,86 |
| 2023-08 | 0,01 | 4,68 | 3,61 | 4,4 | 5,26 | 0,88 |
| 2023-09 | 0,01 | 4,31 | 3,54 | 4,3 | 4,34 | 1,06 |
| 2023-10 | 0,01 | 4,24 | 3,56 | 4,35 | 4,02 | 0,96 |
| 2023-11 | 0,01 | 4,32 | 3,53 | 4,27 | 4,42 | 0,77 |
| 2023-12 | 0,01 | 4,29 | 3,29 | 4,27 | 4,35 | 0,73 |
| 2024-01 | 0,01 | 3,84 | 3,38 | 4,27 | 2,96 | 0,73 |
| 2024-02 | 0,01 | 3,74 | 3,38 | 4,24 | 2,68 | 0,92 |
| 2024-03 | 0,01 | 3,69 | 3,33 | 4,22 | 2,61 | 0,91 |
| 2024-04 | 0,01 | 3,75 | 3,37 | 4,32 | 2,58 | 0,89 |
| 2024-05 | 0,01 | 3,97 | 3,43 | 4,42 | 2,93 | 0,88 |
| 2024-06 | 0,01 | 3,9 | 3,29 | 4,32 | 2,9 | 0,83 |
| 2024-07 | 0,01 | 3,98 | 3,3 | 4,34 | 3,12 | 0,83 |
| 2024-08 | 0,02 | 3,83 | 3,33 | 4,23 | 2,88 | 0,75 |
| 2024-09 | 0,02 | 3,83 | 3,34 | 4,25 | 2,84 | 0,74 |
| 2024-10 | 0,02 | 3,84 | 3,3 | 4,18 | 3,04 | 0,75 |
| 2024-11 | 0,02 | 3,79 | 3,27 | 4,15 | 2,92 | 0,78 |
| 2024-12 | 0,02 | 3,78 | 3,08 | 4,23 | 2,72 | 0,84 |
| 2025-01 | 0,02 | 4,15 | 3,34 | 4,65 | 2,96 | 0,88 |
| 2025-02 | 0,02 | 4,3 | 3,41 | 4,74 | 3,24 | 0,96 |
| 2025-03 | 0,02 | 4,38 | 3,44 | 4,82 | 3,32 | 0,92 |
| 2025-04 | 0,02 | 4,64 | 3,67 | 5,16 | 3,37 | 0,93 |
| 2025-05 | 0,02 | 4,83 | 3,72 | 5,31 | 3,66 | 0,85 |
| 2025-06 | 0,02 | 5,01 | 3,75 | 5,46 | 3,93 | 0,86 |
| 2025-07 | 0,02 | 5,04 | 3,96 | 5,59 | 3,83 | 0,83 |
| 2025-08 | 0,02 | 5,18 | 4,14 | 5,65 | 4,14 | 0,94 |
| 2025-09 | 0,02 | 5,13 | 4,09 | 5,58 | 4,14 | 0,92 |
| 2025-10 | 0,02 | 5,28 | 4,18 | 5,78 | 4,14 | 0,85 |
| 2025-11 | 0,02 | 5,23 | 4,24 | 5,77 | 4,01 | 0,94 |
| 2025-12 | 0,02 | 5,26 | 4,2 | 5,87 | 3,89 | 1,1 |
| 2026-01 | 0,02 | 5,53 | 4,44 | 6,15 | 4,1 | 1,02 |
| 2026-02 | 0,02 | 6,09 | 4,64 | 6,87 | 4,27 | 1,0 |
| 2026-03 | 0,02 | 6,16 | 4,52 | 6,87 | 4,49 | 1,08 |
| 2026-04 | 0,02 | 6,74 | 4,64 | 6,91 | 6,38 | 1,15 |
| 2026-05 | 0,02 | 6,32 | 4,75 | 7,08 | 4,67 | 1,12 |
| 2026-06 | 0,02 | 5,98 | 4,59 | 6,81 | 4,22 | 1,07 |
| 2026-07 | 0,02 | 6,07 | 4,88 | 6,91 | 4,27 | 1,02 |
| 2026-08 | 0,02 | 6,35 | 5,05 | 7,12 | 4,68 | 0,97 |
| 2026-09 | 0,02 | 6,4 | 4,99 | 7,16 | 4,72 | 0,96 |
| 2026-10 | 0,02 | 6,35 | 5,1 | 7,16 | 4,55 | 1,01 |

## 02 por produto

Pergunta: em que produtos a inadimplência subiu, e quanto cada um pesa na alta? Por que importa: a taxa mostra onde dói; a participação na alta mostra onde está o dinheiro. Técnica: sempre outubro contra outubro (o crédito tem sazonalidade), participação com janela sobre agregado.

[SQL](consultas/02_por_produto.sql)

| produto | carteira (R$ bi) | out 2024 (%) | out 2025 (%) | out 2026 (%) | alta (R$ bi) | participação na alta (%) |
|---|---|---|---|---|---|---|
| PF cartão | 2 | 8,3 | 10,7 | 16,2 | 0,2 | 28,4 |
| PF consignado | 7 | 2,6 | 3,8 | 3,9 | 0,1 | 18,2 |
| PF pessoal | 1 | 8,4 | 11,7 | 16,3 | 0,1 | 17,9 |
| PF veículos | 2 | 3,1 | 4,1 | 6,1 | 0,1 | 10,6 |
| PJ capital de giro | 2 | 6,4 | 8,3 | 10,3 | 0,1 | 11,4 |
| PF habitacional | 1 | 1,0 | 1,5 | 0,8 | 0,0 | 0,1 |
| PF outros | 0 | 15,2 | 16,9 | 18,6 | 0,0 | 2,0 |
| PF rural | 0 | 3,5 | 21,6 | 28,8 | 0,0 | 1,5 |
| PJ comércio exterior | 0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 |
| PJ outros | 2 | 3,8 | 5,8 | 4,1 | 0,0 | 6,1 |
| PJ projeto e infraestrutura | 2 | 0,0 | 0,0 | 0,1 | 0,0 | 0,2 |
| PJ rural | 0 | 0,0 | 0,0 | 18,8 | 0,0 | 0,3 |
| PJ veículos e bens | 0 | 3,9 | 4,9 | 9,0 | 0,0 | 3,2 |

## 03 calote novo ou velho

Pergunta: a alta é calote novo ou calote velho que ficou na carteira? Por que importa: desde janeiro de 2025 (Resolução CMN 4.966) o banco pode demorar mais para dar baixa. Isso sobe a taxa mesmo sem calote novo, e só o calote novo pede crédito mais apertado. Técnica: decomposição LMDI por produto (os efeitos somam a variação, sem resíduo), em janelas de 12 meses.

[SQL](consultas/03_calote_novo_ou_velho.sql)

| período | variação (R$ bi) | mais carteira | troca de produtos | calote novo | permanência | sem separação | permanência (p.p.) |
|---|---|---|---|---|---|---|---|
| 10/2023 a 10/2024 | 0,0 | 0,1 | 0,0 | 0,0 | 0,0 | -0,1 | -0,1 |
| 06/2024 a 06/2025 | 0,3 | 0,1 | 0,0 | 0,0 | 0,2 | 0,0 | 1,13 |
| 10/2024 a 10/2025 | 0,4 | 0,1 | 0,0 | 0,1 | 0,2 | 0,0 | 0,84 |
| 10/2025 a 10/2026 | 0,3 | 0,1 | 0,0 | 0,1 | 0,1 | 0,0 | 0,47 |

## 04 efeitos por produto

Pergunta: em que produtos o calote é novo, e em quais é estoque antigo? Por que importa: calote novo se resolve na concessão; estoque antigo, na cobrança e na baixa. Técnica: a mesma decomposição, aberta por produto, de outubro de 2024 a outubro de 2026.

[SQL](consultas/04_efeitos_por_produto.sql)

| produto | variação (R$ bi) | tamanho | calote novo | permanência | sem separação |
|---|---|---|---|---|---|
| PF cartão | 0,2 | 0,1 | 0,0 | 0,1 | 0,0 |
| PF consignado | 0,1 | 0,0 | 0,1 | 0,0 | 0,0 |
| PF pessoal | 0,1 | 0,0 | 0,1 | 0,0 | 0,0 |
| PJ capital de giro | 0,1 | 0,0 | 0,0 | 0,1 | 0,0 |
| PF veículos | 0,1 | 0,0 | 0,0 | 0,0 | 0,0 |
| PJ outros | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 |
| PJ veículos e bens | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 |
| PF outros | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 |
| PF rural | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 |
| PJ projeto e infraestrutura | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 |
| PF habitacional | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 |

## 05 fatura parada

Pergunta: quanto da inadimplência é fatura de cartão vencida e parada? Por que importa: é dívida que ninguém mais concede nem recebe. Ela sobe a taxa do país sem dizer nada sobre o crédito novo. Técnica: a mesma taxa com e sem a submodalidade "Cartão de crédito - não migrado".

[SQL](consultas/05_fatura_parada.sql)

| mês | fatura parada (R$ bi) | inadimplência dela (%) | parte do total inadimplente (%) | taxa do país (%) | taxa sem ela (%) |
|---|---|---|---|---|---|
| 2023-10 | 0,1 | 72,9 | 16,0 | 4,24 | 3,6 |
| 2024-10 | 0,1 | 71,6 | 14,3 | 3,84 | 3,32 |
| 2025-10 | 0,2 | 81,4 | 16,1 | 5,28 | 4,47 |
| 2026-10 | 0,3 | 82,0 | 16,8 | 6,35 | 5,35 |

## 06 renda e rural

Pergunta: quem mais piorou foi a renda baixa? Por que importa: cortar limite por faixa de renda é uma reação comum, e o produto pode explicar mais que a renda. Técnica: taxa por faixa de renda com e sem o crédito rural, que muda a composição da renda alta.

[SQL](consultas/06_renda_e_rural.sql)

| renda | carteira (R$ bi) | rural na carteira (%) | out 2024 (%) | out 2026 (%) | sem rural 2024 (%) | sem rural 2026 (%) | alta (R$ bi) | alta só rural (R$ bi) |
|---|---|---|---|---|---|---|---|---|
| Até 1 salário mínimo | 1 | 0,2 | 6,2 | 12,5 | 6,2 | 12,5 | 0,1 | 0,0 |
| Indisponível | 1 | 0,0 | 5,3 | 19,6 | 5,3 | 19,6 | 0,1 | 0,0 |
| Mais de 1 a 2 salários mínimos | 1 | 0,0 | 7,5 | 12,0 | 7,5 | 12,0 | 0,1 | 0,0 |
| Mais de 3 a 5 salários mínimos | 2 | 0,0 | 3,9 | 6,1 | 3,9 | 6,1 | 0,1 | 0,0 |
| Mais de 5 a 10 salários mínimos | 4 | 0,1 | 3,5 | 4,6 | 3,5 | 4,6 | 0,1 | 0,0 |
| Acima de 20 salários mínimos | 1 | 2,6 | 2,4 | 4,5 | 2,4 | 3,9 | 0,0 | 0,0 |
| Mais de 10 a 20 salários mínimos | 2 | 0,1 | 2,7 | 3,9 | 2,7 | 3,8 | 0,0 | 0,0 |
| Mais de 2 a 3 salários mínimos | 1 | 0,1 | 5,3 | 8,4 | 5,3 | 8,4 | 0,0 | 0,0 |
| Sem rendimento | 0 | 0,5 | 45,4 | 25,1 | 50,4 | 24,7 | 0,0 | 0,0 |

## 07 estados

Pergunta: por que alguns estados pioraram muito mais do que outros? Por que importa: política de crédito por estado só faz sentido se o estado for a causa. Técnica: alta em pontos percentuais com e sem o crédito rural de pessoa física.

[SQL](consultas/07_estados.sql)

| UF | rural na carteira (%) | out 2024 (%) | out 2026 (%) | alta (p.p.) | alta sem rural (p.p.) |
|---|---|---|---|---|---|
| AP | 0,2 | 3,8 | 6,3 | 2,5 | 2,5 |

## 08 tipo de instituicao

Pergunta: financeira e cooperativa emprestam pior, ou só emprestam para outro público? Por que importa: comparar a taxa bruta de um banco com a de uma financeira engana. Técnica: taxa esperada = a do mesmo produto, porte e estado, somando todas as instituições (janela).

[SQL](consultas/08_tipo_de_instituicao.sql)

| segmento | carteira (R$ bi) | inadimplência (%) | esperada (%) | excesso (p.p.) |
|---|---|---|---|---|
| Fintech | 0,0 | 26,0 | 16,5 | 9,4 |
| Financeira | 1,3 | 13,5 | 11,6 | 1,9 |
| Cooperativa | 0,3 | 12,1 | 11,3 | 0,8 |
| Outros | 0,0 | 1,7 | 1,0 | 0,7 |
| Banco | 17,1 | 6,1 | 6,0 | 0,1 |
| Desenvolvimento/Fomento | 1,0 | 0,4 | 0,3 | 0,1 |
| Arrendamento | 0,0 | 0,0 | 9,1 | -9,1 |
| Instituição de pagamento | 0,3 | 0,0 | 19,3 | -19,2 |

## 09 empresas

Pergunta: entre as empresas, o problema está no porte ou no setor? Por que importa: o banco pode apertar por porte, que é simples, ou por setor, que exige especialista. Técnica: GROUPING SETS para as duas aberturas na mesma passada pela tabela.

[SQL](consultas/09_empresas.sql)

| abertura | grupo | carteira (R$ bi) | out 2024 (%) | out 2026 (%) | alta (p.p.) |
|---|---|---|---|---|---|
| porte | Grande | 2,8 | 0,0 | 0,1 | 0,1 |
| porte | Médio | 1,6 | 1,5 | 5,8 | 4,3 |
| porte | Pequeno | 1,1 | 10,9 | 14,0 | 3,1 |
| porte | Micro | 0,4 | 8,7 | 8,5 | -0,2 |
| porte | Indisponível | 0,4 | 0,7 | 1,1 | 0,4 |
| setor | Administração pública, defesa e seguridade social | 2,3 | 0,0 | 0,0 | 0,0 |
| setor | Comércio; reparação de veículos automotores e motocicletas | 1,6 | 4,9 | 9,3 | 4,4 |
| setor | Eletricidade e gás | 0,5 | 4,4 | 0,0 | -4,4 |
| setor | Indústrias de transformação | 0,4 | 3,6 | 4,2 | 0,6 |
| setor | Transporte, armazenagem e correio | 0,3 | 2,4 | 9,0 | 6,6 |
| setor | Construção | 0,3 | 14,2 | 11,6 | -2,6 |
| setor | Atividades profissionais, científicas e técnicas | 0,2 | 2,4 | 2,8 | 0,3 |
| setor | Atividades administrativas e serviços complementares | 0,2 | 5,9 | 12,5 | 6,6 |
| setor | Água, esgoto, atividades de gestão de resíduos e descontaminação | 0,1 | 0,6 | 0,3 | -0,3 |
| setor | Informação e comunicação | 0,1 | 2,1 | 1,6 | -0,4 |
| setor | Alojamento e alimentação | 0,1 | 6,9 | 14,6 | 7,7 |
| setor | Saúde humana e serviços sociais | 0,1 | 8,1 | 8,4 | 0,3 |

## 10 armadilhas

Pergunta: que erros esta base convida a cometer, e de que tamanho eles são? Por que importa: as colunas têm nomes parecidos e o resultado errado também parece razoável. Técnica: a conta certa ao lado das ingênuas. "Vencido acima de 90 dias" é só a parcela atrasada, e a inadimplência é o contrato inteiro. O número de operações vem -1 em parte das linhas, sem explicação no dicionário.

[SQL](consultas/10_armadilhas.sql)

| mês | inadimplência (%) | só parcela vencida (%) | ativo problemático (%) | linhas com operações = −1 (%) | saldo delas (%) |
|---|---|---|---|---|---|
| 2023-10 | 4,24 | 2,0 | 7,68 | 42,5 | 20,0 |
| 2024-10 | 3,84 | 1,48 | 7,81 | 41,9 | 17,2 |
| 2024-12 | 3,78 | 1,49 | 7,67 | 41,9 | 17,2 |
| 2025-01 | 4,15 | 1,75 | 8,52 | 41,6 | 17,0 |
| 2025-10 | 5,28 | 2,38 | 8,63 | 40,2 | 18,7 |
| 2026-10 | 6,35 | 3,0 | 9,44 | 40,1 | 19,8 |

## 11 janela da entrada

Pergunta: a divisão entre calote novo e antigo depende da janela que eu escolhi? Por que importa: a entrada é medida nos três meses anteriores, e essa janela é escolha minha. Se outra escolha invertesse o resultado, a conclusão não valeria. Técnica: a mesma decomposição com quatro janelas, pelos parâmetros da macro.

[SQL](consultas/11_janela_da_entrada.sql)

| janela | novo até out 2025 | permanência até out 2025 | novo até out 2026 | permanência até out 2026 |
|---|---|---|---|---|
| só o mês anterior | 0,1 | 0,1 | 0,1 | 0,1 |
| três meses anteriores (a usada) | 0,1 | 0,2 | 0,1 | 0,1 |
| seis meses anteriores | 0,0 | 0,2 | 0,2 | 0,0 |
| de três a seis meses antes | 0,0 | 0,2 | 0,2 | 0,0 |

## 12 regra de alerta

Pergunta: revisando 10% da carteira em dia, que sinal acha a maior parte da alta dos doze meses seguintes? Valores em % da alta capturada, média dos meses de início em cada ano. Escolher ao acaso acharia cerca de 10%. O teto conhece o futuro.

[Código](alerta.py)

| início | meses | inadimplência | atraso curto | piora | teto |
|---|---|---|---|---|---|
| 2024 | 12 | 24,7 | 26,4 | 13,4 | 34,4 |
| 2025 | 10 | 23,3 | 35,0 | 9,5 | 57,3 |

Prova final: o sinal é escolhido com o que já se sabia em outubro de 2025 e conferido em outubro de 2026.

| sinal | média até a escolha (%) | escolhido | resultado 12 meses depois (%) |
|---|---|---|---|
| inadimplência | 24,3 |  | 14,4 |
| atraso curto | 25,6 | sim | 40,8 |
| piora em 12 meses | 15,5 |  | 21,3 |

E se a equipe der conta de mais ou de menos carteira? Listas montadas em 2025.

| carteira revisada (%) | inadimplência | atraso curto | piora | atraso curto ganha da inadimplência |
|---|---|---|---|---|
| 5 | 8,5 | 15,3 | 4,7 | 10 de 10 |
| 10 | 23,3 | 35,0 | 9,5 | 9 de 10 |
| 15 | 45,8 | 48,6 | 14,4 | 4 de 10 |
| 20 | 61,9 | 60,7 | 18,4 | 3 de 10 |

A vantagem pode ser acaso? Listas de 2025, intervalo de 95% com 1000 sorteios de estados inteiros. Cobre a diferença entre estados, não a mudança de um ano para o outro.

| sinal | a mais que a inadimplência (p.p.) | intervalo de (p.p.) | intervalo até (p.p.) |
|---|---|---|---|
| atraso curto | 11,7 | 11,7 | 11,7 |
| piora em 12 meses | -13,7 | -13,7 | -13,7 |

## 13 valor da decisão

Pergunta: quanto vale escolher o sinal certo? Para cada R$ 100 bilhões em dia, com a mistura do país, revisando 10%, na média das listas de 2025. Premissas: 40% do saldo inadimplente não volta e a revisão evita 20% da alta que encontra. A margem de equilíbrio é a perda por real revisado: só compensa cortar crédito que rende menos do que ela.

[Código](alerta.py)

| lista | alta na lista (R$ mi) | perda (R$ mi) | perda evitada (R$ mi) | margem de equilíbrio (%) |
|---|---|---|---|---|
| ao acaso | 240 | 96 | 19 | 1,0 |
| inadimplência | 595 | 238 | 48 | 2,4 |
| atraso curto | 828 | 331 | 66 | 3,3 |
| piora em 12 meses | 218 | 87 | 17 | 0,9 |

## 14 onde olhar agora

Pergunta: pelo atraso curto de outubro de 2026, que 10% da carteira em dia revisar primeiro? Grupo é produto, porte e estado.

[Código](alerta.py)

| produto | grupos | em dia a revisar (R$ bi) | parte do produto (%) | maior grupo |
|---|---|---|---|---|
| PF cartão | 5 | 0,8 | 51,9 | Mais de 3 a 5 salários mínimos, AP |
| PF pessoal | 3 | 0,4 | 41,1 | Mais de 1 a 2 salários mínimos, AP |
| PF outros | 3 | 0,2 | 100,0 | Mais de 5 a 10 salários mínimos, AP |
| PJ outros | 1 | 0,2 | 10,2 | Pequeno, AP |
| PF veículos | 1 | 0,1 | 3,8 | Sem rendimento, AP |
| PJ capital de giro | 1 | 0,1 | 6,1 | Micro, AP |
