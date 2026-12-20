"""Importacoes"""

import armazenamento
import operacoes
import funcoes_basicas
import inicializar_banco

""" Menuzinho inicial """
inicializar_banco.inicializacao()
while True:
    funcoes_basicas.limpar_tela()
    escolha = input(
        "1 - Registrar uma entrada (Receita) \n2 - Registrar uma saida (Despesa)\n3 - Mostrar resumo \n0 - Fechar Programa \nSelecione sua escolha: "
    )
    match escolha:
        case "1":
            """Salvar os dados de receita"""
            valor_entrada = funcoes_basicas.ler_numero_float(
                "Digite o valor de entrada: ", permitir_negativo=False
            )
            data = funcoes_basicas.pegar_data()
            resumo = (
                input(
                    "Faça um resumo sobre sua entrada | Exemplo: Aluguel do Ricardo \nResumo: "
                )
                .lower()
                .strip()
            )
            armazenamento.salvar_dados(
                valor_entrada, data, resumo, status_despesas=False
            )
        case "2":
            """Salvar os dados de despesas"""
            valor_despesa = funcoes_basicas.ler_numero_float(
                "Digite o valor de saida: ", permitir_negativo=False
            )
            data = funcoes_basicas.pegar_data()
            resumo = (
                input("Classifique sua saida \nExemplo: Transporte \nClassificação: ")
                .lower()
                .strip()
            )
            armazenamento.salvar_dados(
                valor_despesa, data, resumo, status_despesas=True
            )
        case "3":
            """Mostra resumo"""
            while True:
                escolha_mostrar_resumo = input(
                    "1 - Receita \n2 - Despesas \n3 - Mostrar Tudo \n4 - Mostrar lucro \n0 - Voltar ao menu \nEscolha: "
                )
                if escolha_mostrar_resumo == "1":
                    armazenamento.mostrar_tabela(status_despesas=False)
                elif escolha_mostrar_resumo == "2":
                    armazenamento.mostrar_tabela(status_despesas=True)
                elif escolha_mostrar_resumo == "3":
                    armazenamento.mostrar_tabela()
                elif escolha_mostrar_resumo == "4":
                    mensagem = ""
                    lucro_negativo = ""
                    dict_lista = operacoes.calcular_resumo()
                    if dict_lista["Lucro"] < 0:
                        lucro_negativo = "Saldo negativo em:"
                        mensagem = "Seu saldo está no negativo, tome cuidado!"
                    else:
                        lucro_negativo = "Lucro:"
                        mensagem = "Seu saldo esta positivo continue assim!"
                    print("\n ---Resumo Financeiro ---")
                    print(f"Total de receitas: R$ {dict_lista['Receitas']:.2f}")
                    print(f"Total de despesas: R$ {dict_lista['Despesas']:.2f}")
                    print(f"{lucro_negativo} R$ {dict_lista['Lucro']:.2f} | {mensagem}")
                    funcoes_basicas.separa_linha()
                    funcoes_basicas.continuar_menu(status_falha=False)
                elif escolha_mostrar_resumo == "0":
                    funcoes_basicas.continuar_menu(
                        status_falha=False, mensagem="Voltando ao menu..."
                    )
                    break
                else:
                    funcoes_basicas.continuar_menu(
                        status_falha=True, mensagem="Escolha uma opção valida"
                    )
                    continue
        case "0":
            funcoes_basicas.continuar_menu(
                status_falha=False,
                mensagem="Fechando o programa, Obrigado pela preferencia",
            )
            break
        case _:
            funcoes_basicas.continuar_menu(
                status_falha=True, mensagem="Digite uma opção valida"
            )
