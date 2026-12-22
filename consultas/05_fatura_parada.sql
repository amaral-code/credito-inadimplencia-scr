-- Pergunta: quanto da inadimplência é fatura de cartão vencida e parada?
-- Por que importa: é dívida que ninguém mais concede nem recebe. Ela sobe a taxa do país sem dizer
-- nada sobre o crédito novo.
-- Técnica: a mesma taxa com e sem a submodalidade "Cartão de crédito - não migrado".
select
    strftime(mes, '%Y-%m')                                                                as mes,
    round(sum(carteira) filter (nao_migrado) / 1e9, 1)                                    as fatura_parada_rs_bi,
    round(100 * sum(inadimplente) filter (nao_migrado)
        / sum(carteira) filter (nao_migrado), 1)                                          as inadimplencia_dela_pct,
    round(100 * sum(inadimplente) filter (nao_migrado) / sum(inadimplente), 1)            as parte_do_total_inadimplente_pct,
    round(100 * sum(inadimplente) / sum(carteira), 2)                                     as taxa_do_pais_pct,
    round(100 * sum(inadimplente) filter (not nao_migrado)
        / sum(carteira) filter (not nao_migrado), 2)                                      as taxa_sem_ela_pct
from credito
where month(mes) = 10
group by mes
order by mes;
