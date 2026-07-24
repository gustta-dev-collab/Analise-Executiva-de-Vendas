CREATE OR REPLACE VIEW vw_vendedores AS

SELECT

vendedor,

COUNT(*) AS vendas,

ROUND(SUM(valor_total)::numeric,2) AS faturamento,

ROUND(SUM(lucro)::numeric,2) AS lucro

FROM vendas

GROUP BY vendedor;