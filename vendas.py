
# Lista que armazenará as vendas em memória
vendas = []


def cadastrar_venda(produtos):
    print("\n===== REGISTRO DE VENDA =====")

    if not produtos:
        print("\nNenhum produto cadastrado no estoque.")
        return

    print("\n===== PRODUTOS DISPONÍVEIS =====")

    for produto in produtos:
        print(
            f"ID: {produto['id']} | "
            f"Nome: {produto['nome']} | "
            f"Estoque: {produto['quantidade']} | "
            f"Preço: R$ {produto['preco']:.2f}"
        )

    try:
        id_produto = int(input("\nDigite o ID do produto: "))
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

    try:
        quantidade = int(input("Quantidade desejada: "))

        if quantidade <= 0:
            print("\nErro: a quantidade deve ser maior que zero!")
            return

        if quantidade > produto_encontrado["quantidade"]:
            print("\nErro: estoque insuficiente!")
            return

    except ValueError:
        print("\nErro: digite uma quantidade válida!")
        return

    valor_total = quantidade * produto_encontrado["preco"]

    nova_venda = {
        "id": max((venda["id"] for venda in vendas), default=0) + 1,
        "id_produto": id_produto,
        "nome_produto": produto_encontrado["nome"],
        "quantidade": quantidade,
        "valor_unitario": produto_encontrado["preco"],
        "valor_total": valor_total
    }

    vendas.append(nova_venda)

    produto_encontrado["quantidade"] -= quantidade

    print("\nVenda realizada com sucesso!")
    print(f"Produto: {produto_encontrado['nome']}")
    print(f"Quantidade: {quantidade}")
    print(f"Valor total: R$ {valor_total:.2f}")
    print(f"Estoque restante: {produto_encontrado['quantidade']}")

def consultar_vendas():
    print("\n===== HISTÓRICO DE VENDAS =====")

    if not vendas:
        print("\nNenhuma venda registrada.")
        return

    for venda in vendas:
        print(f"\nID da venda: {venda['id']}")
        print(f"Produto: {venda['nome_produto']}")
        print(f"Quantidade: {venda['quantidade']}")
        print(f"Valor unitário: R$ {venda['valor_unitario']:.2f}")
        print(f"Valor total: R$ {venda['valor_total']:.2f}")