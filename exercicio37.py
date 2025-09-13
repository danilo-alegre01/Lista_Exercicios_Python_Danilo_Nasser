cursos = {
    'Curso em video': 'JavaScript',
    'Alura': 'JAVA',
    'EBAC': 'PHP',
    'Udemy': 'Python'
}

for curso, lin in cursos.items():
    if lin == 'Python':
        print(f'Curso de Python da', curso)