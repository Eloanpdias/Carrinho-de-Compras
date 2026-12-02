class Cupom:
    def __init__(self, tipo, valor):
        self.tipo = tipo
        self.valor = valor

    def calcular_desconto(self, subtotal):
        if self.tipo == "percentual":
            desconto = subtotal * (self.valor / 100)

        elif self.tipo == "fixo":
            desconto = self.valor

        else:
            desconto = 0

        if desconto > subtotal:
            desconto = subtotal

        return desconto