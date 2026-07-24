import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine
from urllib.parse import quote_plus


USUARIO = "postgres"
SENHA = quote_plus("Gustavo@12")
HOST = "localhost"
PORTA = "5432"
BANCO = "dashboard_vendas"



BASE_DIR = Path(__file__).resolve().parent.parent

ARQUIVO = BASE_DIR / "dados" / "vendas_tratadas.csv"



df = pd.read_csv(
    ARQUIVO,
    sep=";",
    encoding="utf-8-sig"
)



engine = create_engine(
    f"postgresql+psycopg2://{USUARIO}:{SENHA}@{HOST}:{PORTA}/{BANCO}"
)


df.to_sql(
    "vendas",
    engine,
    if_exists="replace",
    index=False
)

print("=" * 60)
print("IMPORTAÇÃO FINALIZADA")
print("=" * 60)
print(f"Total de registros: {len(df)}")
print("Tabela criada: vendas")