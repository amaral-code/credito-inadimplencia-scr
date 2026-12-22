-- Pergunta: em que produtos o calote é novo, e em quais é estoque antigo?
-- Por que importa: calote novo se resolve na concessão; estoque antigo, na cobrança e na baixa.
-- Técnica: a mesma decomposição, aberta por produto, de outubro de 2024 a outubro de 2026.
select
    produto,
    round(variacao / 1e9, 1)                                                              as variacao_rs_bi,
    round((volume + mistura) / 1e9, 1)                                                    as tamanho,
    round(calote_novo / 1e9, 1)                                                           as calote_novo,
    round(permanencia / 1e9, 1)                                                           as permanencia,
    round(sem_separacao / 1e9, 1)                                                         as sem_separacao
from efeitos('2024-10-31'::date, '2026-10-31'::date)
order by variacao desc, produto;
