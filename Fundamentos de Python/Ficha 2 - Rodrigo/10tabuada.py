from funções import inicio, fim, tri_int, continuar
import os

opcao = "s"
while opcao == "s":
    os.system("cls")
    # Título
    inicio("Tabuada")
    print("Insira os seguintes dados")

    # Entradas
    # while True repete a leitura; break termina o ciclo com um valor válido.
    while True:
        numero = tri_int("Número inteiro [1 a 10] --> ")
        if numero < 1 or numero > 10:
            print("Erro: insira um valor entre 1 e 10.")
        else:
            break

    # Processamento e saída
    # O +1 inclui o multiplicador 10, pois o range termina antes do último valor.
    for i in range(1, 10 + 1):
        print(f"{numero} X {i} = {numero * i}")

    opcao = continuar()
# Finalização
fim()
