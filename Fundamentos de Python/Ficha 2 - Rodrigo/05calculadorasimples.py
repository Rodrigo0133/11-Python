from funções import inicio, fim, tri_float, continuar
# Menu
def menu():
    print("MENU\n")
    print("[+] Soma")
    print("[-] Subtração")
    print("[*] Multiplicação")
    print("[/] Divisão")
    print("[p|P] Potenciação")
    print("-" * 55)

# Título
opcao = "s"
while opcao == "s":
    inicio('CALCULADORA DE CONSOLA SIMPLES')

    menu()
    # Entradas
    print("Insira os seguintes dados:\n")

    numero_1 = tri_float('Número 1? ')
    numero_2 = tri_float('Número 2? ')

    operacao = input("\nEscolha a operação pelo caráter indicado --> ").strip()

    # Processamento e saída
    print("Resultado:\n")
    match operacao:
        case "+":
            print(f"{numero_1} + {numero_2} = {numero_1 + numero_2}")
        case "-":
            print(f"{numero_1} - {numero_2} = {numero_1 - numero_2}")
        case "*":
            print(f"{numero_1} * {numero_2} = {numero_1 * numero_2}")
        case "/":
            # Verificar o divisor antes de fazer a divisão.
            if numero_2 == 0:
                print("Erro! Não é possível dividir por zero.")
            else:
                print(f"{numero_1} / {numero_2} = {numero_1 / numero_2}")
        case "p" | "P":
            # Tratar potências que não podem ser calculadas.
            try:
                resultado = pow(numero_1, numero_2)
            except ZeroDivisionError:
                print("Erro! Zero não pode ter um expoente negativo.")
            except OverflowError:
                print("Erro! O resultado da potência é demasiado grande.")
            else:
                print(f"{numero_1}^{numero_2} = {resultado}")
        case _:
            print("Erro! Opção inválida.")
    opcao = continuar()

# Finalização
fim()
