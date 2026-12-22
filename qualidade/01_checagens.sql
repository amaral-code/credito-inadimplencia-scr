-- Cada checagem é uma visão com as linhas suspeitas. As marcadas com "deve ser zero"
-- param a carga; as outras são características da base que o README explica.

-- deve ser zero: a mesma combinação duas vezes no mês dobraria o saldo
create or replace view q01_duplicada as
select mes, uf, segmento, cliente, cnae_ocupacao, porte, modalidade, submodalidade, origem, indexador
from pouso group by all having count(*) > 1;

-- deve ser zero: no mês, carteira tem que ser a vencer mais vencida (tolerância de 0,001%)
create or replace view q02_mes_nao_fecha as
select mes, sum(a_vencer + vencido_15_a_90 + vencido_90) as partes, sum(carteira) as carteira
from pouso group by 1 having abs(partes - carteira) > 0.00001 * sum(carteira);

-- deve ser zero: buraco na série quebraria a comparação com o ano anterior e a média de três meses
create or replace view q03_mes_faltando as
select g.mes from (
    select last_day(unnest(generate_series(date_trunc('month', min(mes)), max(mes), interval 1 month))::date) as mes
    from pouso
) g where g.mes not in (select mes from pouso);

-- deve ser zero: valor ausente
create or replace view q04_valor_ausente as
select * from pouso
where mes is null or cliente is null or submodalidade is null or carteira is null or inadimplente is null or vencido_15_a_90 is null;

-- deve ser zero: valor impossível
create or replace view q05_valor_impossivel as
select * from pouso where carteira < 0 or inadimplente < 0 or inadimplente > carteira or vencido_90 > inadimplente + 0.05;

-- deve ser zero: produto que some em algum mês. Se o BC mudar o nome de uma submodalidade, ela
-- cairia calada em "outros"; aqui a carga para.
create or replace view q06_produto_sumiu as
select p.produto, m.mes
from (select distinct produto from credito) p cross join (select distinct mes from credito) m
where not exists (select 1 from credito c where c.produto = p.produto and c.mes = m.mes);

create or replace view q07_linha_nao_fecha as
select * from pouso where abs(a_vencer + vencido_15_a_90 + vencido_90 - carteira) > 0.05;

create or replace view q08_operacoes_menos_um as
select * from pouso where operacoes = -1;

create or replace view q09_problematico_menor as
select * from pouso where problematico < inadimplente;
