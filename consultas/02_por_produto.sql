-- Pergunta: em que produtos a inadimplência subiu, e quanto cada um pesa na alta?
-- Por que importa: a taxa mostra onde dói; a participação na alta mostra onde está o dinheiro.
-- Técnica: sempre outubro contra outubro (o crédito tem sazonalidade), participação com janela sobre agregado.
select
    produto,
    round(sum(carteira) filter (mes = '2026-10-31') / 1e9)::int                           as carteira_rs_bi,
    round(100 * sum(inadimplente) filter (mes = '2024-10-31')
        / sum(carteira) filter (mes = '2024-10-31'), 1)                                   as out_2024_pct,
    round(100 * sum(inadimplente) filter (mes = '2025-10-31')
        / sum(carteira) filter (mes = '2025-10-31'), 1)                                   as out_2025_pct,
    round(100 * sum(inadimplente) filter (mes = '2026-10-31')
        / sum(carteira) filter (mes = '2026-10-31'), 1)                                   as out_2026_pct,
    round((coalesce(sum(inadimplente) filter (mes = '2026-10-31'), 0)
        - coalesce(sum(inadimplente) filter (mes = '2024-10-31'), 0)) / 1e9, 1)           as alta_rs_bi,
    round(100 * (coalesce(sum(inadimplente) filter (mes = '2026-10-31'), 0)
        - coalesce(sum(inadimplente) filter (mes = '2024-10-31'), 0))
        / sum(sum(inadimplente) filter (mes = '2026-10-31')
            - coalesce(sum(inadimplente) filter (mes = '2024-10-31'), 0)) over (), 1)     as participacao_na_alta_pct
from credito
group by produto
order by alta_rs_bi desc, produto;
