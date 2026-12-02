
# Lista que armazenará os clientes em memória
clientes = []


def cadastrar_cliente():
    print("\n===== CADASTRO DE CLIENTE =====")

    nome = input("Nome completo: ").strip()
    cpf = input("CPF (somente números): ").strip()
    telefone = input("Telefone: ").strip()
    endereco = input("Endereço: ").strip()

    if not nome or not cpf or not telefone or not endereco:
        print("\nErro: todos os campos são obrigatórios!")
        return

    if not cpf.isdigit() or len(cpf) != 11:
        print("\nErro: CPF deve conter 11 números!")
        return

    for cliente in clientes:
        if cliente["cpf"] == cpf:
            print("\nErro: CPF já cadastrado!")
            return

    novo_cliente = {
        "id": len(clientes) + 1,
        "nome": nome,
        "cpf": cpf,
        "telefone": telefone,
        "endereco": endereco
    }

    clientes.append(novo_cliente)

    print("\nCliente cadastrado com sucesso!")

def consultar_clientes():
    print("\n===== CLIENTES CADASTRADOS =====")

    if not clientes:
        print("\nNenhum cliente cadastrado.")
        return

    for cliente in clientes:
        print("-" * 35)
        print(f"ID: {cliente['id']}")
        print(f"Nome: {cliente['nome']}")
        print(f"CPF: {cliente['cpf']}")
        print(f"Telefone: {cliente['telefone']}")
        print(f"Endereço: {cliente['endereco']}")

def alterar_cliente():
    print("\n===== ALTERAÇÃO DE CLIENTE =====")

    cpf = input("Digite o CPF do cliente: ").strip()

    for cliente in clientes:
        if cliente["cpf"] == cpf:

            print(f"\nCliente encontrado: {cliente['nome']}")
            print("Pressione ENTER para manter o dado atual.")

            nome = input("Novo nome: ").strip()
            telefone = input("Novo telefone: ").strip()
            endereco = input("Novo endereço: ").strip()

            if nome:
                cliente["nome"] = nome

            if telefone:
                cliente["telefone"] = telefone

            if endereco:
                cliente["endereco"] = endereco

            print("\nCliente alterado com sucesso!")
            return

    print("\nCliente não encontrado!")

def excluir_cliente():
    print("\n===== EXCLUSÃO DE CLIENTE =====")

    cpf = input("Digite o CPF do cliente: ").strip()

    for cliente in clientes:
        if cliente["cpf"] == cpf:

            confirmacao = input(
                f"Deseja realmente excluir {cliente['nome']}? (s/n): "
            ).strip().lower()

            if confirmacao == "s":
                clientes.remove(cliente)
                print("\nCliente excluído com sucesso!")
            else:
                print("\nExclusão cancelada.")

            return

    print("\nCliente não encontrado!")

