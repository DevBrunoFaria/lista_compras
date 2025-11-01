lista_compras = []

def adicionar_item(lista):
    nome = input('Nome do item: ')
    item = {
            "nome": nome,
            "quantidade": None,
            "valor_unitario": None,
            "checado": False
            }
    lista.append(item)
    print (f'Item {nome} adicionado com sucesso!\n')

def mostrar_lista(lista):
    if not lista:
        print ('A lista está vazia! \n')
        return
    for i, item in enumerate(lista, start=1):
        status = '✅' if item ['checado'] else '❌'
        if item ['checado']:
            print (f"{i}. {item['nome']} |Quantidade: {item['quantidade']} | Valor: R${item['valor_unitario']:.2f} | Checado: {status}")
        else:
            print (f"{i}. {item['nome']} | Checado: {status}")


        

while True:
    escolha = int (input('1 - Adicionar item \n 2 - Mostrar lista \n 3 - Checar item \n 4 - Mostrar total \n 5 - Sair \n'))

    if escolha == 1:
        adicionar_item(lista_compras)
    elif escolha == 2:
        mostrar_lista(lista_compras)
    elif escolha == 3:
        print ('Você escolheu Checar um item')
    elif escolha == 4:
        print ('Você escolheu mostrar o total')
    elif escolha == 5:
        print ('Você escolheu sair')
        break
    elif escolha < 1 or escolha > 5:
        print ('opção inválida')