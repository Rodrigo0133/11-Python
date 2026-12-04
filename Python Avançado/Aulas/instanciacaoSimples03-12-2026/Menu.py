
import os
from funções import tri_float, delay


def pausar_e_limpar():
    delay(10)
    os.system("cls")


def Menu(Objeto):
    opcao = "1"
    while opcao != "0":
        opcao = input(f"""
Sr(a). {Objeto.titular}, quer fazer oque?
[1] - Depositar na conta
[2] - Levantar dinheiro
[3] - Consultar dinheiro
[0] - Sair

Escolhe uma opção -> 
    """).strip()

        match opcao:
            case "1":
                Objeto = ChamarDepositar(Objeto)

            case "2":
                Objeto = ChamarLevantar(Objeto)

            case "3":
                ChamarConsultar(Objeto)

            case "0":
                print("A sair...")
                
                
            case _:
                print("Opção inválida!")

    return Objeto


def ChamarDepositar(Objeto):
    while True:
        valor = tri_float(
            "Qual é o valor que quer depositar na sua conta -> "
        )

        res = Objeto.depositar(valor)

        if res is None:
            continue

        pausar_e_limpar()
        return Objeto


def ChamarLevantar(Objeto):
    while True:
        valor = tri_float(
            "Qual é o valor que quer levantar da sua conta -> "
        )

        res = Objeto.levantar(valor)

        if res is None:
            while True:
                opcao = input(
                    "Queres tentar levantar outro valor (s/n)? "
                ).lower().strip()

                if opcao == "s":
                    break

                elif opcao == "n":
                    return Objeto

                else:
                    print("Não existe essa opção!")

            continue

        pausar_e_limpar()
        return Objeto


def ChamarConsultar(Objeto):
    Objeto.consultar()
    pausar_e_limpar()
