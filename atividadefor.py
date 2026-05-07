frutas = ["manga", "banana", "abacaxi", "laranja", "uva",]

fruta_favorita = input("Qual sua fruta favorita?: ")

#para cada posiçao (indice) e fruta NA lista numerada 
for posicao, fruta in enumerate(frutas):
    #Faça isso:
    #Se a fruta dessa interação é igual a fruta favorita
        if fruta == fruta_favorita:
                print("Sua fruta favorita não esta listada!")
                exit()
    #faça isso (exibir mensagem e sai do sistema)  
        
        
#Salva numa nova variável e posição dessa interação

#quebra o for (faz ele pararar)
                break

#saida do algoritimo (print)
print(f"minha fruta favorita está na posição indice {fruta_favorita} ")
