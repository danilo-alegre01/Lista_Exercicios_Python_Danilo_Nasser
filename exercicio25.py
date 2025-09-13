lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] 

for numero in lista:
 
  for i in range(1, 11):
    
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")
    
  
  print() 