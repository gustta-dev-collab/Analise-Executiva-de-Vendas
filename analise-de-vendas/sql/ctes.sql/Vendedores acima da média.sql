WITH media_vendas AS (

SELECT AVG(valor_total) AS media

FROM vendas

)

SELECT

vendedor,

ROUND(AVG(valor_total)::numeric,2) AS media_vendedor

FROM vendas

GROUP BY vendedor

HAVING AVG(valor_total) >

(SELECT media FROM media_vendas);