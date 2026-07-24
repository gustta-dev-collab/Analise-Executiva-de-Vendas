WITH receita_estado AS (

SELECT

estado,

SUM(valor_total) AS faturamento

FROM vendas

GROUP BY estado

)

SELECT *

FROM receita_estado

ORDER BY faturamento DESC;