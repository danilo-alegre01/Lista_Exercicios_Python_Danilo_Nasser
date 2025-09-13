produtos = [
    {
        'nome': 'Notebook Gamer',
        'preço': 5500.00,
        'disponível': True
    },
]

for produto in produtos:
 
  if produto['disponível']:  
    print(f"O produto '{produto['nome']}' está disponível")
  else:  
    print(f"O produto '{produto['nome']}' está indisponível")