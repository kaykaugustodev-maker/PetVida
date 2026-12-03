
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
    consultas,
    cadastrar_consulta,
    consultar_consultas,
    alterar_consulta,
    excluir_consulta
)

from funcionarios import (
    funcionarios,
    cadastrar_funcionario,
    consultar_funcionarios,
    alterar_funcionario,
    excluir_funcionario
)

from estoque import (
    produtos,
    cadastrar_produto,
    consultar_produtos,
    alterar_produto,
    excluir_produto
)

from vendas import (
    vendas,
    cadastrar_venda,
    consultar_vendas
)

from relatorios import gerar_relatorio_geral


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

        opcao = input("\nEscolha uma opção: ")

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
            print("\nOpção inválida!")


def menu_consultas():
    while True:
        print("\n===== GESTÃO DE CONSULTAS =====")
        print("1 - Cadastrar consulta")
        print("2 - Consultar consultas")
        print("3 - Alterar consulta")
        print("4 - Excluir consulta")
        print("0 - Voltar ao menu principal")

        opcao = input("\nEscolha uma opção: ")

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
            print("\nOpção inválida!")


def menu_funcionarios():
    while True:
        print("\n===== GESTÃO DE FUNCIONÁRIOS =====")
        print("1 - Cadastrar funcionário")
        print("2 - Consultar funcionários")
        print("3 - Alterar funcionários")
        print("4 - Excluir funcionários")
        print("0 - Voltar ao menu principal")

        opcao = input("\nEscolha uma opção: ")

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
            print("\nOpção inválida!")


def menu_estoque():
    while True:
        print("\n===== GESTÃO DE ESTOQUE =====")
        print("1 - Cadastrar produto")
        print("2 - Consultar produtos")
        print("3 - Alterar produto")
        print("4 - Excluir produto")
        print("0 - Voltar ao menu principal")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            consultar_produtos()
        elif opcao == "3":
            alterar_produto()
        elif opcao == "4":
            excluir_produto()
        elif opcao == "0":
            break
        else:
            print("\nOpção inválida!")


def menu_vendas():
    while True:
        print("\n===== GESTÃO DE VENDAS =====")
        print("1 - Registrar venda")
        print("2 - Consultar histórico de vendas")
        print("0 - Voltar ao menu principal")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            cadastrar_venda(produtos)
        elif opcao == "2":
            consultar_vendas()
        elif opcao == "0":
            break
        else:
            print("\nOpção inválida!")


def exibir_menu():
    print("\n================================")
    print("       SISTEMA PETVIDA")
    print("================================")
    print("1 - Clientes e Animais")
    print("2 - Consultas")
    print("3 - Funcionários")
    print("4 - Estoque")
    print("5 - Vendas")
    print("6 - Relatórios")
    print("0 - Sair")
    print("================================")


def iniciar_sistema():
    while True:
        exibir_menu()

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            menu_clientes_animais()
        elif opcao == "2":
            menu_consultas()
        elif opcao == "3":
            menu_funcionarios()
        elif opcao == "4":
            menu_estoque()
        elif opcao == "5":
            menu_vendas()
        elif opcao == "6":
            gerar_relatorio_geral(
                clientes,
                animais,
                consultas,
                funcionarios,
                produtos,
                vendas
            )
        elif opcao == "0":
            print("\nObrigado por utilizar o PetVida!")
            break
        else:
            print("\nOpção inválida!")


iniciar_sistema()
