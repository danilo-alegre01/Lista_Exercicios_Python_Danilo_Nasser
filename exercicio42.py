alunos = {
    'Danilo': [10,9,10],
    'Nasser': [9, 7, 10]
}


for aluno, notas in alunos.items():
    media = 0
    for nota in notas:
        media+=nota 
        
    media = media / 3
        
    print(f'Aluno:', aluno, 'Media:', media)