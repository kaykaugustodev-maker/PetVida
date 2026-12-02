
from clientes import (
    clientes,
    cadastrar_cliente,
    consultar_clientes,
    alterar_cliente,
    excluir_cliente
)

from animais import (
    animais,
    cadastrar_animal,
    consultar_animais,
    alterar_animal,
    excluir_animal
)

from consultas import (
    cadastrar_consulta,
    consultar_consultas,
    alterar_consulta,
    excluir_consulta
)

from funcionarios import (
    cadastrar_funcionario,
    consultar_funcionarios,
    alterar_funcionario,
    excluir_funcionario
)


def menu_clientes_animais():
    while True:
        print("\n===== CLIENTES E ANIMAIS =====")
        print("1 - Cadastrar cliente")
        print("2 - Consultar clientes")
        print("3 - Alterar cliente")
        print("4 - Excluir cliente")
        print("5 - Cadastrar animal")
        print("6 - Consultar animais")
        print("7 - Alterar animal")
        print("8 - Excluir animal")
        print("0 - Voltar ao menu principal")

        opcao = input("\nDigite a opção desejada: ")

        if opcao == "1":
            cadastrar_cliente()
        elif opcao == "2":
            consultar_clientes()
        elif opcao == "3":
            alterar_cliente()
        elif opcao == "4":
            excluir_cliente()
        elif opcao == "5":
            cadastrar_animal(clientes)
        elif opcao == "6":
            consultar_animais(clientes)
        elif opcao == "7":
            alterar_animal()
        elif opcao == "8":
            excluir_animal()
        elif opcao == "0":
            break
        else:
            print("\nOpção inválida! Tente novamente.")


def menu_consultas():
    while True:
        print("\n===== GESTÃO DE CONSULTAS =====")
        print("1 - Cadastrar consulta")
        print("2 - Consultar consultas")
        print("3 - Alterar consulta")
        print("4 - Excluir consulta")
        print("0 - Voltar ao menu principal")

        opcao = input("\nDigite a opção desejada: ")

        if opcao == "1":
            cadastrar_consulta(animais)
        elif opcao == "2":
            consultar_consultas(animais)
        elif opcao == "3":
            alterar_consulta()
        elif opcao == "4":
            excluir_consulta()
        elif opcao == "0":
            break
        else:
            print("\nOpção inválida! Tente novamente.")


def menu_funcionarios():
    while True:
        print("\n===== GESTÃO DE FUNCIONÁRIOS =====")
        print("1 - Cadastrar funcionário")
        print("2 - Consultar funcionários")
        print("3 - Alterar funcionário")
        print("4 - Excluir funcionário")
        print("0 - Voltar ao menu principal")

        opcao = input("\nDigite a opção desejada: ")

        if opcao == "1":
            cadastrar_funcionario()
        elif opcao == "2":
            consultar_funcionarios()
        elif opcao == "3":
            alterar_funcionario()
        elif opcao == "4":
            excluir_funcionario()
        elif opcao == "0":
            break
        else:
            print("\nOpção inválida! Tente novamente.")


def exibir_menu():
    print("\n" + "=" * 45)
    print("                 PETVIDA")
    print("       SISTEMA DE GESTÃO VETERINÁRIA")
    print("=" * 45)

    print("\n1 - Gestão de Clientes e Animais")
    print("2 - Gestão de Consultas")
    print("3 - Gestão de Funcionários")
    print("4 - Gestão de Estoque")
    print("5 - Gestão de Vendas")
    print("6 - Relatórios Gerenciais")
    print("0 - Sair do Sistema")

    print("=" * 45)


def iniciar_sistema():
    while True:
        exibir_menu()

        opcao = input("Digite a opção desejada: ")

        if opcao == "1":
            menu_clientes_animais()
        elif opcao == "2":
            menu_consultas()
        elif opcao == "3":
            menu_funcionarios()
        elif opcao == "4":
            print("\nÁrea de Estoque em desenvolvimento!")
        elif opcao == "5":
            print("\nÁrea de Vendas em desenvolvimento!")
        elif opcao == "6":
            print("\nÁrea de Relatórios em desenvolvimento!")
        elif opcao == "0":
            print("\nObrigado por utilizar o sistema PetVida!")
            break
        else:
            print("\nOpção inválida! Tente novamente.")


iniciar_sistema()

