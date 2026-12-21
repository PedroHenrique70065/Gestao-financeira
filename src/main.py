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
            ok, resultado = armazenamento.salvar_dados(
                valor_entrada, data, resumo, status_despesas=False
            )
            if not ok:
                funcoes_basicas.continuar_menu(
                    status_falha=True,
                    mensagem=f"Ocorreu um erro ao salvar: {resultado}",
                )
            else:
                funcoes_basicas.continuar_menu(status_falha=False)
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
            ok, resultado = armazenamento.salvar_dados(
                valor_despesa, data, resumo, status_despesas=True
            )
            if not ok:
                funcoes_basicas.continuar_menu(
                    status_falha=True,
                    mensagem=f"Ocorreu um erro ao salvar: {resultado}",
                )
            else:
                funcoes_basicas.continuar_menu(status_falha=False)
        case "3":
            """Mostra resumo"""
            while True:
                escolha_mostrar_resumo = input(
                    "1 - Receita \n2 - Despesas \n3 - Mostrar Tudo \n4 - Mostrar lucro \n0 - Voltar ao menu \nEscolha: "
                )
                if escolha_mostrar_resumo == "1":
                    ok, resultado = armazenamento.pegar_dados_tabela(
                        status_despesas=False
                    )
                    if not ok:
                        funcoes_basicas.continuar_menu(
                            status_falha=True,
                            mensagem=f"Ocorreu um erro: {resultado}",
                        )
                        continue
                    funcoes_basicas.imprimir_secao(
                        titulo="Tabela de Receitas", linhas=resultado
                    )
                    funcoes_basicas.continuar_menu(status_falha=False)
                elif escolha_mostrar_resumo == "2":
                    ok, resultado = armazenamento.pegar_dados_tabela(
                        status_despesas=True
                    )
                    if not ok:
                        funcoes_basicas.continuar_menu(
                            status_falha=True,
                            mensagem=f"Ocorreu um erro: {resultado}",
                        )
                        continue
                    funcoes_basicas.imprimir_secao(
                        titulo="Tabela de Despesas", linhas=resultado
                    )
                    funcoes_basicas.continuar_menu(status_falha=False)
                elif escolha_mostrar_resumo == "3":
                    ok, resultado = armazenamento.pegar_dados_tabela()
                    if not ok:
                        funcoes_basicas.continuar_menu(
                            status_falha=True,
                            mensagem=f"Ocorreu um erro: {resultado}",
                        )
                        continue
                    funcoes_basicas.imprimir_secao(
                        "Tabela de Receitas", linhas=resultado[1]
                    )
                    funcoes_basicas.imprimir_secao(
                        "Tabela de Despesas", linhas=resultado[0]
                    )
                    funcoes_basicas.continuar_menu(status_falha=False)
                elif escolha_mostrar_resumo == "4":
                    mensagem = ""
                    lucro_negativo = ""
                    ok, resultado = operacoes.calcular_resumo()
                    if not ok:
                        funcoes_basicas.continuar_menu(
                            status_falha=True, mensagem=f"Ocorreu um erro: {resultado}"
                        )
                        continue
                    if resultado[2] < 0:
                        lucro_negativo = "Saldo negativo em:"
                        mensagem = "Seu saldo está no negativo, tome cuidado!"
                    else:
                        lucro_negativo = "Lucro:"
                        mensagem = "Seu saldo esta positivo continue assim!"
                    print("\n ---Resumo Financeiro ---")
                    print(f"Total de receitas: R$ {resultado[0]:.2f}")
                    print(f"Total de despesas: R$ {resultado[1]:.2f}")
                    print(f"{lucro_negativo} R$ {resultado[2]:.2f} | {mensagem}")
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
