import random

caracteres = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

while True:
    try:
        quantidade = int(input("Quantos caracteres a senha deve ter? "))
        if quantidade > 0:
            break
        print("Digite um número maior que zero.")
    except ValueError:
        print("Digite um número inteiro válido.")

senha = "".join(random.choice(caracteres) for _ in range(quantidade))
print("Senha gerada:", senha)
