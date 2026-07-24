SELECT

id_venda,

cliente,

data,

ROW_NUMBER() OVER(

ORDER BY data

) AS numero

FROM vendas;