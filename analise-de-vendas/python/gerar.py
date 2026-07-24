from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# ==========================================================
# .gitignore
# ==========================================================

gitignore = """# Python
__pycache__/
*.py[cod]
*.pyo

# Virtual Environment
venv/
.env/

# IDE
.idea/
.vscode/

# Windows
Thumbs.db
Desktop.ini

# Logs
*.log

# Banco de Dados
*.db
*.sqlite3

# Power BI
*.pbix.autosave

# Arquivos temporários
*.tmp
"""

(BASE_DIR / ".gitignore").write_text(gitignore, encoding="utf-8")

# ==========================================================
# requirements.txt
# ==========================================================

requirements = """pandas>=2.2.2
numpy>=2.2.0
matplotlib>=3.10.0
openpyxl>=3.1.5
sqlalchemy>=2.0.30
psycopg2-binary>=2.9.9
"""

(BASE_DIR / "requirements.txt").write_text(requirements, encoding="utf-8")

# ==========================================================
# README.md
# ==========================================================

readme = """# 📊 Dashboard de Vendas - GL Tech

## Sobre o Projeto

Dashboard executivo desenvolvido para análise de vendas utilizando Power BI.

---

## Tecnologias Utilizadas

- Python
- Pandas
- NumPy
- SQLAlchemy
- PostgreSQL
- Power BI
- Power Query
- DAX
- Excel
- Matplotlib
- PyCharm
- Git
- GitHub

---

## Fluxo do Projeto

Excel
↓
Python (Pandas)
↓
PostgreSQL
↓
Power BI
↓
Dashboard Executivo

---

## KPIs

- Faturamento Total
- Lucro Total
- Total de Vendas
- Ticket Médio

---

## Gráficos

- Evolução Mensal
- Top Produtos
- Ranking de Vendedores
- Faturamento por Categoria
- Faturamento por Estado

---

## Autor

Gustavo Lima
"""

(BASE_DIR / "README.md").write_text(readme, encoding="utf-8")

# ==========================================================
# DOCUMENTACAO.md
# ==========================================================

documentacao = """# Documentação Técnica

## Objetivo

Desenvolver um dashboard corporativo para análise das vendas da empresa fictícia GL Tech.

---

## Ferramentas Utilizadas

### IDE
- PyCharm

### Linguagem
- Python 3

### Banco de Dados
- PostgreSQL

### Bibliotecas

- pandas
- numpy
- sqlalchemy
- psycopg2
- matplotlib
- openpyxl

### Business Intelligence

- Power BI
- Power Query
- DAX

---

## Fluxo do Projeto

1. Importação da planilha Excel

2. Tratamento dos dados com Pandas

3. Armazenamento no PostgreSQL

4. Conexão do Power BI ao banco

5. Desenvolvimento do Dashboard

---

## Indicadores

- Faturamento
- Lucro
- Ticket Médio
- Quantidade de Vendas

---

## Visualizações

- Cartões
- Gráfico de Linha
- Rosca
- Barras
- Treemap
- Segmentações

---

## Versionamento

Git + GitHub
"""

(BASE_DIR / "DOCUMENTACAO.md").write_text(documentacao, encoding="utf-8")

print("=" * 50)
print("Projeto configurado com sucesso!")
print("=" * 50)
print("Arquivos criados:")
print("✔ .gitignore")
print("✔ requirements.txt")
print("✔ README.md")
print("✔ DOCUMENTACAO.md")