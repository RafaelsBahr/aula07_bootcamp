import csv
from typing import List, Dict


# Desafio: Análise de Vendas de Produtos
#
# Dado o arquivo vendas.csv, você deve:
#   1. Ler os dados do CSV
#   2. Organizar os produtos por categoria (dicionário)
#   3. Calcular o total de vendas por categoria (Quantidade * Venda)


def ler_csv(nome_arquivo: str) -> List[Dict[str, str]]:
    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        return list(leitor)

def processar_dados(dados: List[Dict[str, str]]) -> Dict[str, List[Dict[str, str]]]:
    categorias = {}
    for item in dados:
        categoria = item['Categoria']
        if categoria not in categorias:
            categorias[categoria] = []
        categorias[categoria].append(item)
    return categorias


def calcular_vendas_categoria(dados: Dict[str, List[Dict[str, str]]]) -> Dict[str, int]:
    vendas_categoria = {}
    for categoria, itens in dados.items():
        if categoria not in vendas_categoria:
            vendas_categoria[categoria] = 0
        for item in itens:
            total_venda = int(item['Quantidade']) * int(item['Venda'])
            vendas_categoria[categoria] += total_venda
    return vendas_categoria

def main():
    nome_arquivo = "vendas.csv"

    dados_brutos = ler_csv(nome_arquivo)
    dados_processados = processar_dados(dados_brutos)
    vendas_categoria = calcular_vendas_categoria(dados_processados)

    for categoria, total in vendas_categoria.items():
        print(f"{categoria}: R${total}")


if __name__ == "__main__":
    main()