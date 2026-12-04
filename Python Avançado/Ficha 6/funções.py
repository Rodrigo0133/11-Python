import time
import math
# Imprimir o título e o nome do programador
def inicio(titulo: str) -> None:
    linha()
    print(f"\t{titulo}")
    print("\t@2026 por Rodrigo Galante")
    linha()


# Esperar que o utilizador prima ENTER para terminar
def fim() -> None:
    linha()
    print()
    input("Prima ENTER para terminar...")
# fazer um delay de {segundos} para acabar o programa
def delay(segundos: int) -> None:
    print(f"\nO programa vai terminar em")
    for i in range(segundos,0,-1):
        if(i >= 60):
            print(f"\r...{i//60} Minutos e {i - ((i//60) * 60)} segundos ...",end=" ")
        else:
            print(f"\r...{i} Segundos ...",end="                  ")
        time.sleep(1)
# Ler um número inteiro e repetir a pergunta se a entrada for inválida
def tri_int(titulo: str) -> int:
    while True:
        try:
            algo =  int(input(titulo))
            if math.isfinite(algo):
                return algo
            else: 
                print("Precisa ser um número finito")
        except ValueError:
            # ValueError acontece quando o texto não pode ser convertido num inteiro.
            print("ERRO: introduza um número inteiro válido.")


# Imprimir uma linha com 55 hífenes
def linha() -> None:
    print("-" * 55)


# Ler um número decimal e verificar erros de conversão
def tri_float(titulo: str) -> float:
    while True:
        try:
            algo = float(input(titulo))
            if math.isfinite(algo):
                return algo
            else: 
                print("Precisa ser um número finito")
        except ValueError:
            print("ERRO: introduza um número válido.")
    


# Perguntar se o utilizador quer repetir o programa
def continuar() -> str:
    while True:
        # lower() aceita S e N; strip() retira os espaços antes e depois.
        opcao = input("Deseja continuar o programa? (s/n) --> ").lower().strip()
        if opcao in ("s", "n"):
            return opcao
        print("ERRO: escolha s para continuar ou n para sair.")


# Mostrar um erro e fazer uma pausa antes de pedir os dados novamente
def erro_continuar(titulo: str) -> None:
    print(titulo)
    input("\nPrima ENTER para continuar...")
