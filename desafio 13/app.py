
from pathlib import Path
import sqlite3

from flask import Flask, jsonify, request
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
CAMINHO_BANCO = Path(__file__).with_name("usuarios.db")


def conectar_banco():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    conexao.row_factory = sqlite3.Row
    return conexao


def criar_banco():
    """Cria a tabela caso ela ainda não exista."""
    with conectar_banco() as conexao:
        conexao.execute(
            """
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                senha_hash TEXT NOT NULL
            )
            """
        )


@app.post("/cadastro")
def cadastro():
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        return jsonify({"erro": "Envie os dados em formato JSON."}), 400

    nome = dados.get("nome")
    email = dados.get("email")
    senha = dados.get("senha")
    if not all(isinstance(valor, str) and valor.strip() for valor in (nome, email, senha)):
        return jsonify({"erro": "Nome, e-mail e senha são obrigatórios."}), 400

    nome, email, senha = nome.strip(), email.strip().lower(), senha
    senha_hash = generate_password_hash(senha)
    try:
        with conectar_banco() as conexao:
            conexao.execute(
                "INSERT INTO usuarios (nome, email, senha_hash) VALUES (?, ?, ?)",
                (nome, email, senha_hash),
            )
    except sqlite3.IntegrityError:
        return jsonify({"erro": "E-mail já cadastrado."}), 409

    return jsonify({"mensagem": "Usuário cadastrado com sucesso!"}), 201


@app.post("/login")
def login():
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        return jsonify({"erro": "Envie os dados em formato JSON."}), 400

    email = dados.get("email")
    senha = dados.get("senha")
    if not isinstance(email, str) or not email.strip() or not isinstance(senha, str) or not senha:
        return jsonify({"erro": "Informe o e-mail e a senha."}), 400

    with conectar_banco() as conexao:
        usuario = conexao.execute(
            "SELECT senha_hash FROM usuarios WHERE email = ?",
            (email.strip().lower(),),
        ).fetchone()

    if usuario and check_password_hash(usuario["senha_hash"], senha):
        return jsonify({"mensagem": "Login realizado com sucesso!"}), 200
    return jsonify({"erro": "E-mail ou senha inválidos."}), 401


criar_banco()


if __name__ == "__main__":
    app.run(debug=True)
