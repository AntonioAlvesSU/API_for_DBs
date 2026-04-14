"""
dsn="localhost:1521/XEPDB1" 
"""


import oracledb  
import os

# conexão
conn = oracledb.connect(
    user="system",
    password="Oracle123",
    dsn="localhost:1521/XEPDB1"
)

print("Conectado!")

# cursor
cursor = conn.cursor()

# consulta

cursor.execute("SELECT table_name FROM all_tables WHERE owner = 'SYSTEM'")

cursor.execute("SELECT table_name FROM user_tables")

cursor.execute("SELECT table_name FROM user_tables")

tables = cursor.fetchall()

print("Tabelas encontradas:")

for t in tables:
    print("-", t[0])

#for row in cursor:
    #print(row)

cursor.close()
conn.close()