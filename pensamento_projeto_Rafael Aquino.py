'''
um bloco de comentarios
>PO (como dono negocio) preciso de um sistema de vendas de hamburguer para que eu possa vender e lucrar

>QA (como cliente) preciso de um sistema facil de compras para que eu possa comprar de forma pratica

>tech (como progamador) quero um sistema que eu possa implementar funcionalidades basicas para atender o cliente 
de forma pratica 

>dev (como programador) quero um sistema facil e pratico de compras para minha hamburgueria para implementar as
funcionalidades a interface do sistema

>UX (como designer de experiencia do usuario) quero um sistema pratico e facil de usar para que o cliente possa comprar
 de forma pratica e rapida

>IA (como inteligencia artificial) quero um sistema de vendas de hamburguer para que o cliente possa comprar de forma pratica e rapida

'''

#  

while True:
    print('-' * 48 + '\n')
    print('Bem-vindo ao sistema de vendas de hambúrguer!\n')
    print('Digite o que deseja fazer\n')
    print('1 - Cadastrar produto')
    print('2 - Listar produto')
    print('3 - Realizar venda')
    print('0 - Sair')
    print('-----------------------------------------------\n')

opção = input('Digite a opção desejada: ')

if opção == '1':
    print('Cadastrando produto...\n')
    nome_produto = input('Digite o nome do produto: ')
    preco_produto = float(input('Digite o preço do produto: '))
    validade_produto = input('Digite a validade do produto: ')
    print(f'Produto {nome_produto} cadastrado com sucesso!\n') 

while True:
    print('-' * 48 + '\n')
    print('Bem-vindo ao sistema de vendas da hamburgueria!\n')
    print('Digite o que deseja fazer\n')
    print('1 - Cadastrar produto')
    print('2 - Listar produto')
    print('3 - Realizar venda')
    print('0 - Sair')
    print('-----------------------------------------------\n')

    opção = input('Digite a opção desejada: ')

    if opção == '1':

        print('Cadastrando produto...\n')
        nome_produto = input('Digite o nome do produto: ')
        preco_produto = float(input('Digite o preço do produto: '))
        validade_produto = input('Digite a validade do produto: ')
        descrição_produto = input('Digite a descrição do produto: ')
        print(f'Produto {nome_produto} cadastrado com sucesso!\n')
        
    elif opção == '2':
    
       print('Listando produtos...\n')
    # Aqui você pode adicionar a lógica para listar os produtos cadastrados