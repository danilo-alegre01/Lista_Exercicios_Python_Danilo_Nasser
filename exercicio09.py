lista = [1,2,3,4,5,6,7,8,9,10]
menor = lista[0]
for num in lista:
	if num < menor:
		menor = num

print('Menor numero:', menor)