from Menu import Menu
import os
from funções import delay
class ContaBancaria:
  def __init__(self,titular):
    self.titular = titular
    self._saldo = 0
  def depositar(self,dinheiro):
    if(dinheiro <= 0):
      print("Não podes depositar números negativos ou um número 0")
      return None
    self._saldo = self._saldo + dinheiro
    return True
  def levantar(self,levantar):
    if(levantar > self._saldo):
      self._saldo -= levantar
      return True
    else:
      print(f"Saldo Insuficiente. O seu saldo é {self._saldo}")
      return None
  def consultar(self):
    print(f"Sr(a). {self.titular}, seu saldo é {self._saldo}€")


def main():
    nome = input("Qual é o teu nome --> ").strip()
    os.system("cls")
    Menu(ContaBancaria(nome))
    delay(67)
main()