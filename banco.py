import sqlite3

conexao = sqlite3.connect("mini_erp.db")
cursor = conexao.cursor()

cursor.execute("PRAGMA  foreign_keys = ON;")

cursor.execute("""

CREATE TABLE cliente(
id_cliente INTEGER  PRIMARY KEY AUTOINCREMENT ,
nome TEXT,
email TEXT, 
telefone TEXT, 
empresa TEXT
);
"""
)
cursor.execute(
"""
CREATE TABLE produto(
id_produto INTEGER PRIMARY KEY AUTOINCREMENT , 
nome TEXT,
versao TEXT
);
"""
)
cursor.execute(
"""
CREATE TABLE chamado( 
id_chamado INTEGER PRIMARY KEY AUTOINCREMENT, 
id_cliente INTEGER REFERENCES cliente(id_cliente) ,
id_produto INTEGER REFERENCES produto(id_produto) ,
titulo TEXT, 
descricao TEXT, 
status TEXT,
prioridade TEXT,
data_abertura TEXT
);
""")

conexao.commit()
conexao.close()
print("Banco Criado!")

