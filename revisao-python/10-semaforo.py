
import os

os.system

cor = input("Digite a cor do semáforo: ")

if cor == "verde":
    print("pode passar")
elif cor == "amarelo":
    print ("Atenção")
elif cor == "vermelho":
    print ("Parar")
else:
    print("Cor inválida")