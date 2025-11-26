senha_correta = "python123"
tentativas = 0
limite = 3

while tentativas < limite:
    tentativa = input("Digite a senha: ")

    if tentativa == senha_correta:
        print("Acesso liberado!")
        break

    tentativas += 1
    print("Senha incorreta.")

if tentativas == limite:
    print("Acesso bloqueado.")
