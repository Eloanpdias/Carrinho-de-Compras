class CarrinhoCompras:
    def __init__(self):
        self.itens = []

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
