lista = [1,2,3,4,5,6,7,8,9,10]
maior = lista[0]
for num in lista:
	if num > maior:
		maior = num

print('Maior numero:', maior)