class CarrinhoCompras:
    def __init__(self):
        self.itens = []
        self.frete = None
        self.cupom = None

    def adicionar_item(self, item):
        self.itens.append(item)

    def remover_item(self, produto):
        for item in self.itens:
            if item.produto == produto:
                self.itens.remove(item)
                break

    def listar_itens(self):
        for item in self.itens:
            print("Produto:", item.produto.nome)
            print("Quantidade:", item.quantidade)
            print("Preço total:", item.produto.preco * item.quantidade)
            print()

    def calcular_subtotal(self):
        subtotal = 0

        for item in self.itens:
            subtotal += item.produto.preco * item.quantidade

        return subtotal

    def definir_frete(self, frete):
        self.frete = frete

    def definir_cupom(self, cupom):
        self.cupom = cupom

    def calcular_total(self):
        subtotal = self.calcular_subtotal()
        desconto = 0

        if self.cupom is not None:
            desconto = self.cupom.calcular_desconto(subtotal)

        valor_frete = 0

        if self.frete is not None:
            valor_frete = self.frete.calcular_frete()

        return subtotal - desconto + valor_frete