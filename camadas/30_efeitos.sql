-- Por que o saldo inadimplente mudou? Decomposição LMDI: cada produto é
--     inadimplente = carteira total x participação x entrada x permanência
-- entrada     = atraso de 15 a 90 dias sobre a carteira, média dos três meses anteriores
--               (quem fica inadimplente hoje estava em atraso curto há um a três meses)
-- permanência = inadimplência dividida pela entrada: quanto calote se acumula por real que
--               entra em atraso. Sobe quando o banco demora mais para dar baixa.
-- A média logarítmica faz os quatro efeitos somarem a variação em reais, sem resíduo.
-- inicio e fim dizem quantos dias antes do mês entram na média da entrada. O padrão pega os três
-- meses anteriores; a consulta 11 troca a janela para medir quanto o resultado depende dela.
create or replace macro produto_mes(inicio := 100, fim := 20) as table
with m as (
    select mes, produto, sum(carteira) as carteira, sum(inadimplente) as inadimplente,
           sum(atraso_curto) as atraso_curto
    from credito
    group by 1, 2
)
select
    mes, produto, carteira, inadimplente,
    sum(carteira) over (partition by mes)                    as total,
    sum(atraso_curto) over anteriores / sum(carteira) over anteriores as entrada,
    count(*) over anteriores                                 as meses_na_entrada
from m
window anteriores as (
    partition by produto order by mes
    range between to_days(inicio) preceding and to_days(fim) preceding
);

-- No habitacional o atraso curto sobe em degraus em janeiro, junho e agosto de 2025, e a
-- inadimplência não acompanha nem um ano depois. Ali ele não serve para medir calote novo, e os
-- dois efeitos de taxa ficam juntos, em sem_separacao.
create or replace macro efeitos(de, ate, inicio := 100, fim := 20) as table
select
    produto,
    n.inadimplente - v.inadimplente                                              as variacao,
    peso * ln(n.total / v.total)                                                 as volume,
    peso * ln((n.carteira / n.total) / (v.carteira / v.total))                   as mistura,
    case when separa then peso * ln(n.entrada / v.entrada) else 0 end            as calote_novo,
    case when separa then peso * ln((n.taxa / n.entrada) / (v.taxa / v.entrada))
         else 0 end                                                              as permanencia,
    case when separa then 0 else peso * ln(n.taxa / v.taxa) end                  as sem_separacao
from (select *, inadimplente / carteira as taxa from produto_mes(inicio, fim) where mes = de) v
join (select *, inadimplente / carteira as taxa from produto_mes(inicio, fim) where mes = ate) n using (produto),
lateral (select
    -- a média logarítmica de dois valores iguais é o próprio valor
    case when n.inadimplente = v.inadimplente then n.inadimplente
         else (n.inadimplente - v.inadimplente) / ln(n.inadimplente / v.inadimplente) end as peso,
    produto <> 'PF habitacional' and n.entrada > 0 and v.entrada > 0 as separa)
-- produto que ainda não existia ou zerou não tem logaritmo; a consulta 03 mostra quanto ficou de fora
where v.inadimplente > 0 and n.inadimplente > 0;
