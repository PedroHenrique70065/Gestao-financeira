import sqlite3
import funcoes_basicas
import operacoes
CAMINHO_BANCO = "./data/Banco-de-dados-gestao-dinheiro.db"
def salvar_dados(valor, data, resumo, *, status_despesas: bool = False):
  conexao = sqlite3.connect(CAMINHO_BANCO)
  cursor = conexao.cursor()
  try:
    if status_despesas == False:
      cursor.execute("INSERT INTO receitas(valor_receita, data, resumo) VALUES (?, ?, ?)", (valor, data, resumo),)
      conexao.commit()
    else:
      cursor.execute("INSERT INTO despesas(valor_despesa, data, resumo) VALUES (?, ?, ?)", (valor, data, resumo),)
      conexao.commit()
      conexao.close()
    funcoes_basicas.continuar_menu(mensagem= "Dados salvos com suscesso")
  except sqlite3.IntegrityError as erro:
      conexao.rollback()
      funcoes_basicas.continuar_menu(status_falha=True, mensagem= f"Foi identificada uma violação do banco: {erro}")
  except sqlite3.OperationalError as erro:
      conexao.rollback()
      funcoes_basicas.continuar_menu(status_falha=True, mensagem= f"Estrutura do banco em mau funcionamento: {erro}")
  except sqlite3.Error:
      conexao.rollback()
      funcoes_basicas.continuar_menu(status_falha=True, mensagem= f"Ocorreu algum erro: {erro}")
  finally:
     conexao.close()
def mostrar_tabela(*, status_despesas: bool | None = None):
  conexao = sqlite3.connect(CAMINHO_BANCO)
  cursor = conexao.cursor()
  try:
    if status_despesas is None:
      print("Tabela das despesas: ")
      cursor.execute("SELECT valor_despesa, data, resumo FROM despesas")
      for linha in cursor.fetchall():
        print(linha)
      print("-------------------------------------")
      print("Tabela das Receitas: ")
      cursor.execute("SELECT valor_receita, data, resumo FROM receitas")
      for linha in cursor.fetchall():
        print(linha)

    elif status_despesas:
      print("Tabela das despesas: ")
      cursor.execute("SELECT valor_despesa, data, resumo  FROM despesas")
      for linha in cursor.fetchall():
        print(linha)
    else:
      print("Tabela das Receitas: ")
      cursor.execute("SELECT valor_receita, data, resumo FROM receitas")
      for linha in cursor.fetchall():
        print(linha)
    funcoes_basicas.continuar_menu(status_falha= False)
  except sqlite3.OperationalError as erro:
    funcoes_basicas.continuar_menu(status_falha= True, mensagem= f"Erro no banco de dados: {erro}")
  except sqlite3.Error as erro:
    funcoes_basicas.continuar_menu(status_falha= True, mensagem= f"Erro ao acessar o banco: {erro}")
  finally:
    conexao.close()
