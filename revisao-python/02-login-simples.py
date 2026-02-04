import os

#Limpando a tela
os.system("cls")

#1 Entrada de dados
print("Exemplo 02 - Login Simples")

usuario = input("Digite seu usuário: ")


#2 Passo - Verificar os dados
if usuario == "admin": 
    senha = input("Digite sua senha: ")

    if senha == "123":
        print("Acesso liberado!")

    else:
        print("Dados incorretos")

else: 
    print("Acesso negado!")

print("Fim do programa!")
