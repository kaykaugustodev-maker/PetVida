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