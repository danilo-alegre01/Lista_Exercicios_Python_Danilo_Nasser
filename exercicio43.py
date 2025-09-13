frase = 'Python e uma boa linguagem'

frequencia = {}

for letra in frase:
    if letra in frequencia:
        frequencia[letra]+=1
    else:
        frequencia[letra] = 1
        
print(frequencia)