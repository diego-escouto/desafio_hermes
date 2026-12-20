"""
app_corrigido.py  -  VERSAO SEGURA

Mesma funcionalidade do app.py, mas com a falha de SQL Injection mitigada.
Mudancas aplicadas:

1. Consulta parametrizada: a entrada do usuario vira parametro (?), nunca
   texto concatenado na query. O driver do banco trata os valores como dados,
   nao como codigo SQL.
2. Hash de senha: a senha nao fica em texto puro. Guardamos o hash e comparamos
   de forma segura (defesa em profundidade; nao faz parte do SQLi, mas e boa
   pratica que o agente deve recomendar junto).
"""

import sqlite3
import hashlib
import hmac


def _hash_senha(senha: str) -> str:
    # exemplo didatico. Em producao use algo como bcrypt/argon2 com salt por usuario.
    return hashlib.sha256(senha.encode("utf-8")).hexdigest()


def criar_banco():
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha_hash TEXT)"
    )
    cur.execute(
        "INSERT INTO usuarios (usuario, senha_hash) VALUES (?, ?)",
        ("admin", _hash_senha("s3nh4_admin")),
    )
    cur.execute(
        "INSERT INTO usuarios (usuario, senha_hash) VALUES (?, ?)",
        ("diego", _hash_senha("123456")),
    )
    conn.commit()
    return conn


def login(conn, usuario, senha):
    cur = conn.cursor()

    # consulta parametrizada: nada da entrada do usuario vira codigo SQL.
    cur.execute("SELECT id, usuario, senha_hash FROM usuarios WHERE usuario = ?", (usuario,))
    linha = cur.fetchone()
    if linha is None:
        return None

    senha_hash_guardada = linha[2]
    # comparacao resistente a timing attack
    if hmac.compare_digest(senha_hash_guardada, _hash_senha(senha)):
        return linha
    return None


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuario: ")
    senha = input("Senha: ")
    resultado = login(conn, usuario, senha)
    if resultado:
        print("Login OK! Bem-vindo,", resultado[1])
    else:
        print("Credenciais invalidas.")
