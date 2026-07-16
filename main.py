estoque = []

menu = """
========================
     MENU ESTOQUE
========================
1 - Adicionar produto
2 - Listar produtos
3 - Atualizar produto
4 - Remover produto
5 - Sair
========================
"""


def cadastrar_produto():

    nome = input("Nome do produto: ")
    quantidade = int(input("Quantidade: "))
    preco = float(input("Preço: "))

    produto = {
        "nome": nome,
        "quantidade": quantidade,
        "preco": preco
    }

    estoque.append(produto)
    print("\nProduto cadastrado com sucesso!")
    input('Pressione "Enter" para voltar ao menu...')


def listar_produtos():

    if not estoque:
        print("\nNenhum produto cadastrado.")
        resposta = input("Deseja cadastrar um produto agora? (S/N): ")

        if resposta.upper() == "S":
            cadastrar_produto()
        else:
            input('Pressione "Enter" para voltar ao menu...')
        return

    print("\n========== ESTOQUE ==========")

    for produto in estoque:

        print(f"Nome: {produto['nome']}")
        print(f"Quantidade: {produto['quantidade']}")
        print(f"Preço: R$ {produto['preco']:.2f}")
        print("-" * 30)

    input('Pressione "Enter" para voltar ao menu...')


def atualizar_produto():

    if not estoque:
        print("\nNenhum produto cadastrado.")
        input('Pressione "Enter" para voltar ao menu...')
        return

    produto_procurado = input("Qual produto deseja atualizar? ")

    encontrou = False

    for produto in estoque:

        if produto["nome"].lower() == produto_procurado.lower():

            encontrou = True

            print("\nDigite os novos dados:")

            nome = input("Nome: ")
            quantidade = int(input("Quantidade: "))
            preco = float(input("Preço: "))

            produto["nome"] = nome
            produto["quantidade"] = quantidade
            produto["preco"] = preco

            print("\nProduto atualizado com sucesso!")
            input('Pressione "Enter" para voltar ao menu ')
            break

    if not encontrou:
        print("\nProduto não encontrado.")
        input('Pressione "Enter" para voltar ao menu ')


def remover_produto():

    if not estoque:
        print("\nNenhum produto cadastrado.")
        input('Pressione "Enter" para voltar ao menu ')
        return

    produto_procurado = input("Qual produto deseja remover? ")

    encontrou = False

    for indice, produto in enumerate(estoque):

        if produto["nome"].lower() == produto_procurado.lower():

            encontrou = True

            del estoque[indice]

            print("\nProduto removido com sucesso!")
            input('Pressione "Enter" para voltar ao menu ')
            break

    if not encontrou:
        print("\nProduto não encontrado.")
        input('Pressione "Enter" para voltar ao menu ')


while True:

    print(menu)

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_produto()

    elif opcao == "2":
        listar_produtos()

    elif opcao == "3":
        atualizar_produto()

    elif opcao == "4":
        remover_produto()

    elif opcao == "5":
        print("\nObrigado por utilizar o sistema!")
        break

    else:
        print("\nOpção inválida!")
        input('Pressione "Enter" para voltar ao menu ')