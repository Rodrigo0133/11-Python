from funções import fim, inicio, continuar, tri_int


def menu() -> None:
    # Título
    inicio("CALCULADORA DE POUPANÇA MENSAL")
    print("Digite um objetivo de poupança até 10000€ e\no valor a economizar mensalmente até 1500€.\n")


def objetivo() -> int:
    while True:
        objetivo_poupanca = tri_int("Indique o seu objetivo de poupança (€) --> ")
        if 1 <= objetivo_poupanca <= 10000:
            return objetivo_poupanca
        print("Erro! O objetivo deve estar entre 1€ e 10000€.\n")


def economizar2() -> int:
    while True:
        economia_mensal = tri_int("Indique o valor a economizar mensalmente (€) --> ")
        if 1 <= economia_mensal <= 1500:
            return economia_mensal
        print("Erro! A poupança mensal deve estar entre 1€ e 1500€.\n")


# Os parâmetros recebem os dois valores e return devolve o resultado ao main.
def calcular_meses(objetivo_poupanca: int, economia_mensal: int) -> int:
    return objetivo_poupanca / economia_mensal


def main() -> None:
    while True:
        menu()

        # Entradas
        objetivo_poupanca = objetivo()
        economia_mensal = economizar2()

        # Processamento
        meses = calcular_meses(objetivo_poupanca, economia_mensal)

        # Saída
        if meses == 1:
            print("Para atingir o seu objetivo de poupança é necessário 1 mês.")
        else:
            print(f"Para atingir o seu objetivo de poupança são necessários aproximadamente {meses} meses.")

        if continuar() == "n":
            break

    # Finalização
    fim()


# Inicia o programa quando este ficheiro é executado.
if __name__ == "__main__":
    main()
