lista = ["copo", "gato", "sol", "chuva", "oculos", "mar"]

lista_filtrada = []


for palavra in lista:
  
  if 'a' not in palavra.lower():
   
    lista_filtrada.append(palavra)


print(f"Lista original: {lista}")
print(f"Lista sem a letra A: {lista_filtrada}")