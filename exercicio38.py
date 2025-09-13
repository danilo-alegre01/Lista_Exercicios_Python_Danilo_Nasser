cidades = {
    'Guaratinguetá': 121000,
    'Balneario': 149000,
    'Rio de Janeiro': 6718903,   
    'São Paulo': 12330000,      
    'Curitiba': 1963726
}

for cidade, pop in cidades.items():
    if pop > 1000000:
        print(f'Cidades com mais de um milhao:', cidade, '-', pop)
