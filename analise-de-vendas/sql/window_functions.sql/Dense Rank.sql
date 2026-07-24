SELECT

produto,

SUM(valor_total) AS faturamento,

DENSE_RANK() OVER(

ORDER BY SUM(valor_total) DESC

) AS ranking

FROM vendas

GROUP BY produto;