""" Importacoes """
import armazenamento
import operacoes
import funcoes_basicas

""" Menuzinho inicial """
dicionario_entrada = {}
dicionario_saida = {}
while True:
  funcoes_basicas.limpar_tela()
  escolha = input("1 - Registrar uma entrada (Receita) \n2 - Registrar uma saida (Despesa)\n3 - Mostrar resumo \nSelecione sua escolha: ")
  match escolha:
    case "1":
      """ Salvar os dados de receita """
      valor_entrada = funcoes_basicas.ler_numero_float("Digite o valor de entrada: ", permitir_negativo= False)
      data = funcoes_basicas.pegar_data()
      resumo = input("Faça um resumo sobre sua entrada | Exemplo: Aluguel do Ricardo \nResumo: ").lower().strip()
      armazenamento.salvar_dados(valor_entrada, data, resumo, status_despesas=False)
    case "2":
      """ Salvar os dados de despesas """
      valor_despesa = funcoes_basicas.ler_numero_float("Digite o valor de saida: ", permitir_negativo= False)
      data = funcoes_basicas.pegar_data()
      resumo = input("Classifique sua saida \nExemplo: Transporte \nClassificação: ").lower().strip()
      armazenamento.salvar_dados(valor_despesa, data, resumo, status_despesas=True)
    case "3":
      armazenamento.mostrar_tabela()
    case _:
      funcoes_basicas.continuar_menu(status_falha= False, mensagem= "Digite uma opção valida")
