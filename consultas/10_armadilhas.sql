-- Pergunta: que erros esta base convida a cometer, e de que tamanho eles são?
-- Por que importa: as colunas têm nomes parecidos e o resultado errado também parece razoável.
-- Técnica: a conta certa ao lado das ingênuas. "Vencido acima de 90 dias" é só a parcela atrasada, e a
-- inadimplência é o contrato inteiro. O número de operações vem -1 em parte das linhas, sem explicação no dicionário.
with certo as (
    select mes, 100 * sum(inadimplente) / sum(carteira) as inadimplencia,
           100 * sum(vencido_90) / sum(carteira)        as so_parcela,
           100 * sum(problematico) / sum(carteira)      as problematico
    from credito group by mes
),
oculto as (
    select mes, 100 * count(*) filter (operacoes = -1) / count(*)          as linhas,
           100 * sum(carteira) filter (operacoes = -1) / sum(carteira)     as saldo
    from pouso group by mes
)
select
    strftime(mes, '%Y-%m')                                                                as mes,
    round(inadimplencia, 2)                                                               as inadimplencia_pct,
    round(so_parcela, 2)                                                                  as so_parcela_vencida_pct,
    round(problematico, 2)                                                                as ativo_problematico_pct,
    round(linhas, 1)                                                                      as linhas_com_operacoes_menos_um_pct,
    round(saldo::double, 1)                                                               as saldo_delas_pct
from certo join oculto using (mes)
where month(mes) = 10 or mes in ('2024-12-31', '2025-01-31')
order by mes;
