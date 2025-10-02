import os
os.system('cls' if os.name == 'nt' else 'clear')

numeros=[]

QUANTIDADE = 6

print(f'Digite {QUANTIDADE} números: ')
for i in range(QUANTIDADE):
    numero = float(input(f'Digite o {i+1}º numero: '))
    numeros.append(numero)
    
    
pares = 0
impares = 0

for i in range(QUANTIDADE):
    print(f'{i+1}º numero: {numeros[i]}')
    if numeros[i] % 2 == 0:
        print(f'{numeros[i]} é par')
        pares += 1
    else:
        print(f'{numeros[i]} é ímpar') 
        impares += 1
    

print(f"Numeros pares: {pares}")
print(f"Números ímpares: {impares}")

