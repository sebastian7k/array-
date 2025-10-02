import os
os.system('cls' if os.name == 'nt' else 'clear')

notas=[]

for i in range(3):
    nota=float(input(f'Digite a {i+1}ª nota: '))
    notas.append(nota)
    
print("\nNotas digitadas: ")
for i in range(3):
    print(f'{i+1}ª nota: {notas[i]}')      
    