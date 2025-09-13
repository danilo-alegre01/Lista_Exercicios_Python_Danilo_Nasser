nomes = ["Nasser", "Danilo", "Ana", "Joao", "Ze"]

nomes_grandes = []

for nome in nomes:
    
    if len(nome) > 5:
        
        nomes_grandes.append(nome)
    

print(f"Lista de nomes: {nomes}")
print(f"Lista de nomes com de 5 letras: {nomes_grandes}")