from funções import fim, tri_float


# A linha de asteriscos separa o título e o menu.
def linha() -> None:
    print("*" * 55)


def converter_cm() -> None:
    # Entradas
    while True:
        cm = tri_float("Digite o valor dos centímetros a converter --> ")
        if cm > 0:
            break
        print("Erro! O valor deve ser superior a zero.\n")

    # Processamento
    polegadas = cm / 2.54

    # Saída
    print(f"Conversão em polegadas = {polegadas:.2f}\n")


def converter_pol() -> None:
    # Entradas
    while True:
        polegadas = tri_float("Digite o valor das polegadas a converter --> ")
        if polegadas > 0:
            break
        print("Erro! O valor deve ser superior a zero.\n")

    # Processamento
    cm = polegadas * 2.54

    # Saída
    print(f"Conversão em centímetros = {cm:.2f}\n")


def menu() -> None:
    print("[C] Polegadas --> Centímetros\n[P] Centímetros --> Polegadas\n[S] Sair")
    linha()


def main() -> None:
    # Título
    linha()
    print("\tCONVERSOR DE MEDIDAS DE COMPRIMENTO\n\tPOLEGADAS <--> CENTÍMETROS")
    print("\t@2026 por Rodrigo Galante")
    linha()

    while True:
        # Entradas
        menu()
        escolha = input("Prima a tecla de uma opção válida --> ").strip().lower()

        # Processamento
        match escolha:
            case "c":
                converter_pol()
            case "p":
                converter_cm()
            case "s":
                break
            case _:
                print("Erro! Escolha C, P ou S.\n")

    # Finalização
    fim()


# Inicia o programa quando este ficheiro é executado.
if __name__ == "__main__":
    main()
