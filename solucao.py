import csv
# Importou habilidade do python ler arquivos.csv


def ler_csv(nome_arquivo: str) -> List[Dict[str, str]]:
    # Primeira função - serve para ler o arquivo CSV
    with open(nome_arquivo, mode='r', encoding='utf-8') as arquivo:
        # Abre o arquivo padrãozinho
        leitor = csv.DictReader(arquivo)
        # Cria uma variavel que vai ler o arquivo. Padrão também.
        return list(leitor)
        # Função criada vai retornar leitor. tem que transformar em lista. logo list(leitor)


def processar_dados(dados: List[Dict[str, str]]) -> Dict[str, List[Dict[str, str]]]:
    # Criar a segunda função - tem 1 parametro (que é resultado da função anterior)
    # serve para criar um dicionario que a chave são são as categorias, e o valor são todos itens que tem aquela categoria
    categorias = {}
    # Criou uma variavel que é um dicionário vazio. chamou de categorias
    for item in dados:
        # Loop for para cada item dos dados da função
        categoria = item['Categoria']
        # criou uma nova variavel, que é para facilitar o código - extrai o valor da chave 'categoria' dos dados
        if categoria not in categorias:
            # Condicional IF. Se variavel/categoria (criada acima) não está no dicionario categorias (1º coisa da função)
            categorias[categoria] = []
            # Cria aquela categoria como chave, e com valor vazio
        categorias[categoria].append(item)
        # Fora do loop. adiciona o item do loop como valor da categoria
    return categorias
    # Return finaliza a função e retorna categorias - o dicionario do começo que tava vazio


def calcular_vendas_categoria(dados: Dict[str, List[Dict[str, str]]]) -> Dict[str, int]:
    # Terceira função - o paramentro é o resultado do anterior
    # objetivo é criar um dicionario que vai ter todas categorias como chaves e o valor total como valor
    vendas_por_categoria = {}
    # Criou o dicionário que vai entregar no final. Agora ta vazio
    for categoria, itens in dados.items():
        # Loop com for - Complicado mas ta explicado no caderno
        # for tem 2 variaveis (categoria, itens) porque o dificonario que é analisado tem chave categoria e valor lista de itens
        # e vai analisar dados.items() porque assim vai analisar chave e valor. Do contrario analisaria apenas chave
        total_vendas = 0
        # Criou variavel total_vendas = 0 pra facilitar conta depois
        for item in itens:
            # Loop for de novo - Para cada item em itens - vai ser assim porque tem uma lista dentro do valor do dicionario
            total_vendas += int(item['Quantidade']) * int(item['Venda'])
            # total_vendas soma o valor do item['Quantidade'] * item['Venda'] - que é conta simples da quantidade vezes valor de venda do item
        vendas_por_categoria[categoria] = total_vendas
        # acabou segundo loop for, e aqui vendas_por_categoria[categoria] = total_vendas - Ele cria a categoria no dicionario vendas_por_categoria e colocar o valor calculado como valor
    return vendas_por_categoria
# Return acaba a função e entrega vendas_por_categoria - que é dicionario com todas categorias como chave e total de vendas como valor para cada uma


def main():
    # ultima função. Não tem paramentros, porque ela simplesmente reune os dados das funções anteriores
    nome_arquivo = "vendas.csv"
    # Criou variavel com nome do arquivo para facilitar o caminho

    dados_brutos = ler_csv(nome_arquivo)
    dados_processados = processar_dados(dados_brutos)
    vendas_categoria = calcular_vendas_categoria(dados_processados)
    # dados_brutos = ler_csv(nome_arquivo)
    # dados_processados = processar_dados(dados_brutos)
    # vendas_categoria = calcular_vendas_categoria(dados_processados)

    for categoria, total in vendas_categoria.items():
        # Criou loop for para imprimir cada categoria o seu valor total
        #    for categoria, total in vendas_categoria.items():
        #         print(f"{categoria}: R${total}")
        print(f"{categoria}: R${total}")


if __name__ == "__main__":
    main()
    # print(processar_dados(ler_csv("vendas.csv")))