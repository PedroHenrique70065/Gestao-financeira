import sqlite3
import funcoes_basicas

CAMINHO_BANCO = "./data/Banco-de-dados-gestao-dinheiro.db"


def salvar_dados(valor, data, resumo, *, status_despesas: bool = False):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    try:
        if status_despesas == False:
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
        funcoes_basicas.continuar_menu(mensagem="Dados salvos com suscesso")
    except sqlite3.IntegrityError as erro:
        conexao.rollback()
        funcoes_basicas.continuar_menu(
            status_falha=True,
            mensagem=f"Foi identificada uma violação do banco: {erro}",
        )
    except sqlite3.OperationalError as erro:
        conexao.rollback()
        funcoes_basicas.continuar_menu(
            status_falha=True,
            mensagem=f"Estrutura do banco em mau funcionamento: {erro}",
        )
    except sqlite3.Error as erro:
        conexao.rollback()
        funcoes_basicas.continuar_menu(
            status_falha=True, mensagem=f"Ocorreu algum erro: {erro}"
        )
    finally:
        conexao.close()


def mostrar_tabela(*, status_despesas: bool | None = None):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    try:
        cursor.execute("SELECT valor_despesa, data, resumo FROM despesas")
        resumo_despesas = cursor.fetchall()
        cursor.execute("SELECT valor_receita, data, resumo FROM receitas")
        resumo_receita = cursor.fetchall()
        if status_despesas is None:
            funcoes_basicas._imprimir_secao(
                titulo="Total de Despesas", linhas=resumo_despesas
            )
            funcoes_basicas._imprimir_secao(
                titulo="Total de Receitas", linhas=resumo_receita
            )
        elif status_despesas:
            funcoes_basicas._imprimir_secao(
                titulo="Total de Despesas", linhas=resumo_despesas
            )
        else:
            funcoes_basicas._imprimir_secao(
                titulo="Total de Receitas", linhas=resumo_receita
            )
        funcoes_basicas.continuar_menu(status_falha=False)
    except sqlite3.OperationalError as erro:
        funcoes_basicas.continuar_menu(
            status_falha=True, mensagem=f"Erro no banco de dados: {erro}"
        )
    except sqlite3.Error as erro:
        funcoes_basicas.continuar_menu(
            status_falha=True, mensagem=f"Erro ao acessar o banco: {erro}"
        )
    finally:
        conexao.close()


def somar_receita() -> float:
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    try:
        cursor.execute("SELECT COALESCE(SUM(valor_receita), 0) FROM receitas")
        total = cursor.fetchone()[0]
        return float(total)
    finally:
        conexao.close()


def somar_despesas() -> float:
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    try:
        cursor.execute("SELECT COALESCE(SUM(valor_despesa), 0) FROM despesas")
        total = cursor.fetchone()[0]
        return float(total)
    finally:
        conexao.close()
