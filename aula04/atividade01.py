import pandas as pd
from sqlalchemy import create_engine

host = 'localhost'
user = 'root'
password = ''
database = 'bd_aula14_out2026'

engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)


# ATIVIDADE 1
# MOSTRAR TODOS OS REGISTROS DA TABELA materiais_construcao

query1 = "SELECT * FROM materiais_construcao "

df_materiais = pd.read_sql(query1, engine)
print(f'\nAtividade 01 - Todos os Registros da Tabela \n{df_materiais}')

# ATIVIDADE 2 
# MOSTRAR APENAS OS NOMES DOS PRODUTOS E PREÇOS

query2 = """
SELECT produto, preco
FROM materiais_construcao
"""

df_materiais = pd.read_sql(query2, engine)
print(f'\nAtividade 02 - Apenas os nomes dos produtos e preços \n{df_materiais}')

#ATIVIDADE 3 
#MOSTRAR APENAS OS PRODUTOS DA CATEGORIA CIMENTO

query3 = """
SELECT * FROM materiais_construcao
where categoria = "cimento"
"""

df_materiais = pd.read_sql(query3, engine)
print(f'\nAtividade 03 - Apenas produtos da categoria cimento \n{df_materiais}')

#ATIVIDADE 4
#MOSTRAR OS PRODUTOS COM PREÇO ACIMA DE 200
query4 = """
SELECT * FROM materiais_construcao
where preco > 200
"""

df_materiais = pd.read_sql(query4, engine)
print(f'\nAtividade 04 - Produtos com preço acima de 200 \n{df_materiais}')

#ATIVIDADE 5 
#MOSTRAR OS PRODUTOS COM QUANTIDADE VENDIDA ACIMA DE 3000 E DA CATEGORIA CIMENTO
query5 = """
SELECT * FROM materiais_construcao
where quantidade_vendida > 3000 AND categoria = "cimento"
"""

df_materiais = pd.read_sql(query5, engine)
print(f'\nAtividade 05 - Produtos com quantidade vendida acima de 3000 \n{df_materiais}')

#ATIVIDADE 6
#MOSTRAR OS PRODUTOS DO FORNECEDOR LOCAL OU VOTORAN
query6 = """
SELECT * FROM materiais_construcao
where fornecedor = "local" OR fornecedor = "votoran"
"""

df_materiais = pd.read_sql(query6, engine)
print(f'\nAtividade 06 - Produtos do fornecedor Local ou Votoran \n{df_materiais}')