from funções import inicio, delay
class Computador:
    def __init__(self, marca, modelo, processador, memoria_ram, armazenamento,sistema_operativo, preco, numero) -> None:self.dados = [numero,"Marca", marca, "Modelo", modelo, "Processador", processador,"Memória RAM", memoria_ram, "Armazenamento", armazenamento,"Sistema operativo", sistema_operativo, "Preço", f"{preco} €","Preço com iva",f"{preco*1.23}"]
    def exibir_dados(self) -> None: 
        print(f"\nPortátil {self.dados[0]}")
        for i in range(1, len(self.dados), 2): print(f"{self.dados[i]}: {self.dados[i + 1]}")
inicio("REPRESENTAÇÃO DE COMPUTADORES EM OBJETOS")
Computador("HP", "Pavilion 15", "Intel Core i5", "16 GB", "512 GB", "Windows 11", 750, 1).exibir_dados()
Computador("Apple", "MacBook Air", "Apple M3", "16 GB", "512 GB", "macOS Sequoia", 1299, 2).exibir_dados()
delay(5)