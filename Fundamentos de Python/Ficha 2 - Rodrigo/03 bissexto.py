from funções import inicio, fim, tri_int, continuar
# Título
opcao = "s"
while opcao == "s":
    inicio('VERIFICADOR DE ANO BISSEXTO')

    # Entradas
    ano = tri_int('Ano a avaliar --> ')

    # Processamento e saída
    # O resto da divisão tem de ser zero para o ano ser divisível.
    if (ano % 4 == 0 and ano % 100 != 0) or ano % 400 == 0:
        print("\nO ano indicado é bissexto.")
    else:
        print("\nO ano indicado não é bissexto.")
    opcao = continuar()

# Finalização
fim()
