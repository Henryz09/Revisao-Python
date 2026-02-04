import os

#Limpando a tela
os.system("cls")

#1 Passo - Entrada de dados
print("Exemplo 01 - Combustivel")

km = float(input("Digite os KM percorridos: "))
litros = float(input("Digite os Litros gastos: "))

#2 Passo - Processamento (Calculos)
consumo = km / litros

#3 Passo - Saída
print("Consumo: ", consumo, "km/l")
