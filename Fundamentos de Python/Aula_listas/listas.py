from funções import tri_float,linha
print("== Vendas de arigo durante um ano ==")
print("Programador: Rodrigo Galante")
print("\n")
lista_valores = []
nome = input("Nome do artigo --> ")
for i in range(12):
    while True:
        temp = tri_float(f"Valor das vendas do {i+1}ºmês --> ")
        if(temp >= 0):
            lista_valores.append(temp)
            break
        else:
            print("ERRO! não pode ser negativo")
    
linha()
print(f"Estatícas\n\nNome do artigo em analise: {nome}\nValor total das vendas: {sum(lista_valores)}\nValormédio de vendas ao longo do ano = {(sum(lista_valores) / len(lista_valores))}\nPico máximo de vendas = {max(lista_valores)}\nPico mínimo de vendas = {min(lista_valores)}")
linha()
input("\nPrima ENTER para terminar.")