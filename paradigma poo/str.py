class Beer:
    def __init__(self,name,price):
        self.__name = name
        self.__price = price
    #es como el toString de java 
    def __str__(self):
        return f"{self.__name} cuesta {self.__price}"
    #método repr es cómo la manera en la que el programador va a ver la información del objeto
    def __repr__(self):
        return f"Beer(name = '{self.__name}' price = {self.__price})"
beer = Beer("delirium",37)
print(beer)

#fuerzo a llamar al repr aunque este str
print(repr(beer))
