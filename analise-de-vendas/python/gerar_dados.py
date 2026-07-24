import random
from pathlib import Path
from faker import Faker
import pandas as pd

fake = Faker("pt_BR")

BASE_DIR = Path(__file__).resolve().parent.parent
DADOS_DIR = BASE_DIR / "dados"

DADOS_DIR.mkdir(exist_ok=True)

ESTADOS = [
    "SP", "RJ", "MG", "PR", "SC",
    "RS", "BA", "GO", "PE", "CE"
]

CIDADES = {
    "SP": ["São Paulo", "Campinas", "Santos"],
    "RJ": ["Rio de Janeiro", "Niterói", "Petrópolis"],
    "MG": ["Belo Horizonte", "Uberlândia", "Contagem"],
    "PR": ["Curitiba", "Londrina", "Maringá"],
    "SC": ["Florianópolis", "Joinville", "Blumenau"],
    "RS": ["Porto Alegre", "Caxias do Sul", "Pelotas"],
    "BA": ["Salvador", "Feira de Santana"],
    "GO": ["Goiânia", "Anápolis"],
    "PE": ["Recife", "Olinda"],
    "CE": ["Fortaleza", "Juazeiro do Norte"]
}

PRODUTOS = {
    "Notebook": "Informática",
    "Mouse": "Informática",
    "Teclado": "Informática",
    "Monitor": "Informática",
    "Impressora": "Informática",
    "Smartphone": "Eletrônicos",
    "Tablet": "Eletrônicos",
    "Headset": "Acessórios",
    "Webcam": "Acessórios",
    "SSD": "Hardware",
    "HD Externo": "Hardware",
    "Memória RAM": "Hardware"
}

VENDEDORES = [
    "Carlos",
    "Mariana",
    "Fernanda",
    "Lucas",
    "João",
    "Ana",
    "Pedro",
    "Juliana"
]

FORMAS = [
    "Pix",
    "Cartão de Crédito",
    "Cartão de Débito",
    "Boleto"
]

CANAIS = [
    "Loja Física",
    "Site",
    "Marketplace"
]

STATUS = [
    "Concluída",
    "Concluída",
    "Concluída",
    "Concluída",
    "Cancelada"
]

dados = []

for i in range(1, 5001):

    estado = random.choice(ESTADOS)
    cidade = random.choice(CIDADES[estado])

    produto = random.choice(list(PRODUTOS.keys()))
    categoria = PRODUTOS[produto]

    quantidade = random.randint(1,8)

    valor_unitario = round(random.uniform(50,8000),2)

    desconto = round(random.uniform(0,0.20),2)

    valor_total = round(
        quantidade*valor_unitario*(1-desconto),2
    )

    custo = round(valor_total*random.uniform(0.50,0.80),2)

    lucro = round(valor_total-custo,2)

    dados.append([
        i,
        fake.date_between("-2y","today"),
        fake.name(),
        estado,
        cidade,
        random.choice(VENDEDORES),
        categoria,
        produto,
        quantidade,
        valor_unitario,
        desconto,
        valor_total,
        custo,
        lucro,
        random.choice(FORMAS),
        random.choice(CANAIS),
        random.choice(STATUS)
    ])

colunas = [
    "id_venda",
    "data",
    "cliente",
    "estado",
    "cidade",
    "vendedor",
    "categoria",
    "produto",
    "quantidade",
    "valor_unitario",
    "desconto",
    "valor_total",
    "custo",
    "lucro",
    "forma_pagamento",
    "canal_venda",
    "status"
]

df = pd.DataFrame(dados, columns=colunas)

arquivo = DADOS_DIR / "vendas.csv"

df.to_csv(
    arquivo,
    sep=";",
    index=False,
    encoding="utf-8-sig"
)

print("="*60)
print("BASE GERADA COM SUCESSO")
print("="*60)
print(df.head())
print()
print("Registros:", len(df))
print("Arquivo:", arquivo)