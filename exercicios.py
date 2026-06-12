from typing import List


# Exercício 1: Calcular Média de Valores em uma Lista
# A função recebe uma lista de números e retorna a média deles.
def calcular_media(valores: List[float]) -> float:
    return sum(valores) / len(valores)


# Exercício 2: Filtrar Dados Acima de um Limite
# A função recebe uma lista e um limite, e retorna apenas os valores maiores que o limite.
def filtrar_acima_de(valores: List[float], limite: float) -> List[float]:
    pass


# Exercício 3: Contar Valores Únicos em uma Lista
# A função recebe uma lista de inteiros e retorna quantos valores distintos ela contém.
def contar_valores_unicos(lista: List[int]) -> int:
    pass


# Exercício 4: Converter Celsius para Fahrenheit
# A função recebe uma lista de temperaturas em Celsius e retorna uma nova lista em Fahrenheit.
# Fórmula: F = (9/5) * C + 32
def celsius_para_fahrenheit(temperaturas_celsius: List[float]) -> List[float]:
    pass


# Exercício 5: Calcular Desvio Padrão de uma Lista
# A função recebe uma lista de números e retorna o desvio padrão.
# Fórmula: raiz_quadrada( soma( (x - media)^2 ) / n )
def calcular_desvio_padrao(valores: List[float]) -> float:
    pass


# Exercício 6: Encontrar Valores Ausentes em uma Sequência
# A função recebe uma lista de inteiros (com lacunas) e retorna os valores que estão faltando
# entre o mínimo e o máximo da sequência.
def encontrar_valores_ausentes(sequencia: List[int]) -> List[int]:
    pass


# --- Testes manuais (rode este arquivo para verificar suas respostas) ---
if __name__ == "__main__":
    print("=== Exercício 1: Média ===")
    print(calcular_media([10, 20, 30]))           # Esperado: 20.0

    print("\n=== Exercício 2: Filtrar acima de ===")
    print(filtrar_acima_de([1, 5, 3, 8, 2], 4))  # Esperado: [5, 8]

    print("\n=== Exercício 3: Valores únicos ===")
    print(contar_valores_unicos([1, 2, 2, 3, 3])) # Esperado: 3

    print("\n=== Exercício 4: Celsius → Fahrenheit ===")
    print(celsius_para_fahrenheit([0, 100]))       # Esperado: [32.0, 212.0]

    print("\n=== Exercício 5: Desvio padrão ===")
    print(calcular_desvio_padrao([2, 4, 4, 4, 5, 5, 7, 9]))  # Esperado: ~2.0

    print("\n=== Exercício 6: Valores ausentes ===")
    print(encontrar_valores_ausentes([1, 2, 4, 6]))  # Esperado: [3, 5]
