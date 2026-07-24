-- Total de registros
SELECT COUNT(*) AS total_vendas
FROM vendas;

------------------------------------------------

-- Visualizar os primeiros registros

SELECT *
FROM vendas
LIMIT 10;

------------------------------------------------

-- Vendas concluídas

SELECT *
FROM vendas
WHERE status = 'Concluída';

------------------------------------------------

-- Vendas canceladas

SELECT *
FROM vendas
WHERE status = 'Cancelada';

------------------------------------------------

-- Produtos distintos

SELECT DISTINCT produto
FROM vendas;

------------------------------------------------

-- Estados distintos

SELECT DISTINCT estado
FROM vendas;