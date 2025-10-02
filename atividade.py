import os
os.system('cls' if os.name == 'nt' else 'clear')

numeros=[]

QUANTIDADE = 5

print(f'Digite {QUANTIDADE} números: ')
for i in range(QUANTIDADE):
    numero = float(input(f'Digite o {i+1}º numero: '))
    numeros.append(numero)
    
    
menor = min(numeros)
maior = max(numeros)

for i in range(QUANTIDADE):
    print(f'{i+1}º numero: {numeros[i]}')
    
print(f'\nO maior número é: {maior}')
print(f'O menor número é: {menor}')

