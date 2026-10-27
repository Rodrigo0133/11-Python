from funções import inicio, fim, tri_float, continuar
# Título
opcao = "s"
while opcao == "s":
    inicio("TARIFA DE ESTACIONAMENTO EM AEROPORTO")
    # Entradas
    print("Insira o seguinte valor: \n")
    while True:
        horas = tri_float('Número de horas de estacionamento --> ')
        if horas >= 0:
            break
        print("Erro! O número de horas deve ser maior ou igual a zero.")

    # Processamento
    if horas < 3:
        valor_pagar = horas * 3
    elif horas < 13:
        valor_pagar = horas * 2.50
    elif horas <= 24:
        valor_pagar = 25
    else:
        # Contar só os dias completos depois das primeiras 24 horas.
        dias_adicionais = (horas - 24) // 24
        valor_pagar = 25 + 15 * dias_adicionais
    # Saída
    print(f"Valor a pagar pelo estacionamento = {valor_pagar:.2f} €")
    opcao = continuar()

# Finalização
fim()
