-- Lê os meses do SCR.data e só acerta os tipos: vírgula decimal vira ponto.
-- O cast é estrito de propósito: um valor que não é número para a carga em vez de virar nulo.
-- "1.234,56" também para: com ponto de milhar o número teria dois pontos.
create or replace table pouso as
select
    data_base::date                                                      as mes,
    uf, segmento, cliente, cnae_ocupacao, porte, modalidade, submodalidade, origem, indexador,
    numero_de_operacoes::bigint                                          as operacoes,
    replace(carteira_a_vencer, ',', '.')::decimal(18, 2)                 as a_vencer,
    replace(vencido_de_15_ate_90_dias, ',', '.')::decimal(18, 2)         as vencido_15_a_90,
    replace(vencido_acima_de_90_dias, ',', '.')::decimal(18, 2)          as vencido_90,
    replace(carteira_ativa, ',', '.')::decimal(18, 2)                    as carteira,
    replace(carteira_inadimplencia, ',', '.')::decimal(18, 2)            as inadimplente,
    replace(ativo_problematico, ',', '.')::decimal(18, 2)                as problematico
from read_parquet('{pasta}/scr_*.parquet', union_by_name = true);

create or replace table oficial as
select last_day((mes || '-01')::date) as mes, recorte, inadimplencia_pct
from read_csv('{raiz}/dados/oficial/inadimplencia_sgs.csv', types = {'mes': 'varchar'});
