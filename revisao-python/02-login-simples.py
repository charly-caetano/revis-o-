import os
#limpando tela 
os.system("cls")
#1 entrada de dados 
print("exemplo 02 - login simples")

usuario = input("digite seu usuario: ")
senha   =input("digite sua senha:")

if usuario == "admin" and senha == "123": 
    print("acesso liberado!")
else:
    print("dados incorretos!")


    print("fim do programa!")