import pandas as pd
from pathlib import Path



BASE_DIR = Path(__file__).resolve().parent.parent

DADOS_DIR = BASE_DIR / "dados"

ARQUIVO_ENTRADA = DADOS_DIR / "vendas.csv"
ARQUIVO_SAIDA = DADOS_DIR / "vendas_tratadas.csv"



df = pd.read_csv(
    ARQUIVO_ENTRADA,
    sep=";",
    encoding="utf-8-sig"
)

print("=" * 60)
print("INICIANDO LIMPEZA DOS DADOS")
print("=" * 60)



duplicados = df.duplicated().sum()

df.drop_duplicates(inplace=True)

print(f"Duplicados removidos: {duplicados}")



print("\nValores nulos encontrados:")

print(df.isnull().sum())



df["data"] = pd.to_datetime(df["data"])

colunas_numericas = [
    "valor_unitario",
    "desconto",
    "valor_total",
    "custo",
    "lucro"
]

for coluna in colunas_numericas:
    df[coluna] = pd.to_numeric(df[coluna])


df["cliente"] = df["cliente"].str.title().str.strip()

df["cidade"] = df["cidade"].str.title().str.strip()

df["produto"] = df["produto"].str.title().str.strip()

df["categoria"] = df["categoria"].str.title().str.strip()

df["estado"] = df["estado"].str.upper()



df.to_csv(
    ARQUIVO_SAIDA,
    sep=";",
    index=False,
    encoding="utf-8-sig"
)

print("\nArquivo tratado criado com sucesso!")

print(f"\nTotal de registros: {len(df)}")

print(f"Arquivo salvo em:\n{ARQUIVO_SAIDA}")

print("=" * 60)