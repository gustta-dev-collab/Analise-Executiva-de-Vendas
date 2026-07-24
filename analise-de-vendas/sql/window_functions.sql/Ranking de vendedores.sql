SELECT

vendedor,

SUM(valor_total) AS faturamento,

RANK() OVER(

ORDER BY SUM(valor_total) DESC

) AS ranking

FROM vendas

GROUP BY vendedor;