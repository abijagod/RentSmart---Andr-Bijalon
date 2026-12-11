class Imovel:
    def __init__(self, tipo, quartos, vagas, criancas):
        self.tipo = tipo
        self.quartos = quartos
        self.vagas = vagas
        self.criancas = criancas

        if tipo == "Apartamento":
            self.aluguel_base = 700
        elif tipo == "Casa":
            self.aluguel_base = 900
        else:
            self.aluguel_base = 1200

    def adicional_quartos(self):
        if self.quartos == 2:
            if self.tipo == "Apartamento":
                return 200
            elif self.tipo == "Casa":
                return 250
        return 0

    def adicional_garagem(self):
        if self.vagas == 0:
            return 0
        elif self.tipo == "Estúdio":
            return 250 + (self.vagas - 2) * 60
        else:
            return 300

    def calcular_desconto(self):
        total = self.aluguel_base + self.adicional_quartos() + self.adicional_garagem()
        if self.tipo == "Apartamento" and not self.criancas:
            return round(total * 0.05, 2)
        return 0

    def calcular_aluguel(self):
        total = self.aluguel_base + self.adicional_quartos() + self.adicional_garagem()
        return round(total - self.calcular_desconto(), 2)
