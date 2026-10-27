from funções import inicio, fim, tri_int, tri_float, continuar
import os
# Menu
def menu():
    print("PLANETAS QUE PODEM SER ANALISADOS\n\n[1] Mercúrio\n[2] Vénus\n[3] Marte\n[4] Júpiter\n[5] Saturno\n[6] Urano")

# Devolver o nome e o fator do planeta escolhido.
def planeta_indicado(num):
    match num:
        case 1:
            return "Mercúrio", 0.37
        case 2:
            return "Vénus", 0.88
        case 3:
            return "Marte", 0.38
        case 4:
            return "Júpiter", 2.64
        case 5:
            return "Saturno", 1.15
        case 6:
            return "Urano", 1.17
        case _:
            return "", 0
def main():
    opcao = "s"
    while opcao == "s":
        os.system("cls")
        # Título
        inicio("PESO DE UMA PESSOA NOUTRO PLANETA")
        menu()

        # Entradas
        print("Insira os seguintes dados:")
        while True:
            peso = tri_float("\nEntre com um peso na Terra --> ")
            if peso > 0:
                break
            print("Erro! O peso deve ser maior que zero.")
        planeta = tri_int("Escolha o planeta pelo número indicado --> ")

        # Processamento
        # Guardar os dois valores devolvidos pela função.
        nome_planeta, valor_planeta = planeta_indicado(planeta)

        # Saída
        print("\nResultado:")
        if valor_planeta == 0:
            print("Erro! Opção de planeta inválida.\n")
        else:
            print(f"O seu peso no planeta {nome_planeta} seria: {peso * valor_planeta:.2f}\n")
        opcao = continuar()

    # Finalização
    fim()

main()
