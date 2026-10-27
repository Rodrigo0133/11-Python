# Módulo para gerar números aleatórios.
import random
from funções import inicio, fim, continuar


def nr_secreto() -> int:
    # randint inclui os limites 1 e 20.
    return random.randint(1, 20)


def jogar(segredo: int) -> None:
    # O for conta quatro tentativas; o while repete as entradas inválidas.
    for i in range(4):
        # Entradas
        # Só sai deste ciclo quando a tentativa é válida.
        while True:
            try:
                numero = int(input(f"{i + 1}.ª Tentativa --> "))
                if 1 <= numero <= 20:
                    break
                print("Erro! Introduza um número inteiro entre 1 e 20.\n")
            except ValueError:
                print("Erro! Tipo de dado inválido.\n")

        # Saída
        if numero == segredo:
            print("Parabéns! Acertou no número. Ganhou o jogo!")
            print(f"Utilizou {i + 1} tentativa(s).\n")
            # return termina o jogo assim que o utilizador acerta.
            return
        elif numero > segredo:
            print("O número gerado é menor.\n")
        else:
            print("O número gerado é maior.\n")

    print("Perdeu! Esgotou as 4 tentativas.")
    print(f"O número gerado era {segredo}.\n")


def main() -> None:
    while True:
        # Título
        inicio("JOGO DA ADIVINHA")
        print("Tente descobrir o número secreto entre 1 e 20.\nDispõe de 4 tentativas válidas.\n")

        # Processamento
        segredo = nr_secreto()
        jogar(segredo)

        if continuar() == "n":
            break

    # Finalização
    fim()


# Inicia o programa quando este ficheiro é executado.
if __name__ == "__main__":
    main()
