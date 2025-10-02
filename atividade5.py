import os 
os.system('cls' if os.name == 'nt' else 'clear')

# Crie um algoritmo que receba do usuário valores 
# e armazene em um vetor 5 números,
# caso seja informado um valor negativo,
# atribua o valor 0.
# - Liste os valores do vetor.

vetor = []

QUANTIDADE = 5

for i in range(QUANTIDADE):
    valor = float(input(f"Digite o {i+1}º valor: "))
    if valor < 0:
        valor = 0
    vetor.append(valor)
print("\nValores do vetor: ")
for i in range(QUANTIDADE):
    print(f'{i+1}º valor: {vetor[i]}')