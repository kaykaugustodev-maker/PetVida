
# Lista que armazenará os animais em memória
animais = []


def cadastrar_animal(clientes):
    print("\n===== CADASTRO DE ANIMAL =====")

    if not clientes:
        print("\nNenhum cliente cadastrado. Cadastre um tutor primeiro.")
        return

    print("\n===== CLIENTES CADASTRADOS =====")

    for cliente in clientes:
        print(f"ID: {cliente['id']} | Nome: {cliente['nome']}")

    try:
        id_cliente = int(input("\nDigite o ID do tutor: "))
    except ValueError:
        print("\nErro: digite um ID válido!")
        return

    tutor = None

    for cliente in clientes:
        if cliente["id"] == id_cliente:
            tutor = cliente
            break

    if tutor is None:
        print("\nErro: tutor não encontrado!")
        return

    nome = input("Nome do animal: ").strip()
    especie = input("Espécie (cão, gato etc.): ").strip()
    raca = input("Raça: ").strip()
    idade = input("Idade do animal: ").strip()

    if not nome or not especie or not raca or not idade:
        print("\nErro: todos os campos são obrigatórios!")
        return

    try:
        idade = int(idade)

        if idade < 0:
            print("\nErro: a idade não pode ser negativa!")
            return

    except ValueError:
        print("\nErro: a idade deve ser um número inteiro!")
        return

    novo_animal = {
        "id": len(animais) + 1,
        "nome": nome,
        "especie": especie,
        "raca": raca,
        "idade": idade,
        "id_cliente": id_cliente
    }

    animais.append(novo_animal)

    print("\nAnimal cadastrado com sucesso!")


def consultar_animais(clientes):
    print("\n===== ANIMAIS CADASTRADOS =====")

    if not animais:
        print("\nNenhum animal cadastrado.")
        return

    for animal in animais:
        tutor = "Tutor não encontrado"

        for cliente in clientes:
            if cliente["id"] == animal["id_cliente"]:
                tutor = cliente["nome"]
                break

        print("-" * 35)
        print(f"ID: {animal['id']}")
        print(f"Nome: {animal['nome']}")
        print(f"Espécie: {animal['especie']}")
        print(f"Raça: {animal['raca']}")
        print(f"Idade: {animal['idade']} anos")
        print(f"Tutor: {tutor}")


def alterar_animal():
    print("\n===== ALTERAÇÃO DE ANIMAL =====")

    if not animais:
        print("\nNenhum animal cadastrado.")
        return

    try:
        id_animal = int(input("Digite o ID do animal: "))
    except ValueError:
        print("\nErro: digite um ID válido!")
        return

    for animal in animais:
        if animal["id"] == id_animal:

            print(f"\nAnimal encontrado: {animal['nome']}")
            print("Pressione ENTER para manter o dado atual.")

            nome = input("Novo nome: ").strip()
            especie = input("Nova espécie: ").strip()
            raca = input("Nova raça: ").strip()
            idade = input("Nova idade: ").strip()

            if idade:
                try:
                    nova_idade = int(idade)

                    if nova_idade < 0:
                        print("\nErro: a idade não pode ser negativa!")
                        return

                except ValueError:
                    print("\nErro: a idade deve ser um número inteiro!")
                    return

            if nome:
                animal["nome"] = nome

            if especie:
                animal["especie"] = especie

            if raca:
                animal["raca"] = raca

            if idade:
                animal["idade"] = nova_idade

            print("\nAnimal alterado com sucesso!")
            return

    print("\nAnimal não encontrado!")


def excluir_animal():
    print("\n===== EXCLUSÃO DE ANIMAL =====")

    if not animais:
        print("\nNenhum animal cadastrado.")
        return

    try:
        id_animal = int(input("Digite o ID do animal: "))
    except ValueError:
        print("\nErro: digite um ID válido!")
        return

    for animal in animais:
        if animal["id"] == id_animal:

            confirmacao = input(
                f"Deseja realmente excluir {animal['nome']}? (s/n): "
            ).strip().lower()

            if confirmacao == "s":
                animais.remove(animal)
                print("\nAnimal excluído com sucesso!")
            else:
                print("\nExclusão cancelada.")

            return

    print("\nAnimal não encontrado!")

