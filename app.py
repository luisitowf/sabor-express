import os

# Lista de restaurantes (cada item é um dicionário)
restaurantes = []


def limpar_tela():
    os.system("clear" if os.name != "nt" else "cls")


def exibir_nome_do_app():
    print("🍽️ Sabor Express\n")


def exibir_opcoes():
    print("1. Cadastrar restaurante")
    print("2. Listar restaurantes")
    print("3. Ativar/Desativar restaurante")
    print("4. Sair\n")


def pausar():
    input("\nPressione Enter para voltar ao menu...")


def ler_opcao():
    return input("Escolha uma opção (1-4): ").strip()


def cadastrar_restaurante():
    limpar_tela()
    print("📌 Cadastro de Restaurante\n")

    nome = input("Nome do restaurante: ").strip()
    if not nome:
        print("\n❌ Nome não pode ficar vazio.")
        pausar()
        return

    # Evita duplicados por nome (case-insensitive)
    ja_existe = any(r["nome"].lower() == nome.lower() for r in restaurantes)
    if ja_existe:
        print("\n⚠️ Já existe um restaurante com esse nome.")
        pausar()
        return

    restaurantes.append({"nome": nome, "ativo": False})
    print(f"\n✅ Restaurante '{nome}' cadastrado com sucesso (status: inativo).")
    pausar()


def listar_restaurantes():
    limpar_tela()
    print("📋 Lista de Restaurantes\n")

    if not restaurantes:
        print("Nenhum restaurante cadastrado ainda.")
        pausar()
        return

    # Cabeçalho
    print(f"{'ID':<4} {'Nome':<25} {'Status'}")
    print("-" * 45)

    for i, r in enumerate(restaurantes, start=1):
        status = "✅ Ativo" if r["ativo"] else "⛔ Inativo"
        print(f"{i:<4} {r['nome']:<25} {status}")

    pausar()


def alternar_status_restaurante():
    limpar_tela()
    print("🔁 Ativar/Desativar Restaurante\n")

    if not restaurantes:
        print("Nenhum restaurante cadastrado ainda.")
        pausar()
        return

    # Mostra lista rápida com IDs
    for i, r in enumerate(restaurantes, start=1):
        status = "Ativo" if r["ativo"] else "Inativo"
        print(f"{i}. {r['nome']} ({status})")

    escolha = input("\nDigite o ID do restaurante: ").strip()

    if not escolha.isdigit():
        print("\n❌ Digite um número válido.")
        pausar()
        return

    idx = int(escolha) - 1
    if idx < 0 or idx >= len(restaurantes):
        print("\n❌ ID não existe.")
        pausar()
        return

    restaurantes[idx]["ativo"] = not restaurantes[idx]["ativo"]
    novo_status = "ativo" if restaurantes[idx]["ativo"] else "inativo"
    print(f"\n✅ '{restaurantes[idx]['nome']}' agora está {novo_status}.")
    pausar()


def finalizar_app():
    limpar_tela()
    print("Encerrando o aplicativo. Até logo! 👋")


def main():
    while True:
        limpar_tela()
        exibir_nome_do_app()
        exibir_opcoes()

        opcao = ler_opcao()

        if opcao == "1":
            cadastrar_restaurante()
        elif opcao == "2":
            listar_restaurantes()
        elif opcao == "3":
            alternar_status_restaurante()
        elif opcao == "4":
            finalizar_app()
            break
        else:
            print("\n❌ Opção inválida. Tente novamente.")
            pausar()


if __name__ == "__main__":
    main()
