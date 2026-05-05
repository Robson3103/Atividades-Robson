nota1 = float(input("Digite a primeira nota "))
nota2 = float(input("Digite a segunda nota "))
nota3 = float(input("Digite a terceira nota "))

soma = (nota1 + nota2 + nota3) / 3

if soma < 5:
    print("Reprovado")

elif soma >= 6 and soma < 7:
    print("Recuperação")

elif soma > 7:
    print("Aprovado")


