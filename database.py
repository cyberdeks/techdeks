import sqlite3

def conectar():
    return sqlite3.connect("banco.db")

def criar_tabela():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    idade INTEGER
    )
    """)
    conexao.commit()
    conexao.close()

def listar_usuarios():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()
    conexao.close()
    return usuarios

def deletar_usuario(id):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("DELETE FROM usuarios WHERE id = ?", (id,))
    conexao.commit()
    conexao.close()

def buscar_usuario(id):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM usuarios WHERE id = ?", (id,))
    usuario = cursor.fetchone()
    conexao.close()
    return usuario

def atualizar_usuario(id, nome, idade):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("UPDATE usuarios SET nome = ?, idade = ? WHERE id = ?",
    (nome, idade, id)
    )
    conexao.commit()
    conexao.close()