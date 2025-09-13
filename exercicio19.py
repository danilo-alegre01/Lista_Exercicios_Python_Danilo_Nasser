numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

soma_pares = 0
contagem_pares = 0
lista_pares = []

for numero in numeros:
  
  if numero % 2 == 0:
    
    soma_pares = soma_pares + numero  
    
    contagem_pares = contagem_pares + 1 

    lista_pares.append(numero)

if contagem_pares > 0:
  media = soma_pares / contagem_pares
else:
  media = 0 

print(f"Lista original: {numeros}")
print(f"Números pares encontrados: {lista_pares}")
print(f"A média dos números pares é: {media}")
