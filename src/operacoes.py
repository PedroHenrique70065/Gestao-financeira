import armazenamento


def calcular_resumo():
    ok_receita, resultado_receita = armazenamento.somar_receita()
    ok_despesas, resultado_despesas = armazenamento.somar_despesas()
    if not ok_despesas:
        return False, resultado_despesas
    elif not ok_receita:
        return False, resultado_receita
    lucro = resultado_receita - resultado_despesas
    return True, (resultado_receita, resultado_despesas, lucro)
