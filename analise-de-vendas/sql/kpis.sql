-- Faturamento Total

SELECT
ROUND(SUM(valor_total)::numeric,2) AS faturamento
FROM vendas;

------------------------------------------------

-- Lucro Total

SELECT
ROUND(SUM(lucro)::numeric,2) AS lucro_total
FROM vendas;

------------------------------------------------

-- Ticket Médio

SELECT
ROUND(AVG(valor_total)::numeric,2) AS ticket_medio
FROM vendas;

------------------------------------------------

-- Desconto Médio

SELECT
ROUND(AVG(desconto)::numeric,2) AS desconto_medio
FROM vendas;

------------------------------------------------

-- Quantidade vendida

SELECT
SUM(quantidade) AS quantidade_total
FROM vendas;