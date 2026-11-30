
import pytest

import app as api


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(api, "CAMINHO_BANCO", tmp_path / "usuarios_teste.db")
    api.criar_banco()
    api.app.config.update(TESTING=True)
    return api.app.test_client()


def dados_usuario(email="maria@email.com", senha="123456"):
    return {"nome": "Maria", "email": email, "senha": senha}


def test_cadastro_novo_usuario_retorna_201(client):
    resposta = client.post("/cadastro", json=dados_usuario())

    assert resposta.status_code == 201
    assert resposta.get_json()["mensagem"] == "Usuário cadastrado com sucesso!"


def test_login_correto_retorna_200(client):
    client.post("/cadastro", json=dados_usuario())

    resposta = client.post(
        "/login", json={"email": "maria@email.com", "senha": "123456"}
    )

    assert resposta.status_code == 200
    assert resposta.get_json()["mensagem"] == "Login realizado com sucesso!"


def test_login_com_senha_incorreta_retorna_401(client):
    client.post("/cadastro", json=dados_usuario())

    resposta = client.post(
        "/login", json={"email": "maria@email.com", "senha": "errada"}
    )

    assert resposta.status_code == 401
    assert resposta.get_json()["erro"] == "E-mail ou senha inválidos."


def test_cadastro_com_email_repetido_retorna_409(client):
    client.post("/cadastro", json=dados_usuario())

    resposta = client.post("/cadastro", json=dados_usuario())

    assert resposta.status_code == 409
    assert resposta.get_json()["erro"] == "E-mail já cadastrado."
