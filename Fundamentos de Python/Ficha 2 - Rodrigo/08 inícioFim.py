from funções import inicio, fim, tri_int, continuar


def verificar_dados(num_1, num_2):
    # Só é preciso trocar quando o primeiro número é maior que o segundo.
    return num_1 > num_2


def mostrar_numeros(num_1, num_2):
    print("Números compreendidos entre o menor valor e o maior valor: ")
    # O +1 inclui o maior valor, pois o range termina antes do último argumento.
    for i in range(num_1, num_2 + 1):
        print(i, end=" ")
    print()


def main():
    opcao = "s"
    while opcao == "s":
        # Título
        inicio("== L I S T A G E N S  D E  N Ú M E R O S ==")

        print("Insira os dados:\n\n")
        # Entradas
        numero_1 = tri_int("Primeiro número inteiro --> ")
        numero_2 = tri_int("Segundo número inteiro --> ")
        print("\nResultado do processamento: \n")
        # Processamento
        if verificar_dados(numero_1, numero_2):
            print("Os valores de entrada foram trocados!\n")
            # Os dois valores trocam de variável na mesma instrução.
            numero_1, numero_2 = numero_2, numero_1
        # Saída
        mostrar_numeros(numero_1, numero_2)
        opcao = continuar()
    print("\n")
    # Finalização
    fim()


main()
