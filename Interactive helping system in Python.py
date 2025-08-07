from datetime import datetime
from time import sleep


def verificarFuncao(msg):
    print('\033[7;37;40m')
    help(msg)
    print('\033[m')


def escreva(msg):
    mensagem = f"Acessando o manual do comando '{msg}'"
    alinhar = mensagem.center(len(mensagem) * 2)
    print("\033[46m")
    print("~" * len(mensagem) * 2)
    print(alinhar)
    print("~" * len(mensagem) * 2)
    print("\033[m")
    sleep(2)


def logo():
    titulo = "SISTEMA DE AJUDA PyHELP"
    alinhar = titulo.center(len(titulo) * 2)
    print("\033[42m")
    print("~" * len(titulo) * 2)
    print(alinhar)
    print("~" * len(titulo) * 2)
    print("\033[m")
    
def saindo():
    titulo = "Saindo"
    alinhar = titulo.center(len(titulo) * 2)
    print("\033[41m")
    print("~" * len(titulo) * 2)
    print(alinhar)
    print("~" * len(titulo) * 2)
    print("\033[m")


while True:
    logo()
    msg = str(input("Função ou Biblioteca -> ").lower())
    sleep(2)

    if msg == "sair":
        saindo()
        sleep(1)
        break
    escreva(msg)
    verificarFuncao(msg)
