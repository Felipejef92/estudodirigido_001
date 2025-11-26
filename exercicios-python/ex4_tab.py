numero = int(input("Digite um número para ver a tabuada: "))

print("=== Tabuada do número informado ===")
for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")

print("\n=== Tabuada de 1 a 10 ===")
for n in range(1, 11):
    print(f"\nTabuada do {n}:")
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")
