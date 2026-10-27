from funções import inicio, fim, tri_int, continuar
import os

opcao = "s"
while opcao == "s":
    os.system("cls")
    # Título
    inicio("CONTAGEM DE NÚMEROS NUM INTERVALO")
    print("Insira os seguintes dados")

    # Processamento: os contadores contam valores e soma acumula os do intervalo.
    contador_1 = 0
    contador_2 = 0
    soma = 0
    # Entradas: range(1, 7) repete a leitura seis vezes.
    for i in range(1, 6 + 1):
        numero = tri_int(f"{i}.º número inteiro? ")
        if numero >= 50 and numero <= 100:
            contador_1 += 1
            soma += numero
        else:
            contador_2 += 1

    # Saída
    print("\nResultado do processamento:\n")
    print(f"Números pertencentes ao intervalo [50,100] = {contador_1}")
    # Sem valores no intervalo, não se pode dividir pelo contador que vale zero.
    if contador_1 == 0:
        print(" -> Média dos números no intervalo = Sem dados.")
    else:
        print(f" -> Média dos números no intervalo = {soma / contador_1}")
    print(f"\nNúmeros fora do intervalo [50,100] = {contador_2}")

    opcao = continuar()
# Finalização
fim()
