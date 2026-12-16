import pandas as pd
from sqlalchemy import create_engine

host = 'localhost'
user = 'root'
password = ''
database = 'bd_aula14_out2026'

engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)

# # VERIFICAR AS TABELAS EXISTENTES
# query = "SHOW TABLES"

# df_tabelas = pd.read_sql(query, engine)

# print("TABELAS EXISTENTES NO BANCO:")
# print(df_tabelas)

#TESTE
query = "SELECT * FROM planilha_moveis"

df_moveis = pd.read_sql(query, engine)
print(f'\nTeste \n{df_moveis}')

#Obtendo os quartis

#Quais produtos obtiveram as menores vendas e até que ponto eles se concentram


#Valor que representa o padrão central das vendas
#A partir de que faixa estão os produtos com maior representatividade financeira