salarios = {
    'Ana': 3000.00,
    'Bruno': 4500.00,
    'Carlos': 2800.00,
    'Daniela': 5200.00,
    'Eduardo': 3500.00
}

print("Salários originais:")
print(salarios)
print()
print("Aumento de 10%...")


for funcionario in salarios:
  
  
  novo_salario = salarios[funcionario] * 1.10

  salarios[funcionario] = novo_salario
  
  print(f"Novo salário de {funcionario}: R$ {novo_salario:.2f}")
