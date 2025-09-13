numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"Lista original: {numeros}")

lista_decrescente = sorted(numeros, reverse=True)

print("\nImprimindo os números em ordem decrescente:")

for numero in lista_decrescente:
  print(numero)
  
