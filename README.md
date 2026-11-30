# Desafio 13 — Autenticação com Flask e SQLite

API didática para cadastrar usuários e autenticar por e-mail e senha. A implementação está na pasta `desafio 13/`.

## Integrantes

- Integrante 1: preencher nome
- Integrante 2: preencher nome

## Requisitos e execução

É necessário ter Python 3.10 ou superior. No PowerShell:

```powershell
cd "desafio 13"
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py app.py
```

A API fica disponível em `http://127.0.0.1:5000`. O arquivo `usuarios.db` e a tabela `usuarios` são criados automaticamente ao iniciar a aplicação. O SQLite já faz parte do Python; não instale `sqlite3` pelo pip.

## Endpoints

### `POST /cadastro`

Recebe JSON com `nome`, `email` e `senha`:

```json
{"nome": "Maria", "email": "maria@email.com", "senha": "123456"}
```

Retornos: `201` em caso de cadastro; `400` se o JSON/campos obrigatórios forem inválidos; `409` se o e-mail já estiver cadastrado.

### `POST /login`

Recebe JSON com `email` e `senha`:

```json
{"email": "maria@email.com", "senha": "123456"}
```

Retornos: `200` para credenciais corretas; `400` se faltarem dados; `401` para e-mail ou senha inválidos.

## Segurança e banco

A senha não é armazenada em texto puro. `generate_password_hash()` cria o hash antes da gravação e `check_password_hash()` compara a senha informada no login. A coluna `email` possui restrição `UNIQUE`, e as consultas usam parâmetros SQL.

Para conferir o hash, abra `desafio 13/usuarios.db` com uma extensão visualizadora de SQLite e consulte a tabela `usuarios`. Faça capturas do cadastro (`201`), do banco exibindo `senha_hash`, do login correto (`200`) e do login incorreto (`401`) para anexar à entrega. Use os dados de demonstração pedidos pelo roteiro e evite incluir senhas reais.

## Testes automatizados extras

Além dos testes manuais exigidos no Bruno, há testes Pytest para os quatro cenários. Execute na pasta `desafio 13`:

```powershell
py -m pytest -v
```
