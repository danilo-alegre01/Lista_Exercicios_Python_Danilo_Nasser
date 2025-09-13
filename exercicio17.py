palavras = ["casa", "carro", "mesa", "livro", "porta"]

palavras_ao_contrario = []

for palavra in palavras: 
    
    palavras_ao_contrario.append(palavra[::-1])
    
print(f"Lista original: {palavras}")
print(f"lista ao contrario: {palavras_ao_contrario}")