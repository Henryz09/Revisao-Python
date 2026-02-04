
import os

os.system("cls")

ano = int(input("Digite o ano: "))

if ano % 4 == 0: 
    print("Ano bisexto")
else:
    print("Não é bisexto")