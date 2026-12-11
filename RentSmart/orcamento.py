import csv


class Orcamento:
    def __init__(self, imovel, parcelas):
        self.imovel = imovel
        self.parcelas = parcelas
        self.taxa_contratual = 2000

    def valor_parcela(self, mes):
        valor = round(self.taxa_contratual / self.parcelas, 2)
        if mes < self.parcelas:
            return valor
        elif mes == self.parcelas:
            return round(self.taxa_contratual - valor * (self.parcelas - 1), 2)
        else:
            return 0

    def exibir_resumo(self):
        aluguel = self.imovel.calcular_aluguel()
        print("\n--------- ORÇAMENTO RENTSMART ---------")
        print("Imóvel:", self.imovel.tipo)
        if self.imovel.tipo != "Estúdio":
            print("Quartos:", self.imovel.quartos)
        print("Vagas:", self.imovel.vagas)
        print(f"Aluguel-base: R$ {self.imovel.aluguel_base:.2f}")
        print(f"Adicional de quartos: R$ {self.imovel.adicional_quartos():.2f}")
        print(f"Adicional de garagem: R$ {self.imovel.adicional_garagem():.2f}")
        print(f"Desconto: R$ {self.imovel.calcular_desconto():.2f}")
        print(f"Aluguel mensal: R$ {aluguel:.2f}")
        print("\n--------- TAXA CONTRATUAL ---------")
        print(f"Taxa contratual: R$ {self.taxa_contratual:.2f}")
        print("Quantidade de parcelas:", self.parcelas)
        print(f"Valor da primeira parcela: R$ {self.valor_parcela(1):.2f}")
        if self.parcelas > 1:
            print(f"Valor da última parcela: R$ {self.valor_parcela(self.parcelas):.2f}")
        print(f"Total do primeiro mês: R$ {aluguel + self.valor_parcela(1):.2f}")
        print(f"Total dos 12 meses: R$ {aluguel * 12 + self.taxa_contratual:.2f}")

    def gerar_csv(self):
        aluguel = self.imovel.calcular_aluguel()
        with open("projecao.csv", "w", newline="", encoding="utf-8") as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow(["Mes", "Aluguel", "Parcela contratual", "Total"])
            for mes in range(1, 13):
                parcela = self.valor_parcela(mes)
                total = aluguel + parcela
                escritor.writerow([mes, f"{aluguel:.2f}", f"{parcela:.2f}", f"{total:.2f}"])
