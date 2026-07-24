CREATE OR REPLACE VIEW vw_resumo_vendas AS

SELECT

COUNT(*) AS total_vendas,

ROUND(SUM(valor_total)::numeric,2) AS faturamento,

ROUND(SUM(lucro)::numeric,2) AS lucro,

ROUND(AVG(valor_total)::numeric,2) AS ticket_medio

FROM vendas;