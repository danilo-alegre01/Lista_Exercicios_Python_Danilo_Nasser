palavras = ["Casa", "Lava", "Papel", "Vaso", "Roubo", "Perola", "Lixo"]

contador_p = 0

for palavra in palavras:

  if palavra.lower().startswith('p'):
   
    contador_p += 1

print(f"Lista de palavras: {palavras}")
print(f"A quantidade de strings que começam com a letra 'P' é: {contador_p}")