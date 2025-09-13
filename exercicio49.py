paises = {
    'Brasil': {
        'capital': 'Brasília',
        'população': 212000000
    },
    'Japão': {
        'capital': 'Tóquio',
        'população': 124000000
    },
    'Itália': {
        'capital': 'Roma',
        'população': 58000000
    },
    'Egito': {
        'capital': 'Cairo',
        'população': 116000000
    }
}

print("--- Capitais encontradas com laços aninhados ---")

for pais, info in paises.items():
  
  for chave, valor in info.items():
   
    if chave == 'capital':
      
      print(f"A capital de {pais} é: {valor}")