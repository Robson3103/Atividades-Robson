hardware = ["vga", "placa mãe", "processador", "ram", "wc", ]
precos = [999.00, 500.00, 850.00, 900.00, 99.00]
print(hardware)
           
print (hardware[0])
print (hardware[-1])
print(len(hardware))

print(f"o hardware{hardware[0]} custa R${precos[0]}.")

#para remover o ultimo hardware e preço também:

hardware.remove(hardware[-1])
precos.remove(precos[-1])

#para somar o preço de todos os hardwares:

total = sum(precos)
print(f"o total deu R${total}")

# lógica condicional if/else para desconto:

if total < 100:
    exit()

else:
    desconto = 0.95
    c = total * desconto
    print(f"o total agora com desconto é de R${total}.")