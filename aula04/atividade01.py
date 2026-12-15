import pandas as pd
from sqlalchemy import create_engine

host = 'localhost'
user = 'root'
password = ''
database = 'bd_aula14_out2026'

engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)

query1 = "SELECT * FROM materiais_construcao "

df_materiais = pd.read_sql(query1,engine)
print(df_materiais)