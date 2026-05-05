valor = float(input("Digite o valor do pedido: "))

~~~
Regra de negócio:
* Se a venda for até 100 reais, dê 5% de desconto
* Se a venda for entre 101,01 e 299,99 reais , dê 10% de desconto
* Se a venda for acima de 300 reais, dê 15% de desconto
    
~~~~

if valor <= 100:
    total = valor * 0.95


elif valor >=100 and valor <= 299.99:
    total = valor *0.90
  
else:
    total = valor *0.85
print("valor total foi de:", total)

  


