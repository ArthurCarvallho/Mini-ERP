import sqlite3

conexao = sqlite3.connect("mini_erp.db")
cursor = conexao.cursor()
cursor.execute("PRAGMA  foreign_keys = ON;")


cursor.execute("""
INSERT INTO cliente(nome, email, telefone, empresa)
VALUES(
'Arthur',
'arthur@gmail.com',
'3499999999',
'corporativa'
);
""")

cursor.execute("""
INSERT INTO produto(nome, versao)
VALUES(
'shop',
'18.2'
);
""")

cursor.execute("""
INSERT INTO chamado(id_cliente,id_produto, titulo, descricao, status, prioridade, data_abertura)
VALUES(
1,
1,
'Problema de login',
'Não consigo acessar a pagina da minha loja',
'PENDENTE',
'ALTA',
'2026/12/07'
);
""")

conexao.commit()
conexao.close()

print("Dados inseridos com Sucesso!")