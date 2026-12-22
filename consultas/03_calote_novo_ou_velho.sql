-- Pergunta: a alta é calote novo ou calote velho que ficou na carteira?
-- Por que importa: desde janeiro de 2025 (Resolução CMN 4.966) o banco pode demorar mais para dar baixa.
-- Isso sobe a taxa mesmo sem calote novo, e só o calote novo pede crédito mais apertado.
-- Técnica: decomposição LMDI por produto (os efeitos somam a variação, sem resíduo), em janelas de 12 meses.
with janela(de, ate) as (
    values ('2023-10-31'::date, '2024-10-31'::date), ('2024-06-30', '2025-06-30'),
           ('2024-10-31', '2025-10-31'), ('2025-10-31', '2026-10-31')
),
partes as (
    select '2023-10-31'::date as de, * from efeitos('2023-10-31'::date, '2024-10-31'::date)
    union all select '2024-06-30', * from efeitos('2024-06-30'::date, '2025-06-30'::date)
    union all select '2024-10-31', * from efeitos('2024-10-31'::date, '2025-10-31'::date)
    union all select '2025-10-31', * from efeitos('2025-10-31'::date, '2026-10-31'::date)
)
select
    strftime(j.de, '%m/%Y') || ' a ' || strftime(j.ate, '%m/%Y')                          as periodo,
    round(sum(variacao) / 1e9, 1)                                                         as variacao_rs_bi,
    round(sum(volume) / 1e9, 1)                                                           as mais_carteira,
    round(sum(mistura) / 1e9, 1)                                                          as troca_de_produtos,
    round(sum(calote_novo) / 1e9, 1)                                                      as calote_novo,
    round(sum(permanencia) / 1e9, 1)                                                      as permanencia,
    round(sum(sem_separacao) / 1e9, 1)                                                    as sem_separacao,
    round(100 * sum(permanencia) / (
        select sum(carteira) from credito where mes = any_value(j.ate)), 2)               as permanencia_pp
from partes join janela j using (de)
group by j.de, j.ate
order by j.de;
