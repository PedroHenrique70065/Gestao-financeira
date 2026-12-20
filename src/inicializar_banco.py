import sqlite3
from pathlib import Path

CAMINHO_BANCO = "./data/Banco-de-dados-gestao-dinheiro.db"


def inicializacao():
    conexao = None
    try:
        Path(CAMINHO_BANCO).parent.mkdir(parents=True, exist_ok=True)
        conexao = sqlite3.connect(CAMINHO_BANCO)
        cursor = conexao.cursor()
        cursor.execute(
            "CREATE TABLE IF NOT EXISTS receitas(id INTEGER PRIMARY KEY AUTOINCREMENT, valor_receita NUMERIC(10, 2) not null, data DATE NOT NULL, resumo TEXT NOT NULL)"
        )
        cursor.execute(
            "CREATE TABLE IF NOT EXISTS despesas( id INTEGER PRIMARY KEY AUTOINCREMENT, valor_despesa NUMERIC(10, 2) NOT NULL,	data DATE  NOT NULL, resumo TEXT NOT NULL)"
        )
    except sqlite3.Error as erro:
        print(erro)
    finally:
        if conexao is not None:
            conexao.close()
