CREATE OR REPLACE VIEW vw_vendas_mensais AS

SELECT

DATE_TRUNC('month', data::date) AS mes,

COUNT(*) AS vendas,

ROUND(SUM(valor_total)::numeric,2) AS faturamento,

ROUND(SUM(lucro)::numeric,2) AS lucro

FROM vendas

GROUP BY DATE_TRUNC('month', data::date)

ORDER BY mes;