-- Pergunta: financeira e cooperativa emprestam pior, ou só emprestam para outro público?
-- Por que importa: comparar a taxa bruta de um banco com a de uma financeira engana.
-- Técnica: taxa esperada = a do mesmo produto, porte e estado, somando todas as instituições (janela).
with base as (
    select segmento, carteira, inadimplente,
           sum(inadimplente) over w / nullif(sum(carteira) over w, 0) as taxa_do_grupo
    from credito
    where mes = '2026-10-31'
    window w as (partition by produto, porte, uf)
)
select
    segmento,
    round(sum(carteira) / 1e9, 1)                                                         as carteira_rs_bi,
    round(100 * sum(inadimplente) / sum(carteira), 1)                                     as inadimplencia_pct,
    round(100 * sum(carteira * taxa_do_grupo) / sum(carteira), 1)                         as esperada_pct,
    round(100 * (sum(inadimplente) - sum(carteira * taxa_do_grupo)) / sum(carteira), 1)   as excesso_pp
from base
where taxa_do_grupo is not null
group by segmento
order by excesso_pp desc, segmento;
