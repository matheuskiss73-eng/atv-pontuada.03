


import os
import time
from dataclasses import dataclass
os.system("cls || clear")

lista_avioes = []
lista_assentos = []
reservas = []
QUANTIDADE_AVIAO = 4
QUANTIDADE_RESERVAS = 20

@dataclass
class Reserva:
    numero_aviao: str
    nome_passageiro: str

    def mostrar_dados(self):
        return f"Nome Passageiro: {self.nome_passageiro}\nNúmero do Avião: {self.numero_aviao}"

def cadastrar_avioes():
    lista_avioes.clear()
    for i in range(QUANTIDADE_AVIAO):
        numero = input(f"Digite o número do avião {i+1}: ")
        lista_avioes.append(numero)
    print("\nAviões cadastrados!")
    time.sleep(1)

def cadastrar_assentos():
    if len(lista_avioes) != QUANTIDADE_AVIAO:
        print("\nCadastre os aviões primeiro!")
        return
    
    lista_assentos.clear()
    for i in range(QUANTIDADE_AVIAO):
        ass = int(input(f"Quantidade de assentos do avião {lista_avioes[i]}: "))
        lista_assentos.append(ass)
    print("\nAssentos cadastrados!")
    time.sleep(1)

def reservar_passagem():
    if len(reservas) >= QUANTIDADE_RESERVAS:
        print("\nLimite máximo de reservas atingido!")
        return
    
    numero = input("Digite o número do avião: ")

    if numero not in lista_avioes:
        print("\nEste avião não existe!")
        return

    indice = lista_avioes.index(numero)

    if lista_assentos[indice] <= 0:
        print("\nNão há assentos disponíveis para este avião!")
        return

    nome = input("Digite o nome do passageiro: ")

    nova = Reserva(numero_aviao=numero, nome_passageiro=nome)
    reservas.append(nova)
    lista_assentos[indice] -= 1

    print("\nReserva realizada com sucesso!")
    time.sleep(1)

def encontrar_por_aviao(numero):
    return [r for r in reservas if r.numero_aviao == numero]

def encontrar_por_passageiro(nome):
    return [r for r in reservas if r.nome_passageiro.lower() == nome.lower()]

def mostrar_todas_reservas():
    if not reservas:
        print("\nNão há reservas registradas!")
        return
    for r in reservas:
        print(r.mostrar_dados())
        print("------------------")

while True:
    print("""
========= Sweet Flight =========
=========== MENU ===============

1 - Registrar número dos aviões
2 - Registrar quantidade de assentos
3 - Reservar passagem aérea
4 - Consultar por avião
5 - Consultar por passageiro
6 - Encerrar

""")

    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        print("\nEntrada inválida!")
        continue

    os.system("cls || clear")

    match opcao:
        case 1:
            cadastrar_avioes()
        case 2:
            cadastrar_assentos()
        case 3:
            reservar_passagem()
        case 4:
            numero = input("Digite o número do avião: ")
            lista = encontrar_por_aviao(numero)
            if not lista:
                print("\nNão há reservas realizadas para este avião!")
            else:
                for r in lista:
                    print(r.mostrar_dados())
                    print("------------------")
        case 5:
            nome = input("Digite o nome do passageiro: ")
            lista = encontrar_por_passageiro(nome)
            if not lista:
                print("\nNão há reservas realizadas para este passageiro!")
            else:
                for r in lista:
                    print(r.mostrar_dados())
                    print("------------------")
        case 6:
            print("\nEncerrando o sistema...")
            break
        case _:
            print("\nOpção inválida!")
