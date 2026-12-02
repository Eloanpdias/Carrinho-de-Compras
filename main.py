from modelos.produto import Produto
from modelos.item_carrinho import ItemCarrinho
from modelos.carrinho import CarrinhoCompras
from modelos.cupom import Cupom
from fretes.frete_padrao import FretePadrao
from fretes.frete_expresso import FreteExpresso
from fretes.retirada_loja import RetiradaLoja
from fabricas.criador_entrega import (
    CriadorFretePadrao,
    CriadorFreteExpresso,
    CriadorRetiradaLoja
)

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

# Testando as fábricas de frete
criador_padrao = CriadorFretePadrao()
criador_expresso = CriadorFreteExpresso()
criador_retirada = CriadorRetiradaLoja()

frete1 = criador_padrao.criar_frete()
frete2 = criador_expresso.criar_frete()
frete3 = criador_retirada.criar_frete()

print("\n--- Testando Fábricas ---")

print("Frete padrão: R$", frete1.calcular_frete())
print("Frete expresso: R$", frete2.calcular_frete())
print("Retirada na loja: R$", frete3.calcular_frete())

carrinho.definir_frete(frete1)
carrinho.definir_cupom(cupom_percentual)

print("\n--- Resumo da Compra ---")
print("Subtotal: R$", carrinho.calcular_subtotal())
print("Desconto: R$", cupom_percentual.calcular_desconto(carrinho.calcular_subtotal()))
print("Frete: R$", frete1.calcular_frete())
print("Total: R$", carrinho.calcular_total())

print("\n--- Testando Troca de Fretes ---")

carrinho.definir_frete(frete2)
print("Total com frete expresso: R$", carrinho.calcular_total())

carrinho.definir_frete(frete3)
print("Total com retirada na loja: R$", carrinho.calcular_total())