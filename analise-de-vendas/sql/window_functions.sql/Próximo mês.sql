SELECT

DATE_TRUNC('month', data::date) AS mes,

SUM(valor_total) AS faturamento,

LEAD(SUM(valor_total))

OVER(

ORDER BY DATE_TRUNC('month', data::date)

) AS proximo_mes

FROM vendas

GROUP BY DATE_TRUNC('month', data::date)

ORDER BY mes;