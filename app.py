"""
app.py  -  VERSAO VULNERAVEL (para fins didaticos)

Login simples que monta a consulta SQL juntando o que a pessoa digitou.
Este arquivo existe de proposito com uma falha de SQL Injection, para que o
DIO Agent, atuando como especialista em AppSec, encontre e explique o problema.

NAO use este padrao em producao. A versao corrigida esta em app_corrigido.py.
"""

import sqlite3


def criar_banco():
    """Cria um banco em memoria com alguns usuarios de laboratorio."""
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)"
    )
    cur.execute("INSERT INTO usuarios (usuario, senha) VALUES ('admin', 's3nh4_admin')")
    cur.execute("INSERT INTO usuarios (usuario, senha) VALUES ('diego', '123456')")
    conn.commit()
    return conn


def login(conn, usuario, senha):
    cur = conn.cursor()

    # ponto vulneravel: a entrada do usuario entra direto na string da query.
    # quem digitar  admin' --  entra sem saber a senha.
    query = (
        "SELECT * FROM usuarios WHERE usuario = '"
        + usuario
        + "' AND senha = '"
        + senha
        + "'"
    )
    print("[SQL executado]:", query)
    cur.execute(query)
    return cur.fetchone()


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuario: ")
    senha = input("Senha: ")
    resultado = login(conn, usuario, senha)
    if resultado:
        print("Login OK! Bem-vindo,", resultado[1])
    else:
        print("Credenciais invalidas.")
