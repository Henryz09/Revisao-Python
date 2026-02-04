
import os 

os.system("cls")

hora = float(input("Qunatas horas você estuda por dia? "))

if hora < 2:
    print("Pouco estudo")
elif hora <= 4:
    print("Estudo médio")
else:
    print("Muito estudo")