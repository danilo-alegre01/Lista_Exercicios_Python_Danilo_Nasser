estoque_loja = {
    'Caneta': 25,
    'Caderno': 15,
    'Lápis': 8,
    'Borracha': 50,
    'Régua': 5,
    'Apontador': 9,
    'Mochila': 12
}

for produto, quantidade in estoque_loja.items():
  
  if quantidade < 10:
   
    print(f"Estoque baixo! Produto: {produto} - Quantidade: {quantidade}")