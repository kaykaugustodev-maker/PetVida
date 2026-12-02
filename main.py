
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
            print("\nÁrea de Clientes e Animais em desenvolvimento!")

        elif opcao == "2":
            print("\nÁrea de Consultas em desenvolvimento!")

        elif opcao == "3":
            print("\nÁrea de Funcionários em desenvolvimento!")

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
