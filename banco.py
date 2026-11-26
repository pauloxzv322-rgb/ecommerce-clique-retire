import mysql.connector
import pandas as pd

def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="app_loja",
        password="App@Loja2026",
        database="loja_retirada"
    )

def cadastrar_produto(nome, categoria, preco):
    conexao = conectar()
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "INSERT INTO produtos (nome, categoria, preco) VALUES (%s, %s, %s)",
            (nome, categoria, preco)
        )
        conexao.commit()
    finally:
        if "cursor" in locals():
            cursor.close()
        if "conexao" in locals():
            conexao.close()

def listar_produtos():
    conexao = conectar()
    try:
        return pd.read_sql("SELECT * FROM produtos", conexao)
    finally:
        conexao.close()

def fazer_pedido(cliente_nome, produto_nome, quantidade, valor_total):
    conexao = conectar()
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "INSERT INTO pedidos (cliente_nome, produto_nome, quantidade, valor_total) VALUES (%s, %s, %s, %s)",
            (cliente_nome, produto_nome, quantidade, valor_total)
        )
        conexao.commit()
    finally:
        if "cursor" in locals():
            cursor.close()
        if "conexao" in locals():
            conexao.close()

def listar_pedidos():
    conexao = conectar()
    try:
        return pd.read_sql("SELECT * FROM pedidos", conexao)
    finally:
        conexao.close()
