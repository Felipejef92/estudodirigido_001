from funcoes import cadastrar, listar, remover

def main():
    itens = []

    while True:
        print("\n=== MENU ===")
        print("[1] Cadastrar")
        print("[2] Listar")
        print("[3] Remover")
        print("[0] Sair")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            nome = input("Nome do item: ").strip()
            cadastrar(itens, nome)

        elif opcao == "2":
            listar(itens)

        elif opcao == "3":
            listar(itens)
            num = int(input("Número do item para remover: "))
            remover(itens, num)

        elif opcao == "0":
            print("Saindo...")
            break

        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
