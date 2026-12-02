from modelos.produto import Produto
from modelos.item_carrinho import ItemCarrinho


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