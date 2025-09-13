pessoas = {
    'Danilo Alegre': 18,
    'CR7': 39,
    'Nasser Jose': 12,
    'Bolsonaro': 67,
    'Nego Ney': 29
}

nova = []

for nome, idade in pessoas.items():
    if idade > 30:
        nova.append(nome)

print(nova)