from funções import inicio
class Pessoa :
  def __init__(self,nome,idade):
    self.nome = nome
    self.idade = idade
  def exibir_dados(self):
    print(f"Boas-vindas!\nNome -> {self.nome}\nIdade -> {self.idade}\n")
def main():
  inicio("BEM-VINDO AO POO")
  Rodrigo = Pessoa("Rodrigo",16)
  GeorginaRodriguez = Pessoa("Georgina Rodriguez",40)
  Rodrigo.exibir_dados()
  GeorginaRodriguez.exibir_dados()
main()