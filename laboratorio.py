import csv
caminho_arquivo = "vendas.csv"

with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
    leitor = list(csv.DictReader(arquivo))

# print(leitor)

categorias = {}
for item in leitor:
    categoria = item['Categoria']
    if categoria not in categorias:
        categorias[categoria] = []
    categorias[categoria].append(item)

# print(categorias)

vendas_categoria = {}
for categoria, itens in categorias.items():
    if categoria not in vendas_categoria:
        vendas_categoria[categoria] = 0
    for item in itens:
        total_venda = int(item['Quantidade']) * int(item['Venda'])
        vendas_categoria[categoria] += total_venda
print(vendas_categoria)