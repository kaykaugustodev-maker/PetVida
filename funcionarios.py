
# Lista que armazenará os funcionários em memória
funcionarios = []


def cadastrar_funcionario():
    print("\n===== CADASTRO DE FUNCIONÁRIO =====")

    nome = input("Nome completo: ").strip()
    cpf = input("CPF (somente números): ").strip()
    telefone = input("Telefone: ").strip()
    cargo = input("Cargo: ").strip()
    salario = input("Salário: ").strip()

    if not nome or not cpf or not telefone or not cargo or not salario:
        print("\nErro: todos os campos são obrigatórios!")
        return

    if not cpf.isdigit() or len(cpf) != 11:
        print("\nErro: CPF deve conter 11 números!")
        return

    for funcionario in funcionarios:
        if funcionario["cpf"] == cpf:
            print("\nErro: CPF já cadastrado!")
            return

    try:
        salario = float(salario.replace(",", "."))

        if salario <= 0:
            print("\nErro: o salário deve ser maior que zero!")
            return

    except ValueError:
        print("\nErro: digite um salário válido!")
        return

    novo_funcionario = {
        "id": len(funcionarios) + 1,
        "nome": nome,
        "cpf": cpf,
        "telefone": telefone,
        "cargo": cargo,
        "salario": salario
    }

    funcionarios.append(novo_funcionario)

    print("\nFuncionário cadastrado com sucesso!")


def consultar_funcionarios():
    print("\n===== FUNCIONÁRIOS CADASTRADOS =====")

    if not funcionarios:
        print("\nNenhum funcionário cadastrado.")
        return

    for funcionario in funcionarios:
        print("-" * 40)
        print(f"ID: {funcionario['id']}")
        print(f"Nome: {funcionario['nome']}")
        print(f"CPF: {funcionario['cpf']}")
        print(f"Telefone: {funcionario['telefone']}")
        print(f"Cargo: {funcionario['cargo']}")
        print(f"Salário: R$ {funcionario['salario']:.2f}")
