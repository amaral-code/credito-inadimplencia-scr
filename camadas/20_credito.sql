-- Uma linha por mês, estado, segmento, ocupação ou setor, porte e produto.
-- Origem e indexador não entram em nenhuma pergunta, então são somados aqui.
--
-- Produto junta submodalidades que são a mesma decisão de crédito. O cartão é o caso que
-- importa: "não migrado" é a fatura que venceu e ficou parada (80% inadimplente em 2026).
-- Separado, ele pareceria um produto que cresce; junto, aparece o que é: dívida antiga
-- do cartão acumulando.
create or replace table credito as
select
    mes, uf, segmento, cliente, cnae_ocupacao as ocupacao, porte,
    case
        when cliente = 'PF' and (submodalidade like 'Cartão de crédito%'
            or submodalidade like 'Crédito rotativo vinculado a cartão%')    then 'PF cartão'
        when cliente = 'PF' and submodalidade like 'Crédito pessoal - com%'  then 'PF consignado'
        when cliente = 'PF' and submodalidade like 'Crédito pessoal - sem%'  then 'PF pessoal'
        when cliente = 'PF' and modalidade like 'Financiamentos rurais%'     then 'PF rural'
        when cliente = 'PF' and modalidade = 'Financiamentos imobiliários'   then 'PF habitacional'
        when cliente = 'PF' and submodalidade like 'Aquisição de bens - ve%' then 'PF veículos'
        when cliente = 'PF'                                                  then 'PF outros'
        when submodalidade like 'Capital de giro%'                           then 'PJ capital de giro'
        when modalidade like 'Financiamentos rurais%'                        then 'PJ rural'
        when modalidade like 'Financiamentos à %'                            then 'PJ comércio exterior'
        when submodalidade like 'Aquisição de bens%'                         then 'PJ veículos e bens'
        when submodalidade = 'Financiamento de projeto'
            or modalidade like '%infraestrutura%'                            then 'PJ projeto e infraestrutura'
        else 'PJ outros'
    end                                    as produto,
    submodalidade like '%não migrado%'     as nao_migrado,
    sum(carteira)::double                  as carteira,
    sum(inadimplente)::double              as inadimplente,
    sum(vencido_15_a_90)::double           as atraso_curto,
    sum(vencido_90)::double                as vencido_90,
    sum(problematico)::double              as problematico
from pouso
group by all;
