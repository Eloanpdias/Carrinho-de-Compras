
from abc import ABC, abstractmethod
from fretes.frete_expresso import FreteExpresso
from fretes.retirada_loja import RetiradaLoja

class CriadorEntrega(ABC):

    @abstractmethod
    def criar_frete(self):
        pass


from fretes.frete_padrao import FretePadrao


class CriadorFretePadrao(CriadorEntrega):

    def criar_frete(self):
        return FretePadrao()


class CriadorFreteExpresso(CriadorEntrega):

    def criar_frete(self):
        return FreteExpresso()


class CriadorRetiradaLoja(CriadorEntrega):

    def criar_frete(self):
        return RetiradaLoja()
