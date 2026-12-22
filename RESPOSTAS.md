# Respostas

Série completa do SCR.data, na versão listada em [dados/versoes.csv](dados/versoes.csv). Não edite à mão: regere com `python responder.py`.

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
| `q07_linha_nao_fecha` | 1 |
| `q08_operacoes_menos_um` | 3.873.320 |
| `q09_problematico_menor` | 360 |

## 01 inadimplencia mensal

Pergunta: a inadimplência subiu mesmo, e o número daqui bate com o oficial? Por que importa: se a leitura da base não chega perto do número divulgado, nada depois dela vale. Técnica: razão de somas, FILTER por cliente, junção com a série 21082 do SGS (outra coleta do BC).

[SQL](consultas/01_inadimplencia_mensal.sql)

| mês | carteira (R$ tri) | inadimplência (%) | oficial (%) | PF (%) | PJ (%) | atraso curto (%) |
|---|---|---|---|---|---|---|
| 2023-01 | 5,51 | 3,08 | 3,24 | 4,07 | 1,64 | 0,83 |
| 2023-02 | 5,52 | 3,22 | 3,36 | 4,15 | 1,84 | 0,79 |
| 2023-03 | 5,59 | 3,19 | 3,35 | 4,09 | 1,87 | 0,81 |
| 2023-04 | 5,58 | 3,38 | 3,54 | 4,23 | 2,11 | 0,79 |
| 2023-05 | 5,61 | 3,49 | 3,65 | 4,33 | 2,24 | 0,78 |
| 2023-06 | 5,62 | 3,41 | 3,61 | 4,19 | 2,26 | 0,76 |
| 2023-07 | 5,62 | 3,48 | 3,63 | 4,23 | 2,36 | 0,74 |
| 2023-08 | 5,7 | 3,46 | 3,61 | 4,15 | 2,42 | 0,71 |
| 2023-09 | 5,77 | 3,38 | 3,54 | 4,04 | 2,41 | 0,71 |
| 2023-10 | 5,81 | 3,39 | 3,56 | 3,97 | 2,5 | 0,73 |
| 2023-11 | 5,87 | 3,27 | 3,53 | 3,85 | 2,39 | 0,73 |
| 2023-12 | 5,97 | 3,11 | 3,29 | 3,74 | 2,16 | 0,69 |
| 2024-01 | 5,96 | 3,18 | 3,38 | 3,77 | 2,28 | 0,7 |
| 2024-02 | 5,98 | 3,19 | 3,38 | 3,76 | 2,31 | 0,69 |
| 2024-03 | 6,06 | 3,14 | 3,33 | 3,73 | 2,25 | 0,74 |
| 2024-04 | 6,09 | 3,17 | 3,37 | 3,75 | 2,26 | 0,82 |
| 2024-05 | 6,13 | 3,22 | 3,43 | 3,81 | 2,31 | 0,87 |
| 2024-06 | 6,24 | 3,11 | 3,29 | 3,74 | 2,15 | 0,82 |
| 2024-07 | 6,27 | 3,13 | 3,3 | 3,8 | 2,1 | 0,79 |
| 2024-08 | 6,34 | 3,16 | 3,33 | 3,84 | 2,11 | 0,73 |
| 2024-09 | 6,41 | 3,15 | 3,34 | 3,8 | 2,14 | 0,7 |
| 2024-10 | 6,48 | 3,1 | 3,3 | 3,75 | 2,1 | 0,74 |
| 2024-11 | 6,59 | 3,07 | 3,27 | 3,71 | 2,07 | 0,73 |
| 2024-12 | 6,68 | 3,0 | 3,08 | 3,66 | 1,97 | 0,71 |
| 2025-01 | 6,65 | 3,3 | 3,34 | 3,97 | 2,22 | 0,73 |
| 2025-02 | 6,72 | 3,41 | 3,41 | 4,09 | 2,34 | 0,78 |
| 2025-03 | 6,78 | 3,41 | 3,44 | 4,1 | 2,32 | 0,8 |
| 2025-04 | 6,82 | 3,63 | 3,67 | 4,3 | 2,56 | 0,86 |
| 2025-05 | 6,88 | 3,72 | 3,72 | 4,44 | 2,57 | 0,88 |
| 2025-06 | 6,92 | 3,74 | 3,75 | 4,48 | 2,56 | 0,89 |
| 2025-07 | 6,94 | 3,93 | 3,96 | 4,71 | 2,69 | 0,92 |
| 2025-08 | 7,01 | 4,1 | 4,14 | 4,95 | 2,75 | 0,96 |
| 2025-09 | 7,15 | 4,0 | 4,09 | 4,92 | 2,57 | 0,91 |
| 2025-10 | 7,22 | 4,17 | 4,18 | 5,11 | 2,68 | 0,92 |
| 2025-11 | 7,3 | 4,19 | 4,24 | 5,2 | 2,6 | 0,96 |
| 2025-12 | 7,44 | 4,1 | 4,2 | 5,15 | 2,49 | 0,89 |
| 2026-01 | 7,43 | 4,43 | 4,44 | 5,52 | 2,69 | 0,91 |
| 2026-02 | 7,45 | 4,65 | 4,64 | 5,76 | 2,87 | 0,89 |
| 2026-03 | 7,54 | 4,53 | 4,52 | 5,62 | 2,8 | 0,92 |
| 2026-04 | 7,56 | 4,75 | 4,64 | 5,8 | 3,06 | 1,0 |
| 2026-05 | 7,59 | 4,84 | 4,75 | 5,95 | 3,03 | 1,04 |
| 2026-06 | 7,64 | 4,62 | 4,59 | 5,68 | 2,94 | 1,02 |
| 2026-07 | 7,65 | 4,84 | 4,88 | 5,95 | 3,04 | 1,02 |
| 2026-08 | 7,72 | 5,01 | 5,05 | 6,18 | 3,12 | 0,99 |
| 2026-09 | 7,76 | 5,0 | 4,99 | 6,17 | 3,11 | 1,02 |
| 2026-10 | 7,8 | 5,1 | 5,1 | 6,34 | 3,11 | 1,04 |

## 02 por produto

Pergunta: em que produtos a inadimplência subiu, e quanto cada um pesa na alta? Por que importa: a taxa mostra onde dói; a participação na alta mostra onde está o dinheiro. Técnica: sempre outubro contra outubro (o crédito tem sazonalidade), participação com janela sobre agregado.

[SQL](consultas/02_por_produto.sql)

| produto | carteira (R$ bi) | out 2024 (%) | out 2025 (%) | out 2026 (%) | alta (R$ bi) | participação na alta (%) |
|---|---|---|---|---|---|---|
| PF rural | 682 | 2,0 | 5,8 | 8,7 | 47,1 | 23,9 |
| PF cartão | 761 | 7,4 | 9,2 | 10,9 | 39,6 | 20,1 |
| PF pessoal | 381 | 6,8 | 9,5 | 12,1 | 25,3 | 12,8 |
| PJ capital de giro | 799 | 4,0 | 4,6 | 5,5 | 17,4 | 8,8 |
| PF consignado | 820 | 2,5 | 2,6 | 4,0 | 15,8 | 8,0 |
| PF veículos | 434 | 4,4 | 5,6 | 6,7 | 13,8 | 7,0 |
| PJ outros | 906 | 2,7 | 3,5 | 3,6 | 12,8 | 6,5 |
| PF outros | 275 | 10,2 | 12,2 | 12,4 | 10,3 | 5,2 |
| PF habitacional | 1467 | 1,2 | 1,2 | 1,4 | 6,0 | 3,0 |
| PJ veículos e bens | 237 | 2,2 | 3,0 | 4,3 | 5,4 | 2,7 |
| PJ projeto e infraestrutura | 555 | 0,1 | 0,3 | 0,5 | 1,9 | 0,9 |
| PJ rural | 168 | 0,3 | 0,6 | 0,8 | 1,1 | 0,5 |
| PJ comércio exterior | 320 | 0,3 | 0,8 | 0,6 | 0,9 | 0,4 |

## 03 calote novo ou velho

Pergunta: a alta é calote novo ou calote velho que ficou na carteira? Por que importa: desde janeiro de 2025 (Resolução CMN 4.966) o banco pode demorar mais para dar baixa. Isso sobe a taxa mesmo sem calote novo, e só o calote novo pede crédito mais apertado. Técnica: decomposição LMDI por produto (os efeitos somam a variação, sem resíduo), em janelas de 12 meses.

[SQL](consultas/03_calote_novo_ou_velho.sql)

| período | variação (R$ bi) | mais carteira | troca de produtos | calote novo | permanência | sem separação | permanência (p.p.) |
|---|---|---|---|---|---|---|---|
| 10/2023 a 10/2024 | 4,4 | 21,7 | 0,3 | 5,7 | -19,4 | -3,9 | -0,3 |
| 06/2024 a 06/2025 | 64,9 | 23,4 | 4,6 | -3,1 | 42,4 | -2,5 | 0,61 |
| 10/2024 a 10/2025 | 99,8 | 26,6 | 4,5 | 25,7 | 43,6 | -0,5 | 0,6 |
| 10/2025 a 10/2026 | 97,4 | 26,9 | -3,2 | 47,4 | 23,8 | 2,5 | 0,3 |

## 04 efeitos por produto

Pergunta: em que produtos o calote é novo, e em quais é estoque antigo? Por que importa: calote novo se resolve na concessão; estoque antigo, na cobrança e na baixa. Técnica: a mesma decomposição, aberta por produto, de outubro de 2024 a outubro de 2026.

[SQL](consultas/04_efeitos_por_produto.sql)

| produto | variação (R$ bi) | tamanho | calote novo | permanência | sem separação |
|---|---|---|---|---|---|
| PF rural | 47,1 | 2,3 | 22,3 | 22,4 | 0,0 |
| PF cartão | 39,6 | 16,0 | -0,7 | 24,3 | 0,0 |
| PF pessoal | 25,3 | 6,8 | 14,8 | 3,8 | 0,0 |
| PJ capital de giro | 17,4 | 6,6 | 2,3 | 8,5 | 0,0 |
| PF consignado | 15,8 | 4,3 | 10,1 | 1,4 | 0,0 |
| PF veículos | 13,8 | 4,9 | 3,8 | 5,1 | 0,0 |
| PJ outros | 12,8 | 5,3 | 5,8 | 1,8 | 0,0 |
| PF outros | 10,3 | 4,8 | 7,2 | -1,7 | 0,0 |
| PF habitacional | 6,0 | 4,1 | 0,0 | 0,0 | 1,9 |
| PJ veículos e bens | 5,4 | 0,6 | 3,1 | 1,7 | 0,0 |
| PJ projeto e infraestrutura | 1,9 | 0,1 | 1,0 | 0,7 | 0,0 |
| PJ rural | 1,1 | 0,3 | 0,3 | 0,5 | 0,0 |
| PJ comércio exterior | 0,9 | 0,1 | 1,3 | -0,5 | 0,0 |

## 05 fatura parada

Pergunta: quanto da inadimplência é fatura de cartão vencida e parada? Por que importa: é dívida que ninguém mais concede nem recebe. Ela sobe a taxa do país sem dizer nada sobre o crédito novo. Técnica: a mesma taxa com e sem a submodalidade "Cartão de crédito - não migrado".

[SQL](consultas/05_fatura_parada.sql)

| mês | fatura parada (R$ bi) | inadimplência dela (%) | parte do total inadimplente (%) | taxa do país (%) | taxa sem ela (%) |
|---|---|---|---|---|---|
| 2023-10 | 47,6 | 74,3 | 18,0 | 3,39 | 2,8 |
| 2024-10 | 46,0 | 72,6 | 16,6 | 3,1 | 2,61 |
| 2025-10 | 64,6 | 79,8 | 17,1 | 4,17 | 3,48 |
| 2026-10 | 83,6 | 80,0 | 16,8 | 5,1 | 4,29 |

## 06 renda e rural

Pergunta: quem mais piorou foi a renda baixa? Por que importa: cortar limite por faixa de renda é uma reação comum, e o produto pode explicar mais que a renda. Técnica: taxa por faixa de renda com e sem o crédito rural, que muda a composição da renda alta.

[SQL](consultas/06_renda_e_rural.sql)

| renda | carteira (R$ bi) | rural na carteira (%) | out 2024 (%) | out 2026 (%) | sem rural 2024 (%) | sem rural 2026 (%) | alta (R$ bi) | alta só rural (R$ bi) |
|---|---|---|---|---|---|---|---|---|
| Acima de 20 salários mínimos | 1006 | 48,5 | 2,0 | 6,2 | 2,2 | 4,6 | 46,1 | 30,6 |
| Mais de 5 a 10 salários mínimos | 877 | 7,0 | 3,2 | 4,6 | 3,3 | 4,2 | 20,2 | 4,7 |
| Mais de 1 a 2 salários mínimos | 646 | 1,7 | 5,3 | 8,1 | 5,4 | 8,1 | 17,8 | 0,4 |
| Mais de 10 a 20 salários mínimos | 620 | 10,4 | 2,4 | 4,5 | 2,5 | 3,8 | 16,9 | 5,8 |
| Mais de 3 a 5 salários mínimos | 708 | 3,5 | 4,0 | 5,5 | 4,2 | 5,3 | 16,1 | 1,9 |
| Indisponível | 132 | 7,5 | 6,0 | 14,1 | 6,2 | 13,5 | 15,0 | 2,1 |
| Até 1 salário mínimo | 306 | 2,9 | 5,0 | 9,7 | 5,2 | 9,4 | 12,8 | 1,1 |
| Mais de 2 a 3 salários mínimos | 495 | 2,4 | 4,7 | 6,1 | 4,8 | 6,1 | 9,0 | 0,6 |
| Sem rendimento | 29 | 3,2 | 37,5 | 20,0 | 40,5 | 20,4 | 3,9 | 0,1 |

## 07 estados

Pergunta: por que alguns estados pioraram muito mais do que outros? Por que importa: política de crédito por estado só faz sentido se o estado for a causa. Técnica: alta em pontos percentuais com e sem o crédito rural de pessoa física.

[SQL](consultas/07_estados.sql)

| UF | rural na carteira (%) | out 2024 (%) | out 2026 (%) | alta (p.p.) | alta sem rural (p.p.) |
|---|---|---|---|---|---|
| TO | 27,3 | 3,5 | 9,5 | 6,0 | 2,9 |
| MA | 12,4 | 4,4 | 9,6 | 5,2 | 2,4 |
| MS | 22,3 | 3,7 | 7,7 | 4,0 | 2,4 |
| RO | 31,6 | 3,3 | 7,3 | 4,0 | 2,9 |
| GO | 20,7 | 3,7 | 7,5 | 3,9 | 2,1 |
| AC | 15,9 | 3,7 | 7,3 | 3,6 | 2,4 |
| MT | 26,9 | 2,9 | 6,3 | 3,4 | 2,2 |
| PA | 10,2 | 3,9 | 7,1 | 3,2 | 2,6 |
| RS | 18,4 | 2,4 | 5,4 | 3,0 | 2,4 |
| RR | 10,5 | 4,0 | 6,8 | 2,8 | 2,8 |
| AP | 0,2 | 3,8 | 6,3 | 2,5 | 2,5 |
| BA | 7,1 | 4,1 | 6,3 | 2,2 | 1,8 |
| AM | 0,8 | 3,9 | 6,0 | 2,1 | 2,0 |
| MG | 12,1 | 2,9 | 5,1 | 2,1 | 1,7 |
| AL | 3,0 | 4,3 | 6,3 | 2,0 | 1,9 |
| PI | 3,1 | 3,5 | 5,5 | 2,0 | 1,5 |
| PR | 13,2 | 2,8 | 4,7 | 1,9 | 1,5 |
| SE | 5,6 | 4,2 | 6,1 | 1,9 | 1,7 |
| ES | 12,8 | 2,8 | 4,4 | 1,6 | 1,5 |
| PB | 1,5 | 4,1 | 5,8 | 1,6 | 1,5 |
| SC | 9,3 | 2,4 | 4,0 | 1,5 | 1,4 |
| CE | 1,3 | 4,0 | 5,4 | 1,4 | 1,3 |
| RJ | 0,5 | 3,2 | 4,6 | 1,4 | 1,4 |
| RN | 0,7 | 4,3 | 5,7 | 1,3 | 1,3 |
| PE | 2,0 | 4,4 | 5,7 | 1,2 | 1,1 |
| SP | 2,9 | 2,8 | 4,0 | 1,2 | 1,1 |
| DF | 2,7 | 2,7 | 3,6 | 0,9 | 0,7 |

## 08 tipo de instituicao

Pergunta: financeira e cooperativa emprestam pior, ou só emprestam para outro público? Por que importa: comparar a taxa bruta de um banco com a de uma financeira engana. Técnica: taxa esperada = a do mesmo produto, porte e estado, somando todas as instituições (janela).

[SQL](consultas/08_tipo_de_instituicao.sql)

| segmento | carteira (R$ bi) | inadimplência (%) | esperada (%) | excesso (p.p.) |
|---|---|---|---|---|
| Fintech | 9,2 | 19,3 | 11,3 | 8,0 |
| Financeira | 425,3 | 14,0 | 10,1 | 3,9 |
| Banco | 6247,3 | 4,9 | 4,7 | 0,2 |
| Desenvolvimento/Fomento | 423,5 | 0,5 | 0,6 | -0,1 |
| Cooperativa | 548,8 | 5,6 | 7,2 | -1,7 |
| Outros | 6,6 | 1,6 | 3,6 | -2,0 |
| Arrendamento | 19,2 | 1,1 | 4,3 | -3,2 |
| Instituição de pagamento | 124,0 | 0,3 | 13,8 | -13,5 |

## 09 empresas

Pergunta: entre as empresas, o problema está no porte ou no setor? Por que importa: o banco pode apertar por porte, que é simples, ou por setor, que exige especialista. Técnica: GROUPING SETS para as duas aberturas na mesma passada pela tabela.

[SQL](consultas/09_empresas.sql)

| abertura | grupo | carteira (R$ bi) | out 2024 (%) | out 2026 (%) | alta (p.p.) |
|---|---|---|---|---|---|
| porte | Grande | 1574,2 | 0,2 | 0,6 | 0,4 |
| porte | Médio | 722,3 | 2,8 | 4,9 | 2,1 |
| porte | Pequeno | 444,4 | 6,9 | 7,4 | 0,6 |
| porte | Micro | 129,5 | 5,7 | 8,1 | 2,4 |
| porte | Indisponível | 114,1 | 0,9 | 3,4 | 2,6 |
| setor | Comércio; reparação de veículos automotores e motocicletas | 601,7 | 4,0 | 6,0 | 2,0 |
| setor | Indústrias de transformação | 565,4 | 1,6 | 2,4 | 0,8 |
| setor | Atividades financeiras, de seguros e serviços relacionados | 321,2 | 0,5 | 0,7 | 0,2 |
| setor | Transporte, armazenagem e correio | 288,5 | 1,8 | 3,5 | 1,7 |
| setor | Administração pública, defesa e seguridade social | 238,2 | 0,0 | 0,1 | 0,1 |
| setor | Eletricidade e gás | 208,9 | 0,0 | 0,3 | 0,3 |
| setor | Construção | 169,7 | 3,1 | 4,9 | 1,8 |
| setor | Atividades administrativas e serviços complementares | 149,7 | 3,0 | 3,8 | 0,8 |
| setor | Indústrias extrativas | 65,9 | 0,2 | 0,4 | 0,1 |
| setor | Agricultura, pecuária, produção florestal, pesca e aquicultura | 58,8 | 1,5 | 3,3 | 1,8 |
| setor | Atividades profissionais, científicas e técnicas | 58,7 | 4,6 | 6,1 | 1,6 |
| setor | Saúde humana e serviços sociais | 46,8 | 2,4 | 3,3 | 0,9 |
| setor | Alojamento e alimentação | 37,4 | 7,6 | 9,3 | 1,7 |
| setor | Água, esgoto, atividades de gestão de resíduos e descontaminação | 35,3 | 0,7 | 1,3 | 0,6 |
| setor | Informação e comunicação | 33,6 | 2,9 | 3,0 | 0,1 |
| setor | Atividades imobiliárias | 33,2 | 1,7 | 2,8 | 1,1 |

## 10 armadilhas

Pergunta: que erros esta base convida a cometer, e de que tamanho eles são? Por que importa: as colunas têm nomes parecidos e o resultado errado também parece razoável. Técnica: a conta certa ao lado das ingênuas. "Vencido acima de 90 dias" é só a parcela atrasada, e a inadimplência é o contrato inteiro. O número de operações vem -1 em parte das linhas, sem explicação no dicionário.

[SQL](consultas/10_armadilhas.sql)

| mês | inadimplência (%) | só parcela vencida (%) | ativo problemático (%) | linhas com operações = −1 (%) | saldo delas (%) |
|---|---|---|---|---|---|
| 2023-10 | 3,39 | 1,68 | 7,52 | 27,8 | 7,0 |
| 2024-10 | 3,1 | 1,44 | 6,7 | 27,1 | 6,6 |
| 2024-12 | 3,0 | 1,42 | 6,52 | 26,9 | 6,7 |
| 2025-01 | 3,3 | 1,62 | 7,02 | 26,6 | 6,7 |
| 2025-10 | 4,17 | 2,23 | 7,59 | 26,0 | 7,0 |
| 2026-10 | 5,1 | 2,7 | 8,61 | 26,3 | 6,5 |

## 11 janela da entrada

Pergunta: a divisão entre calote novo e antigo depende da janela que eu escolhi? Por que importa: a entrada é medida nos três meses anteriores, e essa janela é escolha minha. Se outra escolha invertesse o resultado, a conclusão não valeria. Técnica: a mesma decomposição com quatro janelas, pelos parâmetros da macro.

[SQL](consultas/11_janela_da_entrada.sql)

| janela | novo até out 2025 | permanência até out 2025 | novo até out 2026 | permanência até out 2026 |
|---|---|---|---|---|
| só o mês anterior | 34,2 | 35,1 | 59,1 | 12,1 |
| três meses anteriores (a usada) | 25,7 | 43,6 | 47,4 | 23,8 |
| seis meses anteriores | 10,8 | 58,5 | 50,7 | 20,5 |
| de três a seis meses antes | 0,3 | 68,9 | 53,3 | 17,9 |

## 12 regra de alerta

Pergunta: revisando 10% da carteira em dia, que sinal acha a maior parte da alta dos doze meses seguintes? Valores em % da alta capturada, média dos meses de início em cada ano. Escolher ao acaso acharia cerca de 10%. O teto conhece o futuro.

[Código](alerta.py)

| início | meses | inadimplência | atraso curto | piora | teto |
|---|---|---|---|---|---|
| 2024 | 12 | 23,4 | 23,6 | 17,5 | 51,8 |
| 2025 | 10 | 17,8 | 22,8 | 20,7 | 49,6 |

Prova final: o sinal é escolhido com o que já se sabia em outubro de 2025 e conferido em outubro de 2026.

| sinal | média até a escolha (%) | escolhido | resultado 12 meses depois (%) |
|---|---|---|---|
| inadimplência | 23,4 | sim | 14,4 |
| atraso curto | 23,1 |  | 22,7 |
| piora em 12 meses | 16,1 |  | 20,4 |

E se a equipe der conta de mais ou de menos carteira? Listas montadas em 2025.

| carteira revisada (%) | inadimplência | atraso curto | piora | atraso curto ganha da inadimplência |
|---|---|---|---|---|
| 5 | 6,5 | 10,9 | 11,4 | 8 de 10 |
| 10 | 17,8 | 22,8 | 20,7 | 10 de 10 |
| 15 | 27,8 | 33,7 | 29,7 | 10 de 10 |
| 20 | 36,0 | 42,6 | 37,5 | 10 de 10 |

A vantagem pode ser acaso? Listas de 2025, intervalo de 95% com 1000 sorteios de estados inteiros. Cobre a diferença entre estados, não a mudança de um ano para o outro.

| sinal | a mais que a inadimplência (p.p.) | intervalo de (p.p.) | intervalo até (p.p.) |
|---|---|---|---|
| atraso curto | 5,0 | 2,8 | 7,9 |
| piora em 12 meses | 2,9 | -1,8 | 7,7 |

## 13 valor da decisão

Pergunta: quanto vale escolher o sinal certo? Para cada R$ 100 bilhões em dia, com a mistura do país, revisando 10%, na média das listas de 2025. Premissas: 40% do saldo inadimplente não volta e a revisão evita 20% da alta que encontra. A margem de equilíbrio é a perda por real revisado: só compensa cortar crédito que rende menos do que ela.

[Código](alerta.py)

| lista | alta na lista (R$ mi) | perda (R$ mi) | perda evitada (R$ mi) | margem de equilíbrio (%) |
|---|---|---|---|---|
| ao acaso | 157 | 63 | 13 | 0,6 |
| inadimplência | 284 | 114 | 23 | 1,1 |
| atraso curto | 360 | 144 | 29 | 1,4 |
| piora em 12 meses | 326 | 130 | 26 | 1,3 |

## 14 onde olhar agora

Pergunta: pelo atraso curto de outubro de 2026, que 10% da carteira em dia revisar primeiro? Grupo é produto, porte e estado.

[Código](alerta.py)

| produto | grupos | em dia a revisar (R$ bi) | parte do produto (%) | maior grupo |
|---|---|---|---|---|
| PF cartão | 144 | 307,0 | 45,3 | Mais de 1 a 2 salários mínimos, SP |
| PF outros | 187 | 162,7 | 67,8 | Mais de 5 a 10 salários mínimos, SP |
| PF pessoal | 109 | 124,1 | 37,1 | Mais de 1 a 2 salários mínimos, SP |
| PJ outros | 41 | 66,6 | 7,6 | Pequeno, PR |
| PF rural | 68 | 60,0 | 9,7 | Acima de 20 salários mínimos, TO |
| PJ capital de giro | 10 | 10,0 | 1,3 | Indisponível, SP |
| PF veículos | 23 | 4,8 | 1,2 | Sem rendimento, SP |
| PJ comércio exterior | 2 | 2,9 | 0,9 | Indisponível, SP |
| PJ rural | 4 | 1,2 | 0,7 | Grande, PA |
| PJ veículos e bens | 1 | 0,2 | 0,1 | Grande, PA |
