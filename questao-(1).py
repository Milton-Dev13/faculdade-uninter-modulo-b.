# ---------------------------------------------
# Sistema Arretado de Gerenciamento de Funcionário
# Feito por: Milton Vieira de Jesus
# ---------------------------------------------

# Mensagem de boas-vindas (meu nome completo)
print("Oxente! Seja bem-vindo ao sistema de funcionários!")
print("Projeto feito por: Milton Vieira de Jesus\n")

# Lista que vai guardar os funcionários cadastrados
lista_funcionarios = []

# RU do aluno (troque aqui pelo seu RU real, se for outro número)
id_global = 5415767


# -------------------------------------------------------
# Função pra cadastrar funcionário
# -------------------------------------------------------
def cadastrar_funcionario(id):
    print("\n>>> Cadastro de Funcionário <<<")
    nome = input("Nome do cabra (ou cabrita): ")
    setor = input("Setor onde trabalha: ")
    salario = float(input("Salário (em reais): "))

    funcionario = {
        "id": id,
        "nome": nome,
        "setor": setor,
        "salario": salario
    }

    lista_funcionarios.append(funcionario.copy())
    print("Tá na mão! Funcionário cadastrado com sucesso.\n")


# -------------------------------------------------------
# Função pra consultar funcionário
# -------------------------------------------------------
def consultar_funcionarios():
    while True:
        print("\n>>> Consulta de Funcionários <<<")
        print("1. Consultar Todos")
        print("2. Consultar por Id")
        print("3. Consultar por Setor")
        print("4. Voltar pro menu")
        opcao = input("Escolha: ")

        if opcao == "1":
            print("\n--- Todos os Funcionários ---")
            for func in lista_funcionarios:
                print(func)
        elif opcao == "2":
            id_consulta = int(input("Digite o ID do funcionário: "))
            achei = False
            for func in lista_funcionarios:
                if func["id"] == id_consulta:
                    print(func)
                    achei = True
            if not achei:
                print("Eita, ID não encontrado.")
        elif opcao == "3":
            setor_consulta = input("Digite o setor: ")
            achei = False
            for func in lista_funcionarios:
                if func["setor"].lower() == setor_consulta.lower():
                    print(func)
                    achei = True
            if not achei:
                print("Num tem ninguém nesse setor.")
        elif opcao == "4":
            break
        else:
            print("Opção inválida, tente de novo.")


# -------------------------------------------------------
# Função pra remover funcionário
# -------------------------------------------------------
def remover_funcionario():
    while True:
        print("\n>>> Remover Funcionário <<<")
        id_remove = int(input("Digite o ID do funcionário: "))
        achei = False
        for func in lista_funcionarios:
            if func["id"] == id_remove:
                lista_funcionarios.remove(func)
                print("Pronto, funcionário removido!\n")
                achei = True
                return
        if not achei:
            print("ID inválido, tente de novo.")


# -------------------------------------------------------
# Menu principal
# -------------------------------------------------------
while True:
    print("\n====== MENU PRINCIPAL ======")
    print("1. Cadastrar Funcionário")
    print("2. Consultar Funcionário")
    print("3. Remover Funcionário")
    print("4. Encerrar Programa")
    opcao = input("Escolha: ")

    if opcao == "1":
        cadastrar_funcionario(id_global)
        id_global += 1
    elif opcao == "2":
        consultar_funcionarios()
    elif opcao == "3":
        remover_funcionario()
    elif opcao == "4":
        print("Encerrando... Valeu, até a próxima!")
        break
    else:
        print("Opção inválida, tente de novo.")
