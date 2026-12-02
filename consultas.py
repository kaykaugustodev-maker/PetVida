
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
