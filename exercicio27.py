numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(f"Lista ordenada: {numeros}")

indice1 = len(numeros) // 2 - 1
indice2 = len(numeros) // 2

valor1_encontrado = 0
valor2_encontrado = 0

for i, valor in enumerate(numeros):
  
  if i == indice1:
    valor1_encontrado = valor
  if i == indice2:
    valor2_encontrado = valor

mediana_com_for = (valor1_encontrado + valor2_encontrado) / 2

print(f"Valores encontrados pelo laço: {valor1_encontrado} e {valor2_encontrado}")
print(f"A mediana da lista é: {mediana_com_for}")
