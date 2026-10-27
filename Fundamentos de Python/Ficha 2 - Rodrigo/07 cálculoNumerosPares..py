from funções import inicio, fim, tri_int, continuar
import os


def num_pares(num):
    # Processamento: contador conta os pares e total acumula a soma.
    total = 0
    contador = 0
    print("Resultado do processamento: \n")
    print("== Lista de números pares ==")
    # O último valor do range não entra no ciclo; +1 inclui o limite.
    for i in range(1, num + 1):
        if i % 2 == 0:
            print(i, end=" ")
            total += i
            contador += 1
    # Saída
    print(f"\n\nForam exibidos {contador} números pares. Soma = {total}")


def main():
    opcao = "s"
    while opcao == "s":
        os.system("cls")
        # Título
        inicio("PROCESSAMENTO DE NÚMEROS PARES DE 1 ATÉ AO LIMITE INDICADO PELO UTILIZADOR")

        # Entradas
        # while True repete a leitura; break termina o ciclo com um valor válido.
        while True:
            limite = tri_int("Limite superior para listagem de números --> ")
            if limite > 0:
                break
            print("Erro: insira um número inteiro maior que zero.")
        num_pares(limite)
        opcao = continuar()
    # Finalização
    fim()


main()
