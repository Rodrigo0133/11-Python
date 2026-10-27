from funções import inicio, fim, tri_float, continuar
import os
import math

opcao = "s"
while opcao == "s":
    os.system("cls")
    # Título
    inicio("Entrada controlada de dados")
    print("Insira os seguintes dados")

    # Entradas: o +1 no range inclui a décima leitura.
    for i in range(1, 10 + 1):
        # while True repete a leitura até break terminar a validação.
        while True:
            numero = tri_float(f"{i}.º número --> ")
            if numero <= 0:
                print("Erro: insira um valor maior que zero.")
            else:
                break

        # Processamento: sqrt calcula a raiz quadrada de um número.
        raiz = math.sqrt(numero)
        # Saída: .3f apresenta três casas decimais.
        print(f"Raiz quadrada de {numero:.3f} = {raiz:.3f}")

    opcao = continuar()
# Finalização
fim()
