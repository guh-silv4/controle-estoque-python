def cadastrar_produto():
   
    nome = input('Nome do produto: ')
    quantidade = int(input('Quantidade: '))
    preco = float(input('Preco: '))

    produto = {
         'nome': nome,
         'quantidade' : quantidade,
         'preco': preco
     }

    estoque.append(produto)
    print('Produto cadastrado com sucesso!')
    input('pressione "Enter" para voltar ao menu: ')


