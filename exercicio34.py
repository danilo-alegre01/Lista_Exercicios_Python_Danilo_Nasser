produtos = {
    'Playstation 5': 3540,
    'RTX 4090': 2300,
    'Shampoo NIVEA Man CR7': 35,
    'Controle TV': 25,
    'Mochila': 100
}

total = 0

for compra in produtos.values():
    total+=compra

print(f'O total da compra foi:', total)