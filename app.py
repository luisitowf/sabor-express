import os

# criando um app pela alura
def exibir_nome_do_app():
    print("Sabor Express\n")


def exibir_opcoes():
    print("1. Cadastrar Restaurante")
    print("2. Listar Restaurante")
    print("3. Ativar Restaurante")
    print("4. Sair\n")


def finalizar_app():
    os.system("clear")  # No Windows, use "cls"
    print("Encerrando o aplicativo. Até logo!")


def escolher_opcoes():
    opcao_escolhida = input("Escolha uma opção: ")

    if opcao_escolhida == "1":
        print("Cadastro de Restaurante")
    elif opcao_escolhida == "2":
        print("Listagem de Restaurantes")
    elif opcao_escolhida == "3":
        print("Ativação de Restaurante")
    else:
        finalizar_app()


def main():
    exibir_nome_do_app()
    exibir_opcoes()
    escolher_opcoes()


if __name__ == "__main__":
    main()
