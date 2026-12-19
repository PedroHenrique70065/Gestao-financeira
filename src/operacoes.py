import armazenamento


def calcular_resumo() -> dict[str, float]:
    total_receitas = armazenamento.somar_receita()
    total_despesas = armazenamento.somar_despesas()
    lucro = total_receitas - total_despesas
    return {
        "Receitas": total_receitas,
        "Despesas": total_despesas,
        "Lucro": lucro,
    }
