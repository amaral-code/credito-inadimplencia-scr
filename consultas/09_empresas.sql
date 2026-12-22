-- Pergunta: entre as empresas, o problema está no porte ou no setor?
-- Por que importa: o banco pode apertar por porte, que é simples, ou por setor, que exige especialista.
-- Técnica: GROUPING SETS para as duas aberturas na mesma passada pela tabela.
with corte as (
    select
        case when grouping(porte) = 0 then 'porte' else 'setor' end                       as abertura,
        coalesce(porte, ocupacao)                                                         as grupo,
        sum(carteira) filter (mes = '2026-10-31')                                         as carteira,
        sum(inadimplente) filter (mes = '2024-10-31') / sum(carteira) filter (mes = '2024-10-31') as t24,
        sum(inadimplente) filter (mes = '2026-10-31') / sum(carteira) filter (mes = '2026-10-31') as t26
    from credito
    where cliente = 'PJ'
    group by grouping sets ((porte), (ocupacao))
)
select
    abertura, grupo,
    round(carteira / 1e9, 1)                                                              as carteira_rs_bi,
    round(100 * t24, 1)                                                                   as out_2024_pct,
    round(100 * t26, 1)                                                                   as out_2026_pct,
    round(100 * (t26 - t24), 1)                                                           as alta_pp
from corte
where carteira >= 0.01 * (select sum(carteira) from credito where cliente = 'PJ' and mes = '2026-10-31')
order by abertura, carteira desc, grupo;
