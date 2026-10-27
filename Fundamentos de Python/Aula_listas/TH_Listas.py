"""

Materia sobre listas em Python
@2026 por Rodrigo Galante

"""
# Inicialização de uma lista com valores
computador = ["Processador","RAM","Disco SSD","Placa Grafica"]

# Podemos declarar listas vazias para posterior inserção de valores
# por exemplo - computador = []

# Saida da lista inteira
print(f"\nLista Completa: {computador} \n")

#Saída elemento por elemento (for)
print("Todos os elementos da lista: ")
for i in computador:
    print(f"\t- {i}")

# Saída com índice e valor
print("\nApresentação de lista com índice e valor: ")
for i,valor in enumerate(computador):
    print(f"\t-Índice {i}: {valor}")
# Acesso a um elemento específico da lista (indíce 2)
print(f"\nTerceiro elemento da lista: {computador[2]}\n")

# Adicionar novo elemento no fim da lista
computador.append("Motherboard")
for i in computador:
    print(f"\t - {i}")

# Adicionar novo elemento numa posição específica da lista
computador.insert(3,"Ecrã")
for i in computador:
    print(f"\t - {i}")
# Adicionar Múltiplos elemento no fim 
computador.extend(["Caixa","GPU","VRAM","Bateria"])
print("Quatro elementos adicionados:")
for i in computador:
    print(f"\t - {i}")
#Alteração de elemento da lista
computador[3] = "Tela"
for i in computador:
    print(f"\t - {i}")

# Alteração de elementos da lista Fornecendo o indice
indice = computador.index("Tela")
computador[indice] = "Monitor"
print("\nNova alteração do elemento 4: ")
for i in computador:
    print(f"\t - {i}")
# Remover um elemento da lista pelo valor
computador.remove("Caixa")
print("\nRemocção do elemento Caixa : ")
for i in computador:
    print(f"\t - {i}")
# Remover um elemento da lista pelo indice 3
computador.pop(3)
print("Após remover índice 3: ")
for i in computador:
    print(f"\t - {i}")
# Remover intervalo de elemento pelo indice
del computador[5:7+1]
print("\nApós remover elementos do índice 5 até ao 7:")
for i in computador:
    print(f"\t - {i}")
# Ordenação de elementos de uma lista por ordem crescente
computador.sort()
print("\nLista Organizada por ordem crescente")
for i in computador:
    print(f"\t - {i}")
#Ordenação de eleementos de uma lista por ordem descresente
computador.sort(reverse=True)
print("\nLista Organizada por ordem descresente")
for i in computador:
    print(f"\t - {i}")