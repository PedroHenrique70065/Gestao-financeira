# Gestor de Gastos (CLI em Python + SQLite)

Projeto de linha de comando em Python para registrar entradas (receitas) e saídas (despesas), consultar tabelas e calcular o saldo/lucro usando persistência local em SQLite.

## Funcionalidades

- Registrar receitas e despesas com valor, data automática (`DD/MM/AAAA`) e resumo/classificação.
- Listar receitas, despesas ou ambas formatadas no terminal.
- Calcular resumo financeiro (total de receitas, total de despesas e lucro/saldo).
- Validar entradas numéricas (aceitando vírgula ou ponto e bloqueando valores negativos quando configurado).
- Tratar erros básicos de banco de dados (`sqlite3`) com pausa interativa.

## Estrutura do projeto

- `main.py`: menu interativo e orquestração das opções.
- `armazenamento.py`: conexão SQLite, inserção, listagem e somas.
- `operacoes.py`: cálculo do resumo financeiro.
- `funcoes_basicas.py`: limpeza de tela, leitura/validação de números, data e pausa de menu.
- `data/Banco-de-dados-gestao-dinheiro.db`: banco SQLite local.

## Como executar

1. Certifique-se de ter o Python 3 instalado.
2. Garanta que o banco exista em `./data/Banco-de-dados-gestao-dinheiro.db` com as tabelas `receitas` e `despesas`.
3. Na pasta raiz do projeto, execute:

```bash
python main.py
```
