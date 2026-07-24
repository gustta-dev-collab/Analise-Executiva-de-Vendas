from openpyxl import Workbook
import matplotlib.pyplot as plt
import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus
from pathlib import Path


USUARIO = "postgres"
SENHA = quote_plus("Gustavo@12")
HOST = "localhost"
PORTA = "5432"
BANCO = "dashboard_vendas"


BASE_DIR = Path(__file__).resolve().parent.parent

RELATORIOS_DIR = BASE_DIR / "relatorios"
GRAFICOS_DIR = RELATORIOS_DIR / "graficos"

RELATORIOS_DIR.mkdir(exist_ok=True)
GRAFICOS_DIR.mkdir(exist_ok=True)


engine = create_engine(
    f"postgresql+psycopg2://{USUARIO}:{SENHA}@{HOST}:{PORTA}/{BANCO}"
)


df = pd.read_sql("SELECT * FROM vendas", engine)

print("=" * 60)
print("DADOS CARREGADOS")
print("=" * 60)

print(df.head())


total_vendas = len(df)

faturamento = df["valor_total"].sum()

lucro = df["lucro"].sum()

ticket_medio = df["valor_total"].mean()

desconto_medio = df["desconto"].mean()

quantidade = df["quantidade"].sum()

print()

print(f"Total de vendas: {total_vendas}")

print(f"Faturamento: R$ {faturamento:,.2f}")

print(f"Lucro: R$ {lucro:,.2f}")

print(f"Ticket Médio: R$ {ticket_medio:,.2f}")

print(f"Desconto Médio: {desconto_medio:.2%}")

print(f"Itens vendidos: {quantidade}")


print("=" * 60)
print("GERANDO GRÁFICOS")
print("=" * 60)


estado = (
    df.groupby("estado")["valor_total"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))
estado.plot(kind="bar")
plt.title("Faturamento por Estado")
plt.xlabel("Estado")
plt.ylabel("Faturamento (R$)")
plt.tight_layout()

plt.savefig(GRAFICOS_DIR / "01_faturamento_estado.png")
plt.close()


produtos = (
    df.groupby("produto")["valor_total"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))
produtos.plot(kind="bar")
plt.title("Top 10 Produtos")
plt.xlabel("Produto")
plt.ylabel("Faturamento")
plt.tight_layout()

plt.savefig(GRAFICOS_DIR / "02_top_produtos.png")
plt.close()


vendedores = (
    df.groupby("vendedor")["valor_total"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))
vendedores.plot(kind="bar")
plt.title("Ranking de Vendedores")
plt.xlabel("Vendedor")
plt.ylabel("Faturamento")
plt.tight_layout()

plt.savefig(GRAFICOS_DIR / "03_vendedores.png")
plt.close()


formas = df["forma_pagamento"].value_counts()

plt.figure(figsize=(8, 8))
formas.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.ylabel("")
plt.title("Forma de Pagamento")

plt.tight_layout()

plt.savefig(GRAFICOS_DIR / "04_forma_pagamento.png")
plt.close()


df["data"] = pd.to_datetime(df["data"])

mensal = (
    df.groupby(df["data"].dt.to_period("M"))["valor_total"]
    .sum()
)

mensal.index = mensal.index.astype(str)

plt.figure(figsize=(12, 6))
mensal.plot(marker="o")

plt.title("Evolução Mensal das Vendas")
plt.xlabel("Mês")
plt.ylabel("Faturamento")

plt.grid()

plt.tight_layout()

plt.savefig(GRAFICOS_DIR / "05_evolucao_mensal.png")
plt.close()

print("Gráficos gerados com sucesso!")


EXCEL_DIR = RELATORIOS_DIR / "excel"
EXCEL_DIR.mkdir(exist_ok=True)

arquivo_excel = EXCEL_DIR / "relatorio_vendas.xlsx"

wb = Workbook()


ws = wb.active
ws.title = "KPIs"

ws.append(["Indicador", "Valor"])

ws.append(["Total de Vendas", total_vendas])
ws.append(["Faturamento Total", faturamento])
ws.append(["Lucro Total", lucro])
ws.append(["Ticket Médio", ticket_medio])
ws.append(["Desconto Médio", desconto_medio])
ws.append(["Quantidade Vendida", quantidade])


estado_df = (
    df.groupby("estado")[["valor_total", "lucro"]]
      .sum()
      .sort_values("valor_total", ascending=False)
      .reset_index()
)

aba = wb.create_sheet("Estados")

aba.append(list(estado_df.columns))

for linha in estado_df.itertuples(index=False):
    aba.append(list(linha))


produto_df = (
    df.groupby("produto")[["quantidade", "valor_total", "lucro"]]
      .sum()
      .sort_values("valor_total", ascending=False)
      .reset_index()
)

aba = wb.create_sheet("Produtos")

aba.append(list(produto_df.columns))

for linha in produto_df.itertuples(index=False):
    aba.append(list(linha))


vendedor_df = (
    df.groupby("vendedor")[["valor_total", "lucro"]]
      .sum()
      .sort_values("valor_total", ascending=False)
      .reset_index()
)

aba = wb.create_sheet("Vendedores")

aba.append(list(vendedor_df.columns))

for linha in vendedor_df.itertuples(index=False):
    aba.append(list(linha))


mensal_df = (
    df.groupby(df["data"].dt.to_period("M"))["valor_total"]
      .sum()
      .reset_index()
)

mensal_df["data"] = mensal_df["data"].astype(str)

aba = wb.create_sheet("Mensal")

aba.append(list(mensal_df.columns))

for linha in mensal_df.itertuples(index=False):
    aba.append(list(linha))


wb.save(arquivo_excel)

print("=" * 60)
print("RELATÓRIO EXCEL GERADO")
print(arquivo_excel)
print("=" * 60)


TEXTO_DIR = RELATORIOS_DIR / "texto"
TEXTO_DIR.mkdir(exist_ok=True)

arquivo_txt = TEXTO_DIR / "resumo.txt"

# Melhores indicadores
melhor_estado = (
    df.groupby("estado")["valor_total"]
    .sum()
    .sort_values(ascending=False)
)

melhor_vendedor = (
    df.groupby("vendedor")["valor_total"]
    .sum()
    .sort_values(ascending=False)
)

produto_mais_vendido = (
    df.groupby("produto")["quantidade"]
    .sum()
    .sort_values(ascending=False)
)

forma_pagamento = df["forma_pagamento"].value_counts()

canal_venda = df["canal_venda"].value_counts()

status = df["status"].value_counts()

with open(arquivo_txt, "w", encoding="utf-8") as f:

    f.write("="*70 + "\n")
    f.write("RELATÓRIO EXECUTIVO DE VENDAS\n")
    f.write("="*70 + "\n\n")

    f.write("INDICADORES GERAIS\n")
    f.write("-"*70 + "\n")

    f.write(f"Total de vendas.............: {total_vendas}\n")
    f.write(f"Quantidade vendida..........: {quantidade}\n")
    f.write(f"Faturamento total...........: R$ {faturamento:,.2f}\n")
    f.write(f"Lucro total.................: R$ {lucro:,.2f}\n")
    f.write(f"Ticket médio................: R$ {ticket_medio:,.2f}\n")
    f.write(f"Desconto médio..............: {desconto_medio:.2%}\n")

    f.write("\n")
    f.write("MELHORES RESULTADOS\n")
    f.write("-"*70 + "\n")

    f.write(
        f"Estado com maior faturamento: {melhor_estado.idxmax()} (R$ {melhor_estado.max():,.2f})\n")
    f.write(
        f"Melhor vendedor............: {melhor_vendedor.idxmax()} (R$ {melhor_vendedor.max():,.2f})\n")
    f.write(
        f"Produto mais vendido.......: {produto_mais_vendido.idxmax()} ({produto_mais_vendido.max()} unidades)\n")
    f.write(
        f"Forma de pagamento líder...: {forma_pagamento.idxmax()} ({forma_pagamento.max()} vendas)\n")
    f.write(
        f"Canal de venda líder.......: {canal_venda.idxmax()} ({canal_venda.max()} vendas)\n")

    f.write("\n")
    f.write("STATUS DAS VENDAS\n")
    f.write("-"*70 + "\n")

    for s, qtd in status.items():
        f.write(f"{s}: {qtd}\n")

    f.write("\n")
    f.write("="*70 + "\n")
    f.write("Relatório gerado automaticamente pelo Python.\n")
    f.write("="*70 + "\n")

print("=" * 60)
print("RESUMO TXT GERADO")
print(arquivo_txt)
print("=" * 60)
