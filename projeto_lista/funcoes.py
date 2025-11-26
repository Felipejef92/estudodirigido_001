def cadastrar(lista, item):
    # Impedir duplicados
    if item in lista:
        print("✖ Item já existe.")
        return

    lista.append(item)
    print("✔ Item cadastrado!")


def listar(lista):
    if not lista:
        print("Lista vazia.")
    else:
        for i, item in enumerate(lista, start=1):
            print(f"{i}. {item}")


def remover(lista, indice):
    # Verifica número válido
    if indice < 1 or indice > len(lista):
        print("✖ Número inválido.")
        return

    item_removido = lista.pop(indice - 1)
    print(f"✔ Item removido: {item_removido}")
