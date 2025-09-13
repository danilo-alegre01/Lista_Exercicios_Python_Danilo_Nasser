frutas = {
    'Banana': 'Amarela',
    'Maçã': 'Vermelha',
    'Uva': 'Roxa',
    'Laranja': 'Laranja',
    'Limão': 'Verde'
}

nova = {'Melancia': 'Verde e vermelho'}

for fruta, cor in nova.items():
    frutas[fruta] = cor
    
print(frutas)


