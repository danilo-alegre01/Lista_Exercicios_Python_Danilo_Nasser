lista = ['Maça', 'Banana', 'Melancia', 'Laranja', 'Acerola']

vogais = 0

for fruta in lista:
    vogalPalavra = 0
    for palavra in fruta:
        vogal = palavra.lower()
        if vogal == 'a':
            vogalPalavra+=1
        elif vogal == 'e':
            vogalPalavra+=1
        elif vogal == 'i':
            vogalPalavra+=1
        elif vogal == 'o':
            vogalPalavra+=1
        elif vogal == 'u':
            vogalPalavra+=1

    vogais += vogalPalavra

    print(f'Vogal na palavra', fruta, ':', vogalPalavra)


print(f'Total de vogais:', vogais)