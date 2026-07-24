WITH faturamento_clientes AS (

SELECT

cliente,

SUM(valor_total) AS faturamento

FROM vendas

GROUP BY cliente

)

SELECT *

FROM faturamento_clientes

ORDER BY faturamento DESC

LIMIT 10;