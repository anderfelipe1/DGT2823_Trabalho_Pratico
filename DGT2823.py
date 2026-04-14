import pandas as pd
import matplotlib.pyplot as plt

# 1. Leitura do arquivo (CAMINHO COMPLETO)
df = pd.read_csv(
    r'C:\Users\ander\OneDrive\Documentos\Online_Retail.csv',
    encoding='latin1',
    sep=';'
)

print("=== Primeiras linhas ===")
print(df.head())

# 2. Informações gerais
print("\n=== Informações do dataset ===")
print(df.info())

print("\n=== Estatísticas ===")
print(df.describe())

# 3. Tratamento de dados

# Converter UnitPrice para numérico
df['UnitPrice'] = pd.to_numeric(df['UnitPrice'], errors='coerce')

# Remover valores nulos
df = df.dropna()

# Remover duplicados
df = df.drop_duplicates()

# Remover valores negativos (cancelamentos/devoluções)
df = df[df['Quantity'] > 0]

# Criar coluna de valor total
df['Total'] = df['Quantity'] * df['UnitPrice']

# 4. Análises

# País com mais vendas
pais_vendas = df.groupby('Country')['Total'].sum().sort_values(ascending=False)
print("\n=== Vendas por país ===")
print(pais_vendas.head(10))

# Produtos mais vendidos
produtos = df.groupby('Description')['Quantity'].sum().sort_values(ascending=False)
print("\n=== Produtos mais vendidos ===")
print(produtos.head(10))

# Clientes que mais compram
clientes = df.groupby('CustomerID')['Total'].sum().sort_values(ascending=False)
print("\n=== Top clientes ===")
print(clientes.head(10))

# 5. Visualização

plt.figure()
pais_vendas.head(10).plot(kind='bar')
plt.title('Top 10 países em vendas')
plt.xlabel('País')
plt.ylabel('Total de vendas')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()



