from datetime import datetime, date
import os


def _imprimir_secao(titulo: str, linhas: list[tuple]):
    print(f"\n--- {titulo} ---")
    if not linhas:
        print("Nenhum dado foi salvo até o momento.")
        return
    print(f"{'Valor':<12} | {'Data':<12} | {'Resumo'}")
    separa_linha()
    for valor, data, resumo in linhas:
        print(f"R$ {valor:<9.2f} | {data:<12} | {resumo}")
        separa_linha()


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
        if numero != numero:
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
        if numero != numero:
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
        mensagem = "Algo deu errado." if status_falha else "Tudo deu certo."
    input(f"{mensagem}\nPressione [ENTER] para continuar: ")


def separa_linha():
    print("-" * 45)
