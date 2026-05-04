temperatura = int(input("Digite a temperatura atual: "))

if temperatura <= 15:
    print("esta frio, ligar aquecedor")

elif temperatura > 15 and temperatura < 25:
    print("agradavel")


else:
    print("calor, ligar o ar condicionado")