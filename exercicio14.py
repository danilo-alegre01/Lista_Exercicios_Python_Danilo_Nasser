lista = [1,2,3,4,5,6,7,8,10,51]
num = 0
while num < len(lista):
    print(lista[num])
    if lista[num] > 50:
        print(f'Numero maior que 50:', lista[num])
    num+=1