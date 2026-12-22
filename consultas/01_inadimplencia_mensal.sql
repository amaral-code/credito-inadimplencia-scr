-- Pergunta: a inadimplência subiu mesmo, e o número daqui bate com o oficial?
-- Por que importa: se a leitura da base não chega perto do número divulgado, nada depois dela vale.
-- Técnica: razão de somas, FILTER por cliente, junção com a série 21082 do SGS (outra coleta do BC).
select
    strftime(c.mes, '%Y-%m')                                                              as mes,
    round(sum(carteira) / 1e12, 2)                                                        as carteira_rs_tri,
    round(100 * sum(inadimplente) / sum(carteira), 2)                                     as inadimplencia_pct,
    any_value(o.inadimplencia_pct)                                                        as oficial_pct,
    round(100 * sum(inadimplente) filter (cliente = 'PF')
        / sum(carteira) filter (cliente = 'PF'), 2)                                       as pf_pct,
    round(100 * sum(inadimplente) filter (cliente = 'PJ')
        / sum(carteira) filter (cliente = 'PJ'), 2)                                       as pj_pct,
    round(100 * sum(atraso_curto) / sum(carteira), 2)                                     as atraso_curto_pct
from credito c
left join oficial o on o.mes = c.mes and o.recorte = 'total'
group by c.mes
order by c.mes;
