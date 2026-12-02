
from modelos.produto import Produto
from modelos.item_carrinho import ItemCarrinho
from modelos.carrinho import CarrinhoCompras
from modelos.cupom import Cupom

from fabricas.criador_entrega import (
    CriadorFretePadrao,
    CriadorFreteExpresso,
    CriadorRetiradaLoja
)


# Criando os produtos
teclado = Produto("Teclado", 150.00)
mouse = Produto("Mouse", 100.00)


# Criando o carrinho e adicionando produtos
carrinho = CarrinhoCompras()

carrinho.adicionar_item(ItemCarrinho(teclado, 2))
carrinho.adicionar_item(ItemCarrinho(mouse, 1))


# Criando o cupom de desconto
cupom = Cupom("percentual", 10)
carrinho.definir_cupom(cupom)

# Criando as modalidades de frete através das fábricas
criador_padrao = CriadorFretePadrao()
criador_expresso = CriadorFreteExpresso()
criador_retirada = CriadorRetiradaLoja()

frete_padrao = criador_padrao.criar_frete()
frete_expresso = criador_expresso.criar_frete()
frete_retirada = criador_retirada.criar_frete()


# Definindo o frete padrão
carrinho.definir_frete(frete_padrao)


# Exibindo os produtos
print("--- Produtos no Carrinho ---")
carrinho.listar_itens()


# Exibindo o resumo da compra
print("--- Resumo da Compra ---")
print("Subtotal: R$", carrinho.calcular_subtotal())
print("Desconto: R$", cupom.calcular_desconto(carrinho.calcular_subtotal()))
print("Frete: R$", frete_padrao.calcular_frete())
print("Total: R$", carrinho.calcular_total())


# Testando a troca de modalidades de frete
print("\n--- Testando Troca de Fretes ---")

carrinho.definir_frete(frete_expresso)
print("Total com frete expresso: R$", carrinho.calcular_total())

carrinho.definir_frete(frete_retirada)
print("Total com retirada na loja: R$", carrinho.calcular_total())
