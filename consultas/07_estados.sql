-- Pergunta: por que alguns estados pioraram muito mais do que outros?
-- Por que importa: política de crédito por estado só faz sentido se o estado for a causa.
-- Técnica: alta em pontos percentuais com e sem o crédito rural de pessoa física.
with uf as (
    select uf,
        sum(carteira) filter (mes = '2026-10-31' and produto = 'PF rural')
            / sum(carteira) filter (mes = '2026-10-31')                                   as rural,
        sum(inadimplente) filter (mes = '2024-10-31') / sum(carteira) filter (mes = '2024-10-31') as t24,
        sum(inadimplente) filter (mes = '2026-10-31') / sum(carteira) filter (mes = '2026-10-31') as t26,
        sum(inadimplente) filter (mes = '2024-10-31' and produto <> 'PF rural')
            / sum(carteira) filter (mes = '2024-10-31' and produto <> 'PF rural')         as s24,
        sum(inadimplente) filter (mes = '2026-10-31' and produto <> 'PF rural')
            / sum(carteira) filter (mes = '2026-10-31' and produto <> 'PF rural')         as s26
    from credito
    group by uf
)
select
    uf,
    round(100 * rural, 1)                                                                 as rural_na_carteira_pct,
    round(100 * t24, 1)                                                                   as out_2024_pct,
    round(100 * t26, 1)                                                                   as out_2026_pct,
    round(100 * (t26 - t24), 1)                                                           as alta_pp,
    round(100 * (s26 - s24), 1)                                                           as alta_sem_rural_pp
from uf
order by alta_pp desc, uf;
