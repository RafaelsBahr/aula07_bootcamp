import csv
from typing import List, Dict


# Desafio: Análise de Vendas de Produtos
#
# Dado o arquivo vendas.csv, você deve:
#   1. Ler os dados do CSV
#   2. Organizar os produtos por categoria (dicionário)
#   3. Calcular o total de vendas por categoria (Quantidade * Venda)


def ler_csv(nome_arquivo: str) -> List[Dict[str, str]]:
    """Lê o arquivo CSV e retorna uma lista de dicionários com os dados."""
    pass


def processar_dados(dados: List[Dict[str, str]]) -> Dict[str, List[Dict[str, str]]]:
    """
    Recebe a lista de dicionários do CSV e retorna um dicionário onde:
      - chave: nome da categoria (str)
      - valor: lista de dicionários com os produtos daquela categoria
    """
    pass


def calcular_vendas_categoria(dados: Dict[str, List[Dict[str, str]]]) -> Dict[str, int]:
    """
    Recebe o dicionário processado e retorna um dicionário onde:
      - chave: nome da categoria (str)
      - valor: total de vendas da categoria (Quantidade * Venda somados)
    """
    pass


def main():
    nome_arquivo = "vendas.csv"

    dados_brutos = ler_csv(nome_arquivo)
    dados_processados = processar_dados(dados_brutos)
    vendas_categoria = calcular_vendas_categoria(dados_processados)

    for categoria, total in vendas_categoria.items():
        print(f"{categoria}: R${total}")


if __name__ == "__main__":
    main()
