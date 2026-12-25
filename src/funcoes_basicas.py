from datetime import date
import os
import math


def imprimir_secao(titulo: str, linhas: list[tuple]):
    print(f"\n--- {titulo} ---")
    if not linhas:
        print("Nenhum dado foi salvo até o momento.")
        return
    print(f"{'Id':<6} | {'Valor':<12} | {'Data':<12} | {'Resumo'}")
    separa_linha()
    for id, valor, data, resumo in linhas:
        print(f"{id:<6} | R$ {valor:<9.2f} | {data:<12} | {resumo}")
        separa_linha()


def mostra_item(titulo: str, linhas):
    print(f"\n--- {titulo} ---")
    if not linhas:
        print("Nenhum dado foi encontrado nesse id")
        return
    print(f"{'Id':<6} | {'Valor':<12} | {'Data':<12} | {'Resumo'}")
    separa_linha()
    print(f"{linhas[0]:<6} | R$ {linhas[1]:<9.2f} | {linhas[2]:<12} | {linhas[3]}")


def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


def ler_numero_float(mensagem: str, *, permitir_negativo: bool = False) -> float:
    while True:
        numero = (input(mensagem)).strip().replace(",", ".")
        try:
            numero = float(numero)
        except ValueError:
            print("Digite um valor valido")
            continue
        if math.isnan(numero):
            print("Digite um valor valido")
            continue
        if not permitir_negativo and numero < 0:
            print("Digite um numero maior ou igual a zero")
            continue
        return numero


def ler_numero_int(mensagem: str, *, permitir_negativo: bool = False) -> int:
    while True:
        numero = (input(mensagem)).strip().replace(",", ".")
        try:
            numero = int(numero)
        except ValueError:
            print("Digite um valor valido")
            continue
        if not permitir_negativo and numero < 0:
            print("Digite um numero maior ou igual a zero")
            continue
        return numero


def pegar_data():
    data = date.today()
    return data.strftime("%d/%m/%Y")


def continuar_menu(*, status_falha: bool = False, mensagem: str | None = None):
    if mensagem is None:
        mensagem = "\nAlgo deu errado." if status_falha else "\nTudo deu certo."
    input(f"{mensagem}\nPressione [ENTER] para continuar: ")


def separa_linha():
    print("-" * 45)


def ler_str(mensagem: str) -> str:
    while True:
        texto = input(mensagem).strip()
        if not texto:
            print("Não aceitamos campo vazio, digite algo.")
            continue
        return texto
