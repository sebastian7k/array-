import os 
os.system('cls' if os.name == 'nt' else 'clear')
vetor_numeros = []
negativos= 0
sum_positivos = 0

for i in range(5):
    numero=float(input(f'Digite o {i+1}º número: '))
    vetor_numeros.append(numero)
    if numero < 0:
        negativos += 1
    else:
        sum_positivos += numero
print(f'Quantidade de números negativos: {negativos}')
print(f'´Soma dos números positivos: {sum_positivos}')