from funções import inicio, fim, tri_float, continuar
# Título
opcao = "s"
while opcao == "s":
    inicio('CALCULADORA DE AUMENTO DO VENCIMENTO 5% ou 7%')
    # Entradas
    while True:
        vencimento = tri_float('Vencimento: ')
        if vencimento >= 0:
            break
        print("Erro! O vencimento deve ser maior ou igual a zero.")
    # Processamento e saída
    if vencimento > 1500:
        vencimento = vencimento + (vencimento * 0.05)
        print(f"Vencimento com aumento de 5% = {vencimento:.2f} €")
    else:
        vencimento = vencimento + (vencimento * 0.07)
        print(f"Vencimento com aumento de 7% = {vencimento:.2f} €")
    opcao = continuar()

# Finalização
fim()
