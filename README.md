
# PetVida - Sistema de Gestão Veterinária

## Sobre o projeto

O PetVida é um sistema de gerenciamento para clínicas veterinárias, desenvolvido em Python. O projeto tem como finalidade facilitar a organização das atividades de uma clínica, permitindo o controle de clientes, animais, consultas, funcionários, estoque e vendas.

O sistema funciona por meio de um menu interativo no terminal, utilizando comandos de entrada e saída.

## Objetivo

Desenvolver uma aplicação em Python que auxilie no gerenciamento de uma clínica veterinária, aplicando conceitos de programação, modularização, funções, listas, estruturas condicionais e repetição.

## Funcionalidades

- Cadastro, consulta, alteração e exclusão de clientes.
- Cadastro, consulta, alteração e exclusão de animais.
- Associação dos animais aos seus respectivos tutores.
- Cadastro, consulta, alteração e exclusão de consultas.
- Cadastro, consulta, alteração e exclusão de funcionários.
- Cadastro, consulta, alteração e exclusão de produtos do estoque.
- Registro e consulta de vendas.
- Atualização automática do estoque após uma venda.
- Relatório geral com informações do sistema.

## Tecnologias utilizadas

- Python
- Git
- GitHub
- Visual Studio Code

## Organização do projeto

- `main.py`: arquivo principal e menus do sistema.
- `clientes.py`: gerenciamento de clientes.
- `animais.py`: gerenciamento de animais.
- `consultas.py`: gerenciamento de consultas.
- `funcionarios.py`: gerenciamento de funcionários.
- `estoque.py`: gerenciamento de produtos.
- `vendas.py`: registro e consulta de vendas.
- `relatorios.py`: geração de relatórios.
- `docs/`: documentação do desenvolvimento e utilização de inteligência artificial.

## Como executar

1. Instale o Python em seu computador.
2. Faça o download ou clone este repositório.
3. Abra a pasta do projeto no terminal.
4. Execute o comando:

```bash
python main.py
```

5. Utilize as opções apresentadas no menu para navegar pelo sistema.

## Armazenamento de dados

Os dados são armazenados em listas na memória durante a execução do programa. Portanto, as informações cadastradas não são mantidas após o encerramento do sistema.

## Regras de negócio

- Os campos obrigatórios não podem ficar vazios.
- Não é permitido cadastrar CPFs duplicados.
- Os animais devem estar associados a clientes cadastrados.
- As consultas devem estar vinculadas a animais cadastrados.
- Não são permitidos valores negativos para idade e quantidade em estoque.
- O preço dos produtos e o salário dos funcionários devem ser maiores que zero.
- Uma venda não pode ultrapassar a quantidade disponível no estoque.
- O estoque é atualizado automaticamente após cada venda.

## Licença

Projeto acadêmico desenvolvido para fins educacionais.

## Controle de versão

O desenvolvimento do PetVida foi acompanhado pelo Git e GitHub, utilizando commits para registrar as alterações realizadas no código.

O projeto também utiliza branches e Pull Requests para organizar as modificações antes de integrá-las à branch principal.