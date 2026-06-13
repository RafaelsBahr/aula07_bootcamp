import csv
from typing import List, Dict


def ler_csv(nome_arquivo: str) -> List[Dict[str, str]]:
    with open(nome_arquivo, mode='r', encoding='utf-8') as arquivo:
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
    vendas_por_categoria = {}
    for categoria, itens in dados.items():
        total_vendas = 0
        for item in itens:
            total_vendas += int(item['Quantidade']) * int(item['Venda'])
        vendas_por_categoria[categoria] = total_vendas
    return vendas_por_categoria


def main():
    nome_arquivo = "vendas.csv"

    dados_brutos = ler_csv(nome_arquivo)
    dados_processados = processar_dados(dados_brutos)
    vendas_categoria = calcular_vendas_categoria(dados_processados)

    for categoria, total in vendas_categoria.items():
        print(f"{categoria}: R${total}")


if __name__ == "__main__":
    main()
