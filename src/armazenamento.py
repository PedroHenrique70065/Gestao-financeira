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
        cursor.execute("SELECT id, valor_despesa, data, resumo FROM despesas")
        resumo_despesas = cursor.fetchall()
        cursor.execute("SELECT id, valor_receita, data, resumo FROM receitas")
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


def apagar_dados_tabela(
    id_item: int | None = None, *, status_despesas: bool | None = None
):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    try:
        if id_item == 0:
            return False, "O ID não pode ser zero"
        if status_despesas is None:
            cursor.execute("DELETE FROM receitas")
            cursor.execute("DELETE FROM despesas")
            conexao.commit()
        elif not status_despesas:
            if id_item is None:
                cursor.execute("DELETE FROM receitas")
                conexao.commit()
            else:
                cursor.execute("DELETE FROM receitas WHERE id = ?", (id_item,))
                conexao.commit()
                if cursor.rowcount == 0:
                    return False, f"Nenhuma receita encontrada com o ID {id_item}"
        else:
            if id_item is None:
                cursor.execute("DELETE FROM despesas")
                conexao.commit()
            else:
                cursor.execute("DELETE FROM despesas WHERE id = ?", (id_item,))
                conexao.commit()
                if cursor.rowcount == 0:
                    return False, f"Nenhuma despesa encontrada com o ID {id_item}"
        return True, None
    except sqlite3.Error as erro:
        conexao.rollback()
        return False, erro
    finally:
        conexao.close()


def atualizar_item(
    id_item: int,
    valor: float,
    resumo: str,
    data: str | None = None,
    *,
    status_despesas: bool = False,
):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    try:
        if not status_despesas:
            if data is None:
                cursor.execute(
                    "UPDATE receitas SET valor_receita = ?, resumo = ? WHERE id = ?",
                    (valor, resumo, id_item),
                )
                conexao.commit()
            else:
                cursor.execute(
                    "UPDATE receitas SET valor_receita = ?, resumo = ?, data = ? WHERE id = ?",
                    (valor, resumo, data, id_item),
                )
                conexao.commit()
            if cursor.rowcount == 0:
                return False, f"Nenhuma receita encontrada com o ID {id_item}"
            return True, None
        else:
            if data is None:
                cursor.execute(
                    "UPDATE despesas SET valor_despesa = ?, resumo = ? WHERE id = ?",
                    (valor, resumo, id_item),
                )
                conexao.commit()
            else:
                cursor.execute(
                    "UPDATE despesas SET valor_despesa = ?, resumo = ?, data = ? WHERE id = ?",
                    (valor, resumo, data, id_item),
                )
                conexao.commit()
            if cursor.rowcount == 0:
                return False, f"Nenhuma despesa encontrada com o ID {id}"
            return True, None
    except sqlite3.Error as erro:
        conexao.rollback()
        return False, erro
    finally:
        conexao.close()


def mostrar_unico_item(id: int, *, status_despesas: bool = False):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    try:
        if id == 0:
            return False, "O ID não pode ser zero"
        if not status_despesas:
            cursor.execute(
                "SELECT id, valor_receita, data, resumo FROM receitas WHERE id = ?",
                (id,),
            )
            resultado = cursor.fetchone()
            if resultado is None:
                return False, f"Nenhuma receita encontrada com o ID {id}"
            return True, resultado
        else:
            cursor.execute(
                "SELECT id, valor_despesa, data, resumo FROM despesas WHERE id = ?",
                (id,),
            )
            resultado = cursor.fetchone()
            if resultado is None:
                return False, f"Nenhuma despesa encontrada com o ID {id}"
            return True, resultado
    except sqlite3.Error as erro:
        return False, erro
    finally:
        conexao.close()
