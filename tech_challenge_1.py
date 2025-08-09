# importar bibliotecas

# manipulacao de dados
import pandas as pd
import numpy as np

# visualização de dados
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# leitura do CSV
df_Comercializacao = pd.read_csv('Comercializacao.csv', sep=';')
df_Exportacao = pd.read_csv('Exportacao.csv', sep=';')
df_Importacao = pd.read_csv('Importacao.csv', sep=';')
df_Processamento = pd.read_csv('Processamento.csv', sep=';')
df_Producao = pd.read_csv('Producao.csv', sep=';')

"""# Comercialização"""

# transforma as varias colunas de ano em uma nova coluna
df_Comercializacao_melted = df_Comercializacao.melt(
    id_vars=['id', 'control', 'Produto'],  # Colunas para manter
    var_name='Ano',  # Coluna dos anos pivoteadaa
    value_name='Valor'  # Nova coluna dos valores
)

df_Comercializacao_melted.head()

df_Comercializacao_melted.info()

# retorna os valores nulos de df_Comercializacao_melted
df_Comercializacao_melted.isnull().sum()

# retorna as linhas de df_Comercializacao_melted com campos nulos
df_Comercializacao_melted[df_Comercializacao_melted.isnull().any(axis=1)]

# substituindo os nulos por "OUTROS PRODUTOS COMERCIALIZADOS"
df_Comercializacao_melted['control'].fillna('OUTROS PRODUTOS COMERCIALIZADOS', inplace=True)

df_Comercializacao_melted.info()

df_Comercializacao_melted.isnull().sum()

# transformando o control do id = 2 , 3 e 4 em VINHO DE MESA
df_Comercializacao_melted.loc[df_Comercializacao_melted['id'].isin([2, 3, 4]), 'control'] = 'VINHO DE MESA'

# transformando o control do id = 6 , 7 e 8 em VINHO FINO DE MESA
df_Comercializacao_melted.loc[df_Comercializacao_melted['id'].isin([6, 7, 8]), 'control'] = 'VINHO FINO DE MESA'

# transformando o control do id = 12 , 13 e 14 em VINHO ESPECIAL
df_Comercializacao_melted.loc[df_Comercializacao_melted['id'].isin([12, 13, 14]), 'control'] = 'VINHO ESPECIAL'

# transformando o control do id = 16 , 17 e 18 em ESPUMANTES
df_Comercializacao_melted.loc[df_Comercializacao_melted['id'].isin([16, 17, 18]), 'control'] = 'ESPUMANTES'

# transformando o control do id DE 20 A 24 em SUCO DE UVAS
df_Comercializacao_melted.loc[df_Comercializacao_melted['id'].isin(range(20, 25)), 'control'] = 'SUCO DE UVAS'

# transformando o control do id = 27 a 62 em OUTROS PRODUTOS COMERCIALIZADOS
df_Comercializacao_melted.loc[df_Comercializacao_melted['id'].isin(range(27, 63)), 'control'] = 'OUTROS PRODUTOS COMERCIALIZADOS'

# removendo o ID 1 , 5 , 11 , 15 , 19 e 26
df_Comercializacao_melted = df_Comercializacao_melted[~df_Comercializacao_melted['id'].isin([1, 5, 11, 15, 19, 26])]

# transformando o produto do id 2 em "Tinto Mesa", 3 em "Rosado Mesa", o 4 em "Branco Mesa", 6 em "Tinto Fino", 7 em "Rosado Fino", o 8 em "Branco Fino"
df_Comercializacao_melted.loc[df_Comercializacao_melted['id'] == 2, 'Produto'] = 'Tinto Mesa'
df_Comercializacao_melted.loc[df_Comercializacao_melted['id'] == 3, 'Produto'] = 'Rosado Mesa'
df_Comercializacao_melted.loc[df_Comercializacao_melted['id'] == 4, 'Produto'] = 'Branco Mesa'
df_Comercializacao_melted.loc[df_Comercializacao_melted['id'] == 6, 'Produto'] = 'Tinto Fino'
df_Comercializacao_melted.loc[df_Comercializacao_melted['id'] == 7, 'Produto'] = 'Rosado Fino'
df_Comercializacao_melted.loc[df_Comercializacao_melted['id'] == 8, 'Produto'] = 'Branco Fino'

df_Comercializacao_melted

"""# Produção"""

# transforma as varias colunas de ano em uma nova coluna
df_Producao_melted = df_Producao.melt(
    id_vars=['id', 'control', 'produto'],  # Colunas que seão mantidas
    var_name='Ano',  # Nova coluna dos anos
    value_name='Valor'  # Nova coluna dos valores
)

df_Producao_melted.info()

df_Producao_melted.isnull().sum()

# transformando o control do id = 2 , 3 e 4 em VINHO DE MESA
df_Producao_melted.loc[df_Producao_melted['id'].isin([2, 3, 4]), 'control'] = 'VINHO DE MESA'

# transformando o control do id de 5 a 8 em VINHO FINO DE MESA
df_Producao_melted.loc[df_Producao_melted['id'].isin(range(5, 9)), 'control'] = 'VINHO FINO DE MESA'

# transformando o control do id de 9 a 14 em SUCO DE UVAS
df_Producao_melted.loc[df_Producao_melted['id'].isin(range(9, 15)), 'control'] = 'SUCO DE UVAS'

# transformando o control do id de 16 a 51 em DERIVADOS
df_Producao_melted.loc[df_Producao_melted['id'].isin(range(16, 52)), 'control'] = 'DERIVADOS'

# converte o produto VINHO FINO DE MESA (VINIFERA) em VINHO FINO DE MESA
df_Producao_melted.loc[df_Producao_melted['produto'] == 'VINHO FINO DE MESA (VINIFERA)', 'produto'] = 'VINHO FINO DE MESA'

# removendo as linhas com ID igual a 1 , 5 , 9 , 15
df_Producao_melted = df_Producao_melted[~df_Producao_melted['id'].isin([1, 5, 9, 15])]

# transformando o produto do id 2 em "Tinto Mesa", 3 em "Branco Mesa", o 4 em "Rosado Mesa", 6 em "Tinto Fino", 7 em "Branco Fino", o 8 em "Rosado Fino"
df_Producao_melted.loc[df_Producao_melted['id'] == 2, 'produto'] = 'Tinto Mesa'
df_Producao_melted.loc[df_Producao_melted['id'] == 3, 'produto'] = 'Branco Mesa'
df_Producao_melted.loc[df_Producao_melted['id'] == 4, 'produto'] = 'Rosado Mesa'
df_Producao_melted.loc[df_Producao_melted['id'] == 6, 'produto'] = 'Tinto Fino'
df_Producao_melted.loc[df_Producao_melted['id'] == 7, 'produto'] = 'Branco Fino'
df_Producao_melted.loc[df_Producao_melted['id'] == 8, 'produto'] = 'Rosado Fino'

df_Producao_melted

"""# Exportação"""

# lista de colunas de quantidade (colunas com apenas ano)
colunas_quantidade = [col for col in df_Exportacao.columns if col not in ['Id', 'País'] and not col.endswith('.1')]

# lista de colunas de valor (colunas com .1 no nome)
colunas_valor = [col for col in df_Exportacao.columns if col.endswith('.1')]

# melt das quantidades
df_qtd = df_Exportacao.melt(
    id_vars=['Id', 'País'],
    value_vars=colunas_quantidade,
    var_name='Ano',
    value_name='Quantidade (Kg)'
)

# melt dos valores
df_val = df_Exportacao.melt(
    id_vars=['Id', 'País'],
    value_vars=colunas_valor,
    var_name='Ano',
    value_name='Valor (US$)'
)

# corrigir os anos da parte de valores (remover o '.1')
df_val['Ano'] = df_val['Ano'].str.replace('.1', '', regex=False)

df_Exportacao_melted = pd.merge(df_qtd, df_val, on=['Id', 'País', 'Ano'])

df_Exportacao_melted

df_Exportacao_melted.info()

df_Exportacao_melted.isnull().sum()

"""# Importação"""

# Lista de colunas de quantidade (colunas com apenas ano)
colunas_quantidade = [col for col in df_Importacao.columns if col not in ['Id', 'País'] and not col.endswith('.1')]

# Lista de colunas de valor (colunas com .1 no nome)
colunas_valor = [col for col in df_Importacao.columns if col.endswith('.1')]

# Melt das quantidades
df_qtd = df_Importacao.melt(
    id_vars=['Id', 'País'],
    value_vars=colunas_quantidade,
    var_name='Ano',
    value_name='Quantidade (Kg)'
)

# Melt dos valores
df_val = df_Importacao.melt(
    id_vars=['Id', 'País'],
    value_vars=colunas_valor,
    var_name='Ano',
    value_name='Valor (US$)'
)

# Corrigir os anos da parte de valores (remover o '.1')
df_val['Ano'] = df_val['Ano'].str.replace('.1', '', regex=False)

df_Importacao_melted = pd.merge(df_qtd, df_val, on=['Id', 'País', 'Ano'])

df_Importacao_melted.isnull().sum()

# retorna as linhas de df_Importacao_melted com campos nulos
df_Importacao_melted[df_Importacao_melted.isnull().any(axis=1)]

# substituindo o nulo em Valor (US$) por 0
df_Importacao_melted['Valor (US$)'].fillna(0, inplace=True)

df_Importacao_melted.info()

"""# Processamento"""

# melt de df_Processamento
df_Processamento_melted = df_Processamento.melt(
    id_vars=['id', 'control', 'cultivar'],  # colunas mantidas
    var_name='Ano',  # nova coluna dos anos
    value_name='Valor'  # nova coluna dos valores
)

df_Processamento_melted.head()

df_Processamento_melted.info()

df_Processamento_melted.isnull().sum()

# retorna as linhas de df_Processamento_melted com campos nulos
df_Processamento_melted[df_Processamento_melted.isnull().any(axis=1)]

# substituindo o nulo em Valor por 0
df_Processamento_melted['Valor'].fillna(0, inplace=True)

df_Processamento_melted.info()

# transformando o control do id = 2 A 73 em TINTAS
df_Processamento_melted.loc[df_Processamento_melted['id'].isin(range(2, 74)), 'control'] = 'TINTAS'

# transformando o control do id = 75 A 139 em BRANCASEROSADAS
df_Processamento_melted.loc[df_Processamento_melted['id'].isin(range(75, 140)), 'control'] = 'BRANCASEROSADAS'

# Exibindo as linhas em que Valor não é numerico
df_Processamento_melted[pd.to_numeric(df_Processamento_melted['Valor'], errors='coerce').isna()]

# convertendo os valores de nd para 0
df_Processamento_melted.loc[df_Processamento_melted['Valor'] == 'nd', 'Valor'] = 0

# convertendo os valores de * para 0
df_Processamento_melted.loc[df_Processamento_melted['Valor'] == '*', 'Valor'] = 0

# convertendos os separadores de virgula para ponto
df_Processamento_melted['Valor'] = df_Processamento_melted['Valor'].str.replace(',', '.')

# convertendo os valores nulos em 0
df_Processamento_melted['Valor'] = df_Processamento_melted['Valor'].fillna(0)

# convertendo Ano para int64 e Valor para float
df_Processamento_melted['Ano'] = df_Processamento_melted['Ano'].astype(int)
df_Processamento_melted['Valor'] = df_Processamento_melted['Valor'].astype(float)

# removendo o id 1 e 74
df_Processamento_melted = df_Processamento_melted[~df_Processamento_melted['id'].isin([1, 74])]

df_Processamento_melted

df_Processamento_melted.info()

# transforma ano em int para todos os dataframes
df_Comercializacao_melted['Ano'] = df_Comercializacao_melted['Ano'].astype(int)
df_Exportacao_melted['Ano'] = df_Exportacao_melted['Ano'].astype(int)
df_Importacao_melted['Ano'] = df_Importacao_melted['Ano'].astype(int)
df_Processamento_melted['Ano'] = df_Processamento_melted['Ano'].astype(int)
df_Producao_melted['Ano'] = df_Producao_melted['Ano'].astype(int)

# Filtrar todas as bases para os ultimos 15 anos
df_Comercializacao_melted = df_Comercializacao_melted[df_Comercializacao_melted['Ano'].isin(range(2008, 2024))]
df_Exportacao_melted = df_Exportacao_melted[df_Exportacao_melted['Ano'].isin(range(2008, 2024))]
df_Importacao_melted = df_Importacao_melted[df_Importacao_melted['Ano'].isin(range(2008, 2024))]
df_Processamento_melted = df_Processamento_melted[df_Processamento_melted['Ano'].isin(range(2008, 2024))]
df_Producao_melted = df_Producao_melted[df_Producao_melted['Ano'].isin(range(2008, 2024))]

"""# Exportando"""

# Exportando todos os dataframes
df_Comercializacao_melted.to_csv('df_Comercializacao_melted.csv', index=False)
df_Exportacao_melted.to_csv('df_Exportacao_melted.csv', index=False)
df_Importacao_melted.to_csv('df_Importacao_melted.csv', index=False)
df_Processamento_melted.to_csv('df_Processamento_melted.csv', index=False)
df_Producao_melted.to_csv('df_Producao_melted.csv', index=False)