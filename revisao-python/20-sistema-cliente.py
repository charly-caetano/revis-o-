import os

#lista que armazena os cliente
lista_de_clientes =[]
#criando a funçao lipar tela
def limpar_tela():
    os.system("cls")

#criando a função que exibi o menu
def menu():
    print("======== menu Principal======")
    print ("[1] - cadastro de clientes ")

#funçao principal do programa
def main():
    #chamando a função lipar tela 
    limpar_tela()
    print("Bem vindo ao gerenciador de clientes")


#chegando a função principal do programa
main()
        