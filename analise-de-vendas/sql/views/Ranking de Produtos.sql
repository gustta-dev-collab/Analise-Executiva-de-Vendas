CREATE OR REPLACE VIEW vw_produtos AS

SELECT

produto,

categoria,

SUM(quantidade) AS quantidade,

ROUND(SUM(valor_total)::numeric,2) AS faturamento,

ROUND(SUM(lucro)::numeric,2) AS lucro

FROM vendas

GROUP BY produto,categoria;