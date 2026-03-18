from flask import Flask, render_template, request
from database import criar_tabela, conectar, listar_usuarios, deletar_usuario
from flask import redirect, url_for
from database import buscar_usuario, atualizar_usuario
import os

app = Flask(__name__)

criar_tabela()

@app.route("/")
def home():
    nome = "Werner"
    return render_template("home.html", nome=nome)

@app.route("/sobre")
def sobre():
    return render_template("sobre.html")

@app.route("/contato")
def contato():
    return render_template("contato.html")

@app.route("/usuarios")
def usuarios():
    lista = listar_usuarios()
    return render_template("usuarios.html", usuarios=lista)

@app.route("/formulario", methods=["GET", "POST"])
def formulario():
    if request.method == "POST":
        nome = request.form["nome"]
        idade = request.form["idade"]

        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("INSERT INTO usuarios (nome, idade) VALUES (?, ?)", (nome, idade))

        conexao.commit()
        conexao.close()

        return redirect(url_for("usuarios"))
    return render_template("formulario.html")

@app.route("/deletar/<int:id>")
def deletar(id):
    deletar_usuario(id)
    return redirect(url_for("usuarios"))

@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    if request.method == "POST":
        nome = request.form["nome"]
        idade = request.form["idade"]

        atualizar_usuario(id, nome, idade)
        return redirect(url_for("usuarios"))
    usuario = buscar_usuario(id)
    return render_template("editar.html", usuario=usuario)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))