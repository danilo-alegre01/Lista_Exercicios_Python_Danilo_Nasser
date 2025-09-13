lista = [
    {
        'titulo': 'Dom Casmurro',
        'autor': 'Machado de Assis'
    },
    {
        'titulo': 'Dexter',
        'autor': 'Jeff Lindsay'
    },
    {
        'titulo': 'Memórias Póstumas de Brás Cubas',
        'autor': 'Machado de Assis'
    }
]


for livro in lista:
    if livro['autor'] == 'Machado de Assis':
        print(livro['titulo'])