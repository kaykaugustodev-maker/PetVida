
def gerar_relatorio_geral(clientes, animais, consultas, funcionarios, produtos, vendas):
    print("\n========== RELATÓRIO GERAL PETVIDA ==========")

    print(f"\nTotal de clientes cadastrados: {len(clientes)}")
    print(f"Total de animais cadastrados: {len(animais)}")
    print(f"Total de consultas registradas: {len(consultas)}")
    print(f"Total de funcionários cadastrados: {len(funcionarios)}")
    print(f"Total de produtos no estoque: {len(produtos)}")
    print(f"Total de vendas realizadas: {len(vendas)}")

    quantidade_estoque = sum(
        produto["quantidade"] for produto in produtos
    )

    faturamento = sum(
        venda["valor_total"] for venda in vendas
    )

    print(f"\nQuantidade total de itens em estoque: {quantidade_estoque}")
    print(f"Faturamento total das vendas: R$ {faturamento:.2f}")

    print("\n============================================")
