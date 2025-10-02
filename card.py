import os 
os.system('cls' if os.name == 'nt' else 'clear')

cardapio = [
    {"codigo":1, "prato":"Picanha",  "preço": 25.00},      
    {"codigo":2, "prato":"Lasanha", "preço": 20.00},
    {"codigo":3, "prato":"Strogonoff", "preço": 18.00},
    {"codigo":4, "prato":"Bife Acebolado", "preço":15.00},
    {"codigo":5, "prato":"Pão com ovo", "preço":5.00}
]
pedidos = []

while True:
    print('\nCardápio:')
    for item in cardapio:
        print(f"Código: {item['codigo']} - Prato: {item['prato']} - Preço: R${item['preço']:.2f}")
        
    escolha = int(input('\nDigite o código do prato que deseja pedir (0 para sair): '))
    if escolha == 0:
        break
    prato_encontrado = None
    for item in cardapio:
        if item['codigo'] == escolha:
            prato_encontrado = item
            break
    if prato_encontrado:
        pedidos.append(prato_encontrado)
        print(f"Você pediu: {prato_encontrado['prato']} - R${prato_encontrado['preço']:.2f}")
    else:
        print('Prato não encontrado. Tente novamente.')
            
    continuar = input('Deseja pedir mais algum prato? (s/n): ').lower()
    if continuar != 's':
        break

print('\n=====Resumo do pedido=====')
total = 0 
for pedido in pedidos:
    print(f'{pedido["prato"]} - R${pedido["preço"]:.2f}')
    total += pedido["preço"]
        
print(f'Total a pagar: R${total:.2f}')