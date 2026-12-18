import sqlite3

conexao = sqlite3.connect("mini_erp.db")
cursor = conexao.cursor()

cursor.execute("""
SELECT chamado.titulo, cliente.nome, produto.nome 
FROM chamado
JOIN cliente ON chamado.id_cliente = cliente.id_cliente
JOIN produto ON chamado.id_produto = produto.id_produto;

""")

for linha in cursor.fetchall():
    print(linha)


cursor.execute("""
SELECT chamado.titulo, cliente.nome, chamado.status
FROM chamado
JOIN cliente ON chamado.id_cliente = cliente.id_cliente
WHERE chamado.status = 'PENDENTE'
;
""")

for linha in cursor.fetchall():
    print(linha)

cursor.execute("""
SELECT titulo, prioridade
FROM chamado
WHERE prioridade = 'ALTA';

""")

for linha in cursor.fetchall():
    print(linha)

cursor.execute("""
UPDATE chamado
SET status = 'EM ANDAMENTO'
WHERE id_chamado = 1;
""")

conexao.commit()

cursor.execute("""
select *
FROM chamado
WHERE status = 'EM ANDAMENTO'
;
""")

for linha in cursor.fetchall():
    print(linha)
    

cursor.execute("""
SELECT id_chamado, status 
FROM chamado;

""")
for linha in cursor.fetchall():
    print(linha)
    

cursor.execute("""
DELETE FROM chamado WHERE id_chamado = 2;
""")
conexao.commit()

cursor.execute("""
select id_chamado, status from chamado;
""")
for linha in cursor.fetchall():
    print(linha)

cursor.execute(""" 
SELECT status, count(*) from chamado group by status;
""")

for linha in cursor.fetchall():
    print(linha)
conexao.close()