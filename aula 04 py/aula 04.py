saldo = float(input("Digite o saldo atual: "))
saque = float(input("Digite o valor do saque: "))


if saque > 0:
     saldo = saldo - saque


    if saldo > 0:
        print("Positivo")
elif saldo < 0:
   print("Negativo ")