-- Pergunta: quem mais piorou foi a renda baixa?
-- Por que importa: cortar limite por faixa de renda é uma reação comum, e o produto pode explicar mais que a renda.
-- Técnica: taxa por faixa de renda com e sem o crédito rural, que muda a composição da renda alta.
select
    porte                                                                                 as renda,
    round(sum(carteira) filter (mes = '2026-10-31') / 1e9)::int                           as carteira_rs_bi,
    round(100 * sum(carteira) filter (mes = '2026-10-31' and produto = 'PF rural')
        / sum(carteira) filter (mes = '2026-10-31'), 1)                                   as rural_na_carteira_pct,
    round(100 * sum(inadimplente) filter (mes = '2024-10-31')
        / sum(carteira) filter (mes = '2024-10-31'), 1)                                   as out_2024_pct,
    round(100 * sum(inadimplente) filter (mes = '2026-10-31')
        / sum(carteira) filter (mes = '2026-10-31'), 1)                                   as out_2026_pct,
    round(100 * sum(inadimplente) filter (mes = '2024-10-31' and produto <> 'PF rural')
        / sum(carteira) filter (mes = '2024-10-31' and produto <> 'PF rural'), 1)         as sem_rural_2024_pct,
    round(100 * sum(inadimplente) filter (mes = '2026-10-31' and produto <> 'PF rural')
        / sum(carteira) filter (mes = '2026-10-31' and produto <> 'PF rural'), 1)         as sem_rural_2026_pct,
    round((sum(inadimplente) filter (mes = '2026-10-31')
        - sum(inadimplente) filter (mes = '2024-10-31')) / 1e9, 1)                        as alta_rs_bi,
    round((sum(inadimplente) filter (mes = '2026-10-31' and produto = 'PF rural')
        - sum(inadimplente) filter (mes = '2024-10-31' and produto = 'PF rural')) / 1e9, 1) as alta_so_rural_rs_bi
from credito
where cliente = 'PF'
group by porte
order by alta_rs_bi desc, porte;
