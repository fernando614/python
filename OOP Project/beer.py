class Beer:
    def __init__(self,id:int,name:str,price:float):
        self.id = id
        self.name = name
        self.price = price
    
    def info(self) -> str:
        return f"Id: {self.id} | Name: {self.name} - ${self.price}"
    #método mágico
    def __str__(self) -> str:
        return self.info()