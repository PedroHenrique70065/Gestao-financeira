import sqlite3

CAMINHO_BANCO = "./data/Banco-de-dados-gestao-dinheiro.db"


def salvar_dados(valor, data, resumo, *, status_despesas: bool = False):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    try:
        if not status_despesas:
            cursor.execute(
                "INSERT INTO receitas(valor_receita, data, resumo) VALUES (?, ?, ?)",
                (valor, data, resumo),
            )
            conexao.commit()
        else:
            cursor.execute(
                "INSERT INTO despesas(valor_despesa, data, resumo) VALUES (?, ?, ?)",
                (valor, data, resumo),
            )
            conexao.commit()
        return True, None
    except sqlite3.IntegrityError as erro:
        conexao.rollback()
        return False, erro
    except sqlite3.OperationalError as erro:
        conexao.rollback()
        return False, erro
    except sqlite3.Error as erro:
        conexao.rollback()
        return False, erro
    finally:
        conexao.close()


def pegar_dados_tabela(*, status_despesas: bool | None = None):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    try:
        cursor.execute("SELECT valor_despesa, data, resumo FROM despesas")
        resumo_despesas = cursor.fetchall()
        cursor.execute("SELECT valor_receita, data, resumo FROM receitas")
        resumo_receita = cursor.fetchall()
        if status_despesas is None:
            return True, (resumo_despesas, resumo_receita)
        elif status_despesas:
            return True, resumo_despesas
        else:
            return True, resumo_receita
    except sqlite3.OperationalError as erro:
        return False, erro
    except sqlite3.Error as erro:
        return False, erro
    finally:
        conexao.close()


def somar_receita():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    try:
        cursor.execute("SELECT COALESCE(SUM(valor_receita), 0) FROM receitas")
        total = cursor.fetchone()[0]
        return True, float(total)
    except sqlite3.Error as erro:
        return False, erro
    finally:
        conexao.close()


def somar_despesas():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    try:
        cursor.execute("SELECT COALESCE(SUM(valor_despesa), 0) FROM despesas")
        total = cursor.fetchone()[0]
        return True, float(total)
    except sqlite3.Error as erro:
        return False, erro
    finally:
        conexao.close()
