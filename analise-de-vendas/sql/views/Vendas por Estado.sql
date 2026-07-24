CREATE OR REPLACE VIEW vw_vendas_estado AS

SELECT

estado,

COUNT(*) AS quantidade,

ROUND(SUM(valor_total)::numeric,2) AS faturamento,

ROUND(SUM(lucro)::numeric,2) AS lucro

FROM vendas

GROUP BY estado;