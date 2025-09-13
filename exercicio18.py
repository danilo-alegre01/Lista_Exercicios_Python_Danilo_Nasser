numeros = [10, 2, 5, 8, 2, 9, 10, 5, 7, 3, 1, 9, 10, 4, 3]

lista_unica = []

for numero in numeros:
 
  if numero not in lista_unica:
    
    lista_unica.append(numero)

print(f"Lista original: {numeros}")
print(f"Lista com valores únicos: {lista_unica}")