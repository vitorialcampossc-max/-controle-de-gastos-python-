# Controle de gastos em Python

Projeto de prática para organizar despesas do dia a dia pelo terminal. A ideia é
registrar gastos como almoço, transporte e material de estudo e consultar quanto
foi gasto em cada categoria.

## Funcionalidades

- Cadastro com descrição, valor, categoria e data.
- Listagem dos gastos cadastrados.
- Total por categoria e total geral de todos os registros.
- Salvamento automático em um arquivo JSON, mantido entre execuções.
- Validação de valores, datas e opções do menu.

## Como executar

É necessário ter Python 3 instalado. Abra o terminal nesta pasta e execute:

```bash
python controle_gastos.py
```

No Windows, também é possível usar `py controle_gastos.py`.
Não há bibliotecas externas para instalar.

## Exemplo de uso

Escolha `1` no menu e preencha:

```text
Descrição do gasto: Almoço na faculdade
Valor em reais (ex.: 12,50): 15,50
```

Escolha a categoria `1 - Alimentação` e pressione Enter na data para usar o dia
atual. Ao escolher `3` no menu, o resumo dessa primeira despesa será:

```text
=== Resumo de todos os gastos ===
Alimentação: R$ 15,50
Total geral: R$ 15,50
```

Os valores aceitam ponto ou vírgula decimal, sem separador de milhares:
use `1250,50` para mil duzentos e cinquenta reais e cinquenta centavos.

## Organização do código

O projeto usa um único arquivo Python, dividido em funções. Os gastos ficam em
uma lista de dicionários. Cada dicionário guarda os dados de uma despesa.

- `json`: lê e grava os registros.
- `datetime`: valida datas e obtém a data atual.
- `pathlib`: localiza o arquivo de dados na mesma pasta do programa.

O dinheiro é guardado em centavos inteiros: R$ 15,50 vira `1550`. Isso evita
pequenas diferenças de arredondamento ao somar valores com `float`.

## Dados pessoais

O arquivo `gastos.json` é criado no primeiro cadastro e está no `.gitignore`.
Ele contém suas despesas e deve ficar apenas no seu computador. Faça uma cópia
dele se quiser guardar um backup. Um arquivo com formato inválido interrompe a
abertura do programa para que os registros possam ser conferidos.

## Limitações e próximos passos

Esta versão funciona no terminal e considera todos os registros no resumo.
Ainda não permite editar ou excluir gastos, filtrar por mês ou cadastrar receitas.
Use uma instância do programa por vez.

Sugestões para praticar depois:

- Adicionar filtro por mês e ano.
- Permitir excluir um gasto escolhido na listagem.
- Definir um orçamento mensal e mostrar quanto ainda pode ser gasto.
- Exportar as despesas para CSV.

## Publicar no GitHub

Crie um repositório chamado `controle-de-gastos-python` e envie
`controle_gastos.py`, `README.md` e `.gitignore`. Não envie seu arquivo de despesas.
Antes de apresentar o projeto no portfólio, execute exemplos, personalize uma
funcionalidade e pratique explicar o funcionamento das funções.
