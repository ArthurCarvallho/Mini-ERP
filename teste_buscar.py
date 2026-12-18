import sqlite3

conexao = sqlite3.connect("mini_erp.db")
cursor = conexao.cursor()

cursor.execute("PRAGMA foreign_keys= ON;")

cursor.execute("""
SELECT nome from cliente;

""")

for linha in cursor.fetchall():
    print(linha)

    
conexao.commit()
conexao.close()