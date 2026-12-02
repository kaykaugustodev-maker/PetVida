# Lista que armazenará os produtos em memória
produtos = []


def cadastrar_produto():
    print("\n===== CADASTRO DE PRODUTO =====")

    nome = input("Nome do produto: ").strip()
    categoria = input("Categoria: ").strip()
    quantidade = input("Quantidade em estoque: ").strip()
    preco = input("Preço unitário: ").strip()

    if not nome or not categoria or not quantidade or not preco:
        print("\nErro: todos os campos são obrigatórios!")
        return

    for produto in produtos:
        if produto["nome"].lower() == nome.lower():
            print("\nErro: produto já cadastrado!")
            return

    try:
        quantidade = int(quantidade)

        if quantidade < 0:
            print("\nErro: a quantidade não pode ser negativa!")
            return

    except ValueError:
        print("\nErro: a quantidade deve ser um número inteiro!")
        return

    try:
        preco = float(preco.replace(",", "."))

        if preco <= 0:
            print("\nErro: o preço deve ser maior que zero!")
            return

    except ValueError:
        print("\nErro: digite um preço válido!")
        return

    novo_produto = {
        "id": max((produto["id"] for produto in produtos), default=0) + 1,
        "nome": nome,
        "categoria": categoria,
        "quantidade": quantidade,
        "preco": preco
    }

    produtos.append(novo_produto)

    print("\nProduto cadastrado com sucesso!")

def consultar_produtos():
    print("\n===== PRODUTOS EM ESTOQUE =====")

    if not produtos:
        print("\nNenhum produto cadastrado.")
        return

    for produto in produtos:
        print(f"\nID: {produto['id']}")
        print(f"Nome: {produto['nome']}")
        print(f"Categoria: {produto['categoria']}")
        print(f"Quantidade: {produto['quantidade']}")
        print(f"Preço: R$ {produto['preco']:.2f}")

        if produto["quantidade"] <= 5:
            print("ATENÇÃO: Estoque baixo!")

def alterar_produto():
    print("\n===== ALTERAR PRODUTO =====")

    if not produtos:
        print("\nNenhum produto cadastrado.")
        return

    consultar_produtos()

    try:
        id_produto = int(input("\nDigite o ID do produto que deseja alterar: "))
    except ValueError:
        print("\nErro: digite um ID válido!")
        return

    produto_encontrado = None

    for produto in produtos:
        if produto["id"] == id_produto:
            produto_encontrado = produto
            break

    if produto_encontrado is None:
        print("\nErro: produto não encontrado!")
        return

    print("\nPressione ENTER para manter o valor atual.")

    nome = input(f"Novo nome ({produto_encontrado['nome']}): ").strip()
    categoria = input(f"Nova categoria ({produto_encontrado['categoria']}): ").strip()
    quantidade = input(f"Nova quantidade ({produto_encontrado['quantidade']}): ").strip()
    preco = input(f"Novo preço ({produto_encontrado['preco']:.2f}): ").strip()

    if nome:
        for produto in produtos:
            if produto["id"] != id_produto and produto["nome"].lower() == nome.lower():
                print("\nErro: já existe outro produto com esse nome!")
                return

        produto_encontrado["nome"] = nome

    if categoria:
        produto_encontrado["categoria"] = categoria

    if quantidade:
        try:
            nova_quantidade = int(quantidade)

            if nova_quantidade < 0:
                print("\nErro: a quantidade não pode ser negativa!")
                return

            produto_encontrado["quantidade"] = nova_quantidade

        except ValueError:
            print("\nErro: a quantidade deve ser um número inteiro!")
            return

    if preco:
        try:
            novo_preco = float(preco.replace(",", "."))

            if novo_preco <= 0:
                print("\nErro: o preço deve ser maior que zero!")
                return

            produto_encontrado["preco"] = novo_preco

        except ValueError:
            print("\nErro: digite um preço válido!")
            return

    print("\nProduto alterado com sucesso!")

def excluir_produto():
    print("\n===== EXCLUIR PRODUTO =====")

    if not produtos:
        print("\nNenhum produto cadastrado.")
        return

    consultar_produtos()

    try:
        id_produto = int(input("\nDigite o ID do produto que deseja excluir: "))
    except ValueError:
        print("\nErro: digite um ID válido!")
        return

    produto_encontrado = None

    for produto in produtos:
        if produto["id"] == id_produto:
            produto_encontrado = produto
            break

    if produto_encontrado is None:
        print("\nErro: produto não encontrado!")
        return

    confirmacao = input(
        f"Deseja realmente excluir {produto_encontrado['nome']}? (s/n): "
    ).strip().lower()

    if confirmacao == "s":
        produtos.remove(produto_encontrado)
        print("\nProduto excluído com sucesso!")
    else:
        print("\nExclusão cancelada.")