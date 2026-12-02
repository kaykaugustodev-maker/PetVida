
# Lista que armazenará as consultas em memória
consultas = []


def cadastrar_consulta(animais):
    print("\n===== CADASTRO DE CONSULTA =====")

    if not animais:
        print("\nNenhum animal cadastrado. Cadastre um animal primeiro.")
        return

    print("\n===== ANIMAIS CADASTRADOS =====")

    for animal in animais:
        print(
            f"ID: {animal['id']} | "
            f"Nome: {animal['nome']} | "
            f"Espécie: {animal['especie']}"
        )

    try:
        id_animal = int(input("\nDigite o ID do animal: "))
    except ValueError:
        print("\nErro: digite um ID válido!")
        return

    animal_encontrado = None

    for animal in animais:
        if animal["id"] == id_animal:
            animal_encontrado = animal
            break

    if animal_encontrado is None:
        print("\nErro: animal não encontrado!")
        return

    data = input("Data da consulta (DD/MM/AAAA): ").strip()
    horario = input("Horário da consulta (HH:MM): ").strip()
    veterinario = input("Nome do veterinário: ").strip()
    descricao = input("Motivo da consulta: ").strip()

    if not data or not horario or not veterinario or not descricao:
        print("\nErro: todos os campos são obrigatórios!")
        return

    nova_consulta = {
        "id": len(consultas) + 1,
        "id_animal": id_animal,
        "data": data,
        "horario": horario,
        "veterinario": veterinario,
        "descricao": descricao
    }

    consultas.append(nova_consulta)

    print("\nConsulta cadastrada com sucesso!")


def consultar_consultas(animais):
    print("\n===== CONSULTAS CADASTRADAS =====")

    if not consultas:
        print("\nNenhuma consulta cadastrada.")
        return

    for consulta in consultas:
        nome_animal = "Animal não encontrado"

        for animal in animais:
            if animal["id"] == consulta["id_animal"]:
                nome_animal = animal["nome"]
                break

        print("-" * 40)
        print(f"ID da consulta: {consulta['id']}")
        print(f"Animal: {nome_animal}")
        print(f"Data: {consulta['data']}")
        print(f"Horário: {consulta['horario']}")
        print(f"Veterinário: {consulta['veterinario']}")
        print(f"Motivo: {consulta['descricao']}")


def alterar_consulta():
    print("\n===== ALTERAÇÃO DE CONSULTA =====")

    if not consultas:
        print("\nNenhuma consulta cadastrada.")
        return

    try:
        id_consulta = int(input("Digite o ID da consulta: "))
    except ValueError:
        print("\nErro: digite um ID válido!")
        return

    for consulta in consultas:
        if consulta["id"] == id_consulta:

            print("\nConsulta encontrada!")
            print("Pressione ENTER para manter o dado atual.")

            data = input("Nova data: ").strip()
            horario = input("Novo horário: ").strip()
            veterinario = input("Novo veterinário: ").strip()
            descricao = input("Novo motivo: ").strip()

            if data:
                consulta["data"] = data

            if horario:
                consulta["horario"] = horario

            if veterinario:
                consulta["veterinario"] = veterinario

            if descricao:
                consulta["descricao"] = descricao

            print("\nConsulta alterada com sucesso!")
            return

    print("\nConsulta não encontrada!")


def excluir_consulta():
    print("\n===== EXCLUSÃO DE CONSULTA =====")

    if not consultas:
        print("\nNenhuma consulta cadastrada.")
        return

    try:
        id_consulta = int(input("Digite o ID da consulta: "))
    except ValueError:
        print("\nErro: digite um ID válido!")
        return

    for consulta in consultas:
        if consulta["id"] == id_consulta:

            confirmacao = input(
                f"Deseja realmente excluir a consulta de "
                f"{consulta['data']}? (s/n): "
            ).strip().lower()

            if confirmacao == "s":
                consultas.remove(consulta)
                print("\nConsulta excluída com sucesso!")
            else:
                print("\nExclusão cancelada.")

            return

    print("\nConsulta não encontrada!")
