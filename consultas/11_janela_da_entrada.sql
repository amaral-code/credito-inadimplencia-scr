-- Pergunta: a divisão entre calote novo e antigo depende da janela que eu escolhi?
-- Por que importa: a entrada é medida nos três meses anteriores, e essa janela é escolha minha. Se outra
-- escolha invertesse o resultado, a conclusão não valeria.
-- Técnica: a mesma decomposição com quatro janelas, pelos parâmetros da macro.
with partes as (
    select 1 as ordem, 'só o mês anterior' as janela, 2025 as fim, * from efeitos('2024-10-31'::date, '2025-10-31'::date, inicio := 40)
    union all select 1, 'só o mês anterior', 2026, * from efeitos('2025-10-31'::date, '2026-10-31'::date, inicio := 40)
    union all select 2, 'três meses anteriores (a usada)', 2025, * from efeitos('2024-10-31'::date, '2025-10-31'::date)
    union all select 2, 'três meses anteriores (a usada)', 2026, * from efeitos('2025-10-31'::date, '2026-10-31'::date)
    union all select 3, 'seis meses anteriores', 2025, * from efeitos('2024-10-31'::date, '2025-10-31'::date, inicio := 190)
    union all select 3, 'seis meses anteriores', 2026, * from efeitos('2025-10-31'::date, '2026-10-31'::date, inicio := 190)
    union all select 4, 'de três a seis meses antes', 2025, * from efeitos('2024-10-31'::date, '2025-10-31'::date, inicio := 190, fim := 80)
    union all select 4, 'de três a seis meses antes', 2026, * from efeitos('2025-10-31'::date, '2026-10-31'::date, inicio := 190, fim := 80)
)
select
    janela,
    round(sum(calote_novo) filter (fim = 2025) / 1e9, 1)                                  as novo_ate_out_2025,
    round(sum(permanencia) filter (fim = 2025) / 1e9, 1)                                  as permanencia_ate_out_2025,
    round(sum(calote_novo) filter (fim = 2026) / 1e9, 1)                                  as novo_ate_out_2026,
    round(sum(permanencia) filter (fim = 2026) / 1e9, 1)                                  as permanencia_ate_out_2026
from partes
group by ordem, janela
order by ordem;
