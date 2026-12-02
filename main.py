class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

class ItemCarrinho:
    def __init__(self, produto, quantidade):
        self.produto = produto
        self.quantidade = quantidade

# Testando a classe Produto
teclado = Produto("Teclado", 150.00)
mouse = Produto("Mouse", 100.00)

print("Produto:", teclado.nome)
print("Preço: R$", teclado.preco)

print("Produto:", mouse.nome)
print("Preço: R$", mouse.preco)

# Testando a classe ItemCarrinho
item = ItemCarrinho(teclado, 2)

print("Produto no carrinho:", item.produto.nome)
print("Quantidade:", item.quantidade)
print("Preço total:", item.produto.preco * item.quantidade)