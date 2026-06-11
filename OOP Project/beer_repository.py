from repository import Repository
from beer import Beer
#esto va a estar oculto para quién me está utilizando
#la abstraccion oculta los mecanismos que estamos usando
#no se tiene que enterar de esta programación   
class BeerRepository(Repository):
    #uso el concepto de abstracción y oculto el comportamiento/mecanismo del que de la clase abstracta
    def add(self,name:str,price:float) -> Beer:
        new_beer = Beer(self.next_id,name,price)
        self.beers.append(new_beer)
        self.next_id += 1
        return new_beer
    def delete(self, beer_id:int) -> bool:
        for beer in self.beers:
            if beer.id == beer_id:
                self.beers.remove(beer)
                return True
            
        return False
    
    def get_all(self) -> list[Beer]:
        return self.beers