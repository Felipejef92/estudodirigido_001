from funcoes import exibir_menu, cadastrar, listar, remover

def main():
    itens = []
    print("=== App de Itens (BFD 2.0) ===")

    while True:
        exibir_menu()
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            cadastrar(itens)

        elif opcao == "2":
            listar(itens)

        elif opcao == "3":
            listar(itens)
            try:
                num = int(input("Número do item para remover: "))
                remover(itens, num)
            except ValueError:
                print("✖ Entrada inválida. Digite um número.")

        elif opcao == "0":
            print("Até mais!")
            break

        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
