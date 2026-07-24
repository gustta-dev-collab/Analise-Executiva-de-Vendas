WITH lucro_categoria AS (

SELECT

categoria,

SUM(lucro) AS lucro

FROM vendas

GROUP BY categoria

)

SELECT *

FROM lucro_categoria

ORDER BY lucro DESC;