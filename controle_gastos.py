"""Controle de gastos pessoais pelo terminal."""

import json
from datetime import datetime
from pathlib import Path


ARQUIVO = Path(__file__).with_name("gastos.json")
CATEGORIAS = ["Alimentação", "Transporte", "Moradia", "Estudos", "Lazer", "Outros"]


def carregar_gastos():
    if not ARQUIVO.exists():
        return []
    with ARQUIVO.open("r", encoding="utf-8") as arquivo:
        gastos = json.load(arquivo)
    # Evita continuar com um arquivo que não tem o formato esperado.
    if not isinstance(gastos, list):
        raise ValueError("O arquivo de gastos precisa conter uma lista.")
    for gasto in gastos:
        if not isinstance(gasto, dict):
            raise ValueError("Registro de gasto inválido.")
        if not {"data", "descricao", "categoria", "centavos"}.issubset(gasto):
            raise ValueError("Há um registro com informações faltando.")
        if type(gasto["centavos"]) is not int or gasto["centavos"] <= 0:
            raise ValueError("Há um registro com valor inválido.")
        if not all(isinstance(gasto[campo], str) for campo in ("data", "descricao", "categoria")):
            raise ValueError("Há um registro com texto inválido.")
    return gastos


def salvar_gastos(gastos):
    # Escreve primeiro em outro arquivo, para preservar o anterior se a escrita falhar.
    temporario = ARQUIVO.with_suffix(".tmp")
    with temporario.open("w", encoding="utf-8") as arquivo:
        json.dump(gastos, arquivo, ensure_ascii=False, indent=4)
    temporario.replace(ARQUIVO)


def converter_valor(texto):
    texto = texto.strip().replace(",", ".")
    partes = texto.split(".")
    if len(partes) > 2 or not partes[0].isascii() or not partes[0].isdigit():
        raise ValueError("Digite um valor como 15 ou 15,90, sem separador de milhares.")
    decimal = partes[1] if len(partes) == 2 else "0"
    if not decimal.isascii() or not decimal.isdigit() or len(decimal) > 2:
        raise ValueError("Use no máximo duas casas decimais, como 15,90.")
    # Guarda dinheiro em centavos inteiros para evitar arredondamentos de float.
    centavos = int(partes[0]) * 100 + int(decimal.ljust(2, "0"))
    if centavos <= 0:
        raise ValueError("O valor precisa ser maior que zero.")
    return centavos


def formatar_valor(centavos):
    return f"R$ {centavos // 100},{centavos % 100:02d}"


def cadastrar_gasto(gastos):
    descricao = input("Descrição do gasto: ").strip()
    if not descricao:
        print("A descrição não pode ficar vazia.")
        return

    try:
        centavos = converter_valor(input("Valor em reais (ex.: 12,50): "))
    except ValueError as erro:
        print(erro)
        return

    print("\nCategorias:")
    for numero, categoria in enumerate(CATEGORIAS, start=1):
        print(f"{numero} - {categoria}")
    escolha = input("Escolha a categoria: ").strip()
    if escolha not in [str(numero) for numero in range(1, len(CATEGORIAS) + 1)]:
        print("Categoria inválida. O gasto não foi cadastrado.")
        return

    data = input("Data (DD/MM/AAAA ou Enter para hoje): ").strip()
    if not data:
        data = datetime.now().strftime("%d/%m/%Y")
    try:
        data = datetime.strptime(data, "%d/%m/%Y").strftime("%d/%m/%Y")
    except ValueError:
        print("Data inválida. O gasto não foi cadastrado.")
        return

    gasto = {
        "data": data,
        "descricao": descricao,
        "categoria": CATEGORIAS[int(escolha) - 1],
        "centavos": centavos,
    }
    novos_gastos = gastos + [gasto]
    salvar_gastos(novos_gastos)
    gastos.append(gasto)
    print("Gasto cadastrado!")


def listar_gastos(gastos):
    if not gastos:
        print("Nenhum gasto cadastrado.")
        return
    print("\n=== Gastos cadastrados ===")
    for numero, gasto in enumerate(gastos, start=1):
        print(
            f"{numero}. {gasto['data']} | {gasto['descricao']} | "
            f"{gasto['categoria']} | {formatar_valor(gasto['centavos'])}"
        )


def mostrar_resumo(gastos):
    if not gastos:
        print("Nenhum gasto cadastrado.")
        return
    totais = {}
    for gasto in gastos:
        categoria = gasto["categoria"]
        totais[categoria] = totais.get(categoria, 0) + gasto["centavos"]

    print("\n=== Resumo de todos os gastos ===")
    for categoria, total in totais.items():
        print(f"{categoria}: {formatar_valor(total)}")
    print(f"Total geral: {formatar_valor(sum(totais.values()))}")


def main():
    try:
        gastos = carregar_gastos()
    except (OSError, ValueError) as erro:
        print(f"Não foi possível carregar gastos.json: {erro}")
        print("Confira o arquivo antes de abrir o programa novamente.")
        return

    while True:
        print("\n=== Controle de gastos ===")
        print("1 - Cadastrar gasto")
        print("2 - Listar gastos")
        print("3 - Ver resumo por categoria")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            try:
                cadastrar_gasto(gastos)
            except OSError as erro:
                print(f"Não foi possível salvar o gasto: {erro}")
        elif opcao == "2":
            listar_gastos(gastos)
        elif opcao == "3":
            mostrar_resumo(gastos)
        elif opcao == "0":
            print("Até mais!")
            break
        else:
            print("Opção inválida. Escolha de 0 a 3.")


if __name__ == "__main__":
    main()
