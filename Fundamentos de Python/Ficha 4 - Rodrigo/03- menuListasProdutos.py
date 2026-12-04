from funções import inicio,fim,tri_float
import os
def linha():
    print("-"*55)
def menu(lista_produtos):
    os.system("cls")
    inicio("Bem-vindo à LOJA_V\nCurso Profissional de Programador")
    print("\nLoja de roupa\nMenu\n\n[1] Reset da lista de artigos\n[2] Inserir artigos na loja\n[3] Listar artigos da loja\n[4] Valor do stock da loja\n[0] Sair da loja")
    linha()
    opcao = input("Opção -> ")
    escolha(opcao,lista_produtos)
    return opcao
def escolha(opcao,lista_produtos):
    os.system("cls")
    match opcao:
        case "1":
            resetdaloja(lista_produtos)
        case "2":
            inserir(lista_produtos)
        case "3":
            Listar_Artigos(lista_produtos)
        case "4":
            Valor_stock(lista_produtos)
        case "0":
            fim()
def resetdaloja(lista_produtos: list):
    lista_produtos.clear()
    print("Lista foi limpa!")
    input("\n\nPrima ENTER para continuar")
def inserir(lista_produtos: list):
    while True:
        nome = input("Qual é o nome do artigo --> ").lower().strip()
        if len(nome) < 12:
            break
        else:
            print("Não pode ser maior que 12")
    while True:
        valor = tri_float("Qual é o valor do artigo -->")
        if(valor > 0):
            break
        else:
            print("Não pode ser um valor negativo")
    lista_produtos.append(nome)
    lista_produtos.append(valor)
    print(f"Novo conteudo na lista com nome {nome} e com valor de {valor:.2f}")
    input("\n\nPrima ENTER para continuar")
def Listar_Artigos(lista_produtos: list):
    if(len(lista_produtos)==0):
            print("A Lista está vazia!")
    else:            
        for i in range(0,len(lista_produtos),2):
            print(f"{lista_produtos[i]:<12} - {lista_produtos[i+1]:<4.2f}€")
    linha()
    input("Prima ENTER para continuar")
def Valor_stock(lista_produtos: list):
    total = 0
    if(len(lista_produtos) == 0):
        print("A Lista está vazia!")
    else:
        for i in range(1,len(lista_produtos),2):
            total += lista_produtos[i]
        print(f"Valor do stock é {total:.2f}€")
    linha()
    input("Prima ENTER para continuar")
def main():
    lista_produtos = []
    opcao = "1"
    while opcao != "0":
        opcao = menu(lista_produtos)
main()