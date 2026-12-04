import os
import re
import sys
from time import sleep

import funções


class Automovel:
    def __init__(self, marca, modelo, matricula, ano, tarifa_diaria):
        self.marca = marca
        self.modelo = modelo
        self._matricula = matricula
        self.ano = ano
        self.tarifa_diaria = tarifa_diaria

    def get_matricula(self):
        return self._matricula

    def set_tarifa(self, tarifa_diaria):
        self.tarifa_diaria = tarifa_diaria

    def get_tarifa_diaria(self):
        return self.tarifa_diaria

    def exibir_dados(self, numero):
        tarifa = f"{self.tarifa_diaria:.2f}".replace(".", ",")
        print(
            f"[{numero}] {self.marca} {self.modelo} ({self.ano})"
            f" | {self._matricula} | {tarifa} €/dia"
        )


def cls():
    if sys.stdout.isatty():
        os.system("cls" if os.name == "nt" else "clear")


def ler_texto(pergunta):
    while True:
        texto = input(pergunta).strip()
        if texto:
            return texto
        print("Preenche este campo.")


def ler_ano():
    while True:
        ano = input("Ano: ").strip()
        if re.fullmatch(r"[0-9]{4}", ano):
            return ano
        print("Introduz um ano com quatro algarismos, como 2020.")


def ler_tarifa():
    while True:
        tarifa = funções.tri_float("Tarifa diária em euros (ex.: 25.50): ")
        if tarifa > 0:
            return tarifa
        print("A tarifa tem de ser superior a zero.")


def criar_automovel(lista_automoveis):
    marca = ler_texto("Marca: ")
    modelo = ler_texto("Modelo: ")
    while True:
        matricula = ler_texto("Matrícula: ").upper()
        if re.fullmatch(r"^[A-Z0-9]{2}-[A-Z0-9]{2}-[A-Z0-9]{2}$",matricula):
          if all(auto.get_matricula() != matricula for auto in lista_automoveis):
            break
          print("Essa matrícula já está registada.")
        else:
            print("Matricula precisa ser MM-MM-MM")

    ano = ler_ano()
    tarifa = ler_tarifa()
    lista_automoveis.append(Automovel(marca, modelo, matricula, ano, tarifa))
    print("Automóvel registado.")


def visualizar_automoveis(lista_automoveis):
    if not lista_automoveis:
        print("Não há automóveis para mostrar.")
    for numero, automovel in enumerate(lista_automoveis, start=1):
        automovel.exibir_dados(numero)


def escolher_automovel(lista_automoveis):
    visualizar_automoveis(lista_automoveis)
    if not lista_automoveis:
        return None

    while True:
        numero = funções.tri_int("\nNúmero do automóvel (0 para voltar): ")
        if numero == 0:
            return None
        if 1 <= numero <= len(lista_automoveis):
            return lista_automoveis[numero - 1]
        print("Esse número não está na lista.")


def alterar_tarifa(lista_automoveis):
    automovel = escolher_automovel(lista_automoveis)
    if automovel is not None:
        automovel.set_tarifa(ler_tarifa())
        print("Tarifa atualizada.")


def eliminar_automovel(lista_automoveis):
    automovel = escolher_automovel(lista_automoveis)
    if automovel is not None:
        lista_automoveis.remove(automovel)
        print("Automóvel eliminado.")


def calcular_aluguer(lista_automoveis):
    automovel = escolher_automovel(lista_automoveis)
    if automovel is None:
        return

    while True:
        dias = funções.tri_int("Número de dias: ")
        if dias > 0:
            break
        print("O aluguer tem de durar pelo menos um dia.")

    total = dias * automovel.get_tarifa_diaria()
    valor = f"{total:.2f}".replace(".", ",")
    print(f"Total a pagar: {valor} €")


def alterar_dados(lista_automoveis):
    automovel = escolher_automovel(lista_automoveis)
    if automovel is not None:
        automovel.marca = ler_texto("Nova marca: ")
        automovel.modelo = ler_texto("Novo modelo: ")
        automovel.ano = ler_ano()
        print("Dados atualizados.")


def consultar_por_marca(lista_automoveis):
    if not lista_automoveis:
        visualizar_automoveis(lista_automoveis)
        return
    marca = ler_texto("Marca a procurar: ").casefold()
    resultados = [auto for auto in lista_automoveis if auto.marca.casefold() == marca]
    visualizar_automoveis(resultados)


def contar_automoveis(lista_automoveis):
    print(f"Total de automóveis registados: {len(lista_automoveis)}")


def ordenar_por_tarifa(lista_automoveis):
    lista_automoveis.sort(key=Automovel.get_tarifa_diaria)
    visualizar_automoveis(lista_automoveis)


def menu(lista_automoveis):
    opcoes = {
        "1": ("Registar automóvel", criar_automovel),
        "2": ("Ver automóveis", visualizar_automoveis),
        "3": ("Alterar tarifa", alterar_tarifa),
        "4": ("Eliminar automóvel", eliminar_automovel),
        "5": ("Calcular aluguer", calcular_aluguer),
        "6": ("Editar dados do automóvel", alterar_dados),
        "7": ("Procurar por marca", consultar_por_marca),
        "8": ("Contar automóveis", contar_automoveis),
        "9": ("Ordenar por tarifa", ordenar_por_tarifa),
    }

    while True:
        cls()
        funções.inicio("ALUGUER DE AUTOMÓVEIS")
        for numero, (titulo, _) in opcoes.items():
            print(f"[{numero}] {titulo}")
        print("[0] Sair")

        opcao = input("\nEscolhe uma opção: ").strip()
        if opcao == "0":
            cls()
            funções.delay(2)
            print()
            return
        if opcao not in opcoes:
            print("Escolhe uma opção de 0 a 9.")
            sleep(1)
            continue

        titulo, acao = opcoes[opcao]
        cls()
        print(titulo)
        funções.linha()
        acao(lista_automoveis)
        input("\nPrima ENTER para voltar ao menu...")


def main():
    menu([])


if __name__ == "__main__":
    main()