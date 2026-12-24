import funcoes_basicas
import armazenamento
import operacoes

""" MENU DE REGISTRAR RECEITA E DESPESAS """


def registrar_despesas_receitas(*, status_despesas: bool = False):
    funcoes_basicas.limpar_tela()
    if not status_despesas:
        linha_valor = "Digite o valor de entrada: "
        linha_resumo = (
            "Faça um resumo sobre sua entrada | Exemplo: Aluguel do Ricardo \nResumo: "
        )
    else:
        linha_valor = "Digite o valor de saida: "
        linha_resumo = "Classifique sua saida \nExemplo: Transporte \nClassificação: "
    valor = funcoes_basicas.ler_numero_float(linha_valor, permitir_negativo=False)
    data = funcoes_basicas.pegar_data()
    classificacao = input(linha_resumo).lower().strip()
    ok, resultado = armazenamento.salvar_dados(
        valor, data, classificacao, status_despesas=status_despesas
    )
    if not ok:
        funcoes_basicas.limpar_tela()
        funcoes_basicas.continuar_menu(
            status_falha=True,
            mensagem=f"Ocorreu um erro ao salvar: {resultado}",
        )
    else:
        funcoes_basicas.continuar_menu(status_falha=False)


""" FUNÇÃO PARA O MENU DE EDIÇÃO """


def _processar_dados(*, status_despesas: bool):
    tipo = "despesa" if status_despesas else "receita"
    campo_texto = "a classificação nova" if status_despesas else "o resumo novo"
    funcoes_basicas.limpar_tela()
    id_item = funcoes_basicas.ler_numero_int(
        f"Digite o id da {tipo} que deseja editar: ",
        permitir_negativo=False,
    )
    ok, resultado_item = armazenamento.mostrar_unico_item(
        id_item, status_despesas=status_despesas
    )
    if not ok:
        funcoes_basicas.continuar_menu(
            status_falha=True,
            mensagem=f"Ocorreu um erro: {resultado_item}",
        )
        return
    funcoes_basicas.mostra_item(titulo="Item a ser editado", linhas=resultado_item)
    valor = funcoes_basicas.ler_numero_float(
        "Digite o valor novo: ", permitir_negativo=False
    )
    resumo = input(f"Digite {campo_texto}: ").strip().lower()
    ok, resultado = armazenamento.atualizar_item(
        id_item, valor, resumo, status_despesas=status_despesas
    )
    if not ok:
        funcoes_basicas.continuar_menu(
            status_falha=True, mensagem=f"Ocorreu um erro: {resultado}"
        )
    else:
        funcoes_basicas.continuar_menu(status_falha=False)


""" MENU EDITAR DADOS """


def menu_editar_dados():
    while True:
        funcoes_basicas.limpar_tela()
        escolha_editar_dados = input(
            "1 - Editar receitas \n2 - Editar despesas \n0 - Voltar ao menu \nEscolha: "
        )
        if escolha_editar_dados == "1":
            _processar_dados(status_despesas=False)
        elif escolha_editar_dados == "2":
            _processar_dados(status_despesas=True)
        elif escolha_editar_dados == "0":
            break
        else:
            funcoes_basicas.limpar_tela()
            funcoes_basicas.continuar_menu(
                status_falha=True, mensagem="Escolha uma opção valida"
            )


def _imprimir_tabela(*, status_despesas: bool = False):
    funcoes_basicas.limpar_tela()
    tipo = "despesas" if status_despesas else "receitas"
    ok, resultado = armazenamento.pegar_dados_tabela(status_despesas=status_despesas)
    if not ok:
        funcoes_basicas.continuar_menu(
            status_falha=True,
            mensagem=f"Ocorreu um erro: {resultado}",
        )
        return
    funcoes_basicas.imprimir_secao(titulo=f"Tabela de {tipo}", linhas=resultado)
    funcoes_basicas.continuar_menu(status_falha=False)


""" FUNÇÃO MOSTRA RESUMO """


def menu_mostrar_resumo():
    while True:
        funcoes_basicas.limpar_tela()
        escolha_mostrar_resumo = input(
            "1 - Receita \n2 - Despesas \n3 - Mostrar Tudo \n4 - Mostrar lucro \n0 - Voltar ao menu \nEscolha: "
        )
        if escolha_mostrar_resumo == "1":
            _imprimir_tabela(status_despesas=False)
        elif escolha_mostrar_resumo == "2":
            _imprimir_tabela(status_despesas=True)
        elif escolha_mostrar_resumo == "3":
            funcoes_basicas.limpar_tela()
            ok, resultado = armazenamento.pegar_dados_tabela()
            if not ok:
                funcoes_basicas.continuar_menu(
                    status_falha=True,
                    mensagem=f"Ocorreu um erro: {resultado}",
                )
                continue
            funcoes_basicas.imprimir_secao("Tabela de Receitas", linhas=resultado[1])
            funcoes_basicas.imprimir_secao("Tabela de Despesas", linhas=resultado[0])
            funcoes_basicas.continuar_menu(status_falha=False)
        elif escolha_mostrar_resumo == "4":
            funcoes_basicas.limpar_tela()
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
                mensagem = "Seu saldo está no negativo, tome muito cuidado!"
            elif resultado[2] == 0:
                lucro_negativo = "Saldo:"
                mensagem = "Seu saldo esta zerado, tome cuidado!"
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
            break
        else:
            funcoes_basicas.limpar_tela()
            funcoes_basicas.continuar_menu(
                status_falha=True, mensagem="Escolha uma opção valida"
            )
            continue


def _apagar_tudo_id(id_item: int | None = None, *, status_despesas: bool = False):
    ok, resultado = armazenamento.apagar_dados_tabela(
        id_item=id_item, status_despesas=status_despesas
    )
    if not ok:
        funcoes_basicas.continuar_menu(
            status_falha=True,
            mensagem=f"Ocorreu um erro: {resultado}",
        )
    else:
        base = "despesa" if status_despesas else "receita"
        tipo = f"{base}s" if id_item is None else base
        texto = (
            f"O {tipo} foi apagado com sucesso"
            if id_item
            else f"As {tipo} foram apagadas com sucesso"
        )
        funcoes_basicas.continuar_menu(
            status_falha=False, mensagem=f"{tipo.capitalize()} apagadas com sucesso"
        )


""" FUNÇÃO APAGAR DADOS """


def menu_apagar_dados():
    while True:
        funcoes_basicas.limpar_tela()
        escolha_apagar_dados = input(
            "1 - Apagar receitas \n2 - Apagar despesas \n3 - Apagar tudo \n0 - Voltar ao menu \nEscolha: "
        )
        if escolha_apagar_dados == "1":
            funcoes_basicas.limpar_tela()
            escolha_apagar_receita = input(
                "1 - Apagar todas as receitas \n2 - Apagar uma receita pelo id \n0 - Voltar ao menu \nEscolha: "
            )
            if escolha_apagar_receita == "1":
                funcoes_basicas.limpar_tela()
                _apagar_tudo_id(status_despesas=False)
            elif escolha_apagar_receita == "2":
                funcoes_basicas.limpar_tela()
                id_receita = funcoes_basicas.ler_numero_int(
                    "Digite o id da receita que deseja apagar: ",
                    permitir_negativo=False,
                )
                _apagar_tudo_id(id_item=id_receita, status_despesas=False)
            elif escolha_apagar_receita == "0":
                continue
            else:
                funcoes_basicas.limpar_tela()
                funcoes_basicas.continuar_menu(
                    status_falha=True, mensagem="Escolha uma opção valida"
                )
                continue
        elif escolha_apagar_dados == "2":
            funcoes_basicas.limpar_tela()
            escolha_apagar_despesas = input(
                "1 - Apagar todas as despesas \n2 - Apagar uma despesa pelo id \n0 - Voltar ao menu \nEscolha: "
            )
            if escolha_apagar_despesas == "1":
                funcoes_basicas.limpar_tela()
                _apagar_tudo_id(status_despesas=True)
            elif escolha_apagar_despesas == "2":
                funcoes_basicas.limpar_tela()
                id_despesa = funcoes_basicas.ler_numero_int(
                    "Digite o id da despesa que deseja apagar: ",
                    permitir_negativo=False,
                )
                _apagar_tudo_id(id_item=id_despesa, status_despesas=True)
            elif escolha_apagar_despesas == "0":
                continue
            else:
                funcoes_basicas.limpar_tela()
                funcoes_basicas.continuar_menu(
                    status_falha=True, mensagem="Escolha uma opção valida"
                )
                continue
        elif escolha_apagar_dados == "3":
            funcoes_basicas.limpar_tela()
            ok, resultado = armazenamento.apagar_dados_tabela()
            if not ok:
                funcoes_basicas.continuar_menu(
                    status_falha=True,
                    mensagem=f"Ocorreu um erro: {resultado}",
                )
                continue
            funcoes_basicas.continuar_menu(
                status_falha=False, mensagem="Todos os dados foram apagados"
            )
        elif escolha_apagar_dados == "0":
            break
        else:
            funcoes_basicas.limpar_tela()
            funcoes_basicas.continuar_menu(
                status_falha=True, mensagem="Escolha uma opção valida"
            )
