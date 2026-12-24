"""Importacoes"""

import funcoes_basicas
import inicializar_banco
import menus

""" Menuzinho inicial """

inicializar_banco.inicializacao()
while True:
    funcoes_basicas.limpar_tela()
    escolha = input(
        "1 - Registrar uma entrada (Receita) \n2 - Registrar uma saida (Despesa) \n3 - Editar dados \n4 - Mostrar resumo\n5 - Apagar dados \n0 - Fechar Programa \nSelecione sua escolha: "
    )
    match escolha:
        case "1":
            """Registrar uma entrada (Receita)"""
            menus.registrar_despesas_receitas(status_despesas=False)

        case "2":
            """registrar uma saida (Despesa)"""
            menus.registrar_despesas_receitas(status_despesas=True)
        case "3":
            """Editar dados"""
            menus.menu_editar_dados()
        case "4":
            """Mostrar resumo"""
            menus.menu_mostrar_resumo()
        case "5":
            """Apagar dados"""
            menus.menu_apagar_dados()
        case "0":
            """Fechar Programa"""
            funcoes_basicas.limpar_tela()
            funcoes_basicas.continuar_menu(
                status_falha=False,
                mensagem="Fechando o programa, Obrigado pela preferencia",
            )
            break
        case _:
            """Opção invalida"""
            funcoes_basicas.limpar_tela()
            funcoes_basicas.continuar_menu(
                status_falha=True, mensagem="Digite uma opção valida"
            )
