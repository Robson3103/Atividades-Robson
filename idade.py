idade = int(input("Digite sua idade "))

if idade <= 12:
    print("criança")

elif idade > 12 and idade < 18:
    print("adolecente")

elif idade >= 18 and idade < 65:
    print("adulto")

elif idade >= 65:
    print("idoso")
