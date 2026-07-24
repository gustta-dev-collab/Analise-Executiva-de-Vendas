WITH produtos AS (

SELECT

produto,

SUM(quantidade) AS quantidade

FROM vendas

GROUP BY produto

)

SELECT *

FROM produtos

ORDER BY quantidade DESC;