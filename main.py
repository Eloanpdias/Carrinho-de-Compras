from modelos.produto import Produto
from modelos.item_carrinho import ItemCarrinho
from modelos.carrinho import CarrinhoCompras
from modelos.cupom import Cupom
from fretes.frete_padrao import FretePadrao
from fretes.frete_expresso import FreteExpresso
from fretes.retirada_loja import RetiradaLoja

# Testando a classe Produto
teclado = Produto("Teclado", 150.00)
mouse = Produto("Mouse", 100.00)

print("Produto:", teclado.nome)
print("Preço: R$", teclado.preco)

print("Produto:", mouse.nome)
print("Preço: R$", mouse.preco)

# Testando a classe CarrinhoCompras
carrinho = CarrinhoCompras()

carrinho.adicionar_item(ItemCarrinho(teclado, 2))
carrinho.adicionar_item(ItemCarrinho(mouse, 1))

print("\n--- Produtos no Carrinho ---")
carrinho.listar_itens()

print("Subtotal: R$", carrinho.calcular_subtotal())

# Testando cupons de desconto
cupom_percentual = Cupom("percentual", 10)
cupom_fixo = Cupom("fixo", 30)

print("\n--- Testando Cupons ---")

print("Desconto percentual: R$", cupom_percentual.calcular_desconto(carrinho.calcular_subtotal()))

print("Desconto fixo: R$", cupom_fixo.calcular_desconto(carrinho.calcular_subtotal()))

# Testando modalidades de frete
frete_padrao = FretePadrao()
frete_expresso = FreteExpresso()
retirada_loja = RetiradaLoja()

print("\n--- Testando Fretes ---")

print("Frete padrão: R$", frete_padrao.calcular_frete())
print("Frete expresso: R$", frete_expresso.calcular_frete())
print("Retirada na loja: R$", retirada_loja.calcular_frete())