from abc import ABC, abstractmethod
from beer import Beer

class Repository(ABC):
    def __init__(self):
        self.beers:list[Beer] = []
        #id para identificar el último id que hemos agregado
        self.next_id = 1

    #métodos abstractos defino el que se va hacer más no cómo, eso depende de quién implemente repository
    @abstractmethod
    def add(self,name:str,price:float) -> Beer:
        pass

    @abstractmethod
    def delete(self,beer_id: int) -> bool:
        pass
    
    @abstractmethod
    def get_all(self) -> list[Beer]:
        pass