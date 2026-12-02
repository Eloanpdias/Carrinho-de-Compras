
from abc import ABC, abstractmethod


class Frete(ABC):

    @abstractmethod
    def calcular_frete(self):
        pass
