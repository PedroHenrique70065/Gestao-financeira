# Gestão de Dinheiro (CLI em Python)

Um programa simples de linha de comando (terminal) para controlar entradas (**receitas**) e saídas (**despesas**), salvar tudo em um banco **SQLite** local e ver um resumo do seu saldo.

## O que o projeto faz

- **Registrar receitas e despesas:** salva valor, resumo/classificação e a data do dia.
- **Editar lançamentos:** busca pelo `id`, mostra o item atual, pede confirmação e atualiza valor, texto e (opcionalmente) a data.
- **Visualizar tabelas e resumo:** exibe receitas, despesas, ambas as tabelas ou o resumo financeiro (total de entradas, total de saídas e saldo/lucro).
- **Apagar dados:** permite excluir uma receita ou despesa pelo `id`, limpar uma das tabelas ou apagar tudo, sempre pedindo para digitar `CONFIRMAR`.

## Estrutura do projeto

- `main.py` — inicia o banco e roda o loop do menu principal.
- `menus.py` — menus interativos e fluxos de cadastro, edição, consulta e exclusão.
- `operacoes.py` — calcula o resumo financeiro (receitas menos despesas).
- `armazenamento.py` — consultas e alterações no SQLite (`INSERT`, `SELECT`, `UPDATE`, `DELETE` e somas).
- `inicializar_banco.py` — cria a pasta `data/` (se não existir) e as tabelas `receitas` e `despesas`.
- `funcoes_basicas.py` — helpers de formatação, limpeza de tela, leitura de números/textos e data atual.
- `.gitignore` — ignora arquivos temporários do Python e os bancos `.db` dentro de `data/`.
- `data/Banco-de-dados-gestao-dinheiro.db` — arquivo do banco SQLite criado na primeira execução.

## Como rodar

1. Certifique-se de ter o **Python 3** instalado (não precisa instalar bibliotecas externas; usa apenas a biblioteca padrão).
2. No terminal, entre na pasta do projeto.
3. Execute:

```bash
python main.py
```

Na primeira vez, o programa cria automaticamente a pasta `data/` e o arquivo do banco.

## Como funciona por baixo dos panos

- O `main.py` chama `inicializar_banco.inicializacao()` e abre o menu principal.
- Cada operação abre uma conexão com o SQLite em `./data/Banco-de-dados-gestao-dinheiro.db`, usa consultas parametrizadas (`?`) e fecha a conexão no `finally`.
- As datas são geradas automaticamente com `date.today()` no formato `DD/MM/AAAA`.
- Na leitura de números, vírgula é convertida para ponto e valores negativos são bloqueados por padrão.

## Limitações atuais (e pontos de atenção)

- **Data manual não suportada:** ao cadastrar ou alterar a data de um item, sempre entra a data de hoje (não dá para escolher um dia passado ou futuro).
- **Sem categorias separadas ou filtros:** despesas pedem uma "classificação" em texto livre, mas não há relatórios por categoria, mês ou período.
- **Sem migração de esquema:** se no futuro você mudar colunas das tabelas, o `CREATE TABLE IF NOT EXISTS` não altera um banco já existente.
- **Uso local e em um único terminal:** o SQLite fica em arquivo local (ignorado pelo Git) e a interface é só em texto.
- **Pequenos detalhes no código atual:**
  - Na exclusão por `id` de receita ou despesa, se o `id` não existir, o menu ainda tenta exibir o item antes de pedir `CONFIRMAR`.
  - Valores aceitam `0` na entrada/edição (a validação bloqueia apenas `< 0`).
  - A coluna de data no SQLite é declarada como `DATE`, mas o código grava string `DD/MM/AAAA`.

## Próximos passos

- **Resumo e filtros por mês:** calcular entradas, saídas e saldo de um mês/ano específico (e permitir escolher a data manualmente no cadastro).
- **Exportar para CSV:** gerar arquivos `.csv` (formato de planilha simples separado por vírgula ou ponto e vírgula) para abrir no Excel ou Planilhas Google.
- **Testes automatizados:** criar testes simples para `operacoes.py` e `armazenamento.py`.
