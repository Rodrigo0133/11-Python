from funções import fim
def menu():
    linha()
    print("MÉDIA SEMANAL DE VENDAS DE UM ARTIGO")
    print("Programador: Rodrigo Galante")
    linha()
def linha():
    print("-"*60)
def calcular(lista_vendas):
    print(f"Média da semana -> {sum(lista_vendas) / len(lista_vendas)}")
    contator = 0
    for vendas in lista_vendas:
        if vendas > (sum(lista_vendas) / len(lista_vendas)):
            contator+=1
    print(f"N.º de dias da semana acima da média --> {contator}")

def main():
    menu()
    lista_vendas = [120, 150, 80, 200, 90, 300, 110]
    print("Listas de vendas da semana:")
    print(f"\t{lista_vendas}")
    linha()
    calcular(lista_vendas)
    fim()
main()