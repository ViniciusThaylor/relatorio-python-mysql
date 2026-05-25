import mysql.connector
import csv

# 1. Conecta no banco
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456789",
    database="meu_sistema"
)

# 2. Faz a consulta SQL
cursor = conn.cursor()
cursor.execute("""
    SELECT clientes.nome, produtos.descricao, pedidos.quantidade, pedidos.status, pedidos.data_pedido
    FROM pedidos
    JOIN clientes ON pedidos.cliente_id = clientes.id
    JOIN produtos ON pedidos.produto_id = produtos.id
""")

# 3. Exporta para CSV
with open("relatorio.csv", "w", newline="", encoding="utf-8") as arquivo:
    writer = csv.writer(arquivo)
    writer.writerow(["Cliente", "Produto", "Quantidade", "Status", "Data"])
    writer.writerows(cursor.fetchall())

conn.close()
print("Arquivo relatorio.csv gerado com sucesso!")