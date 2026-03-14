class Product:
    def __init__(self,id,name):
        self.__id = id
        self.__name = name
    #es cómo el método equals de java
    def __eq__(self, other):
        if not isinstance(other,Product):
            return NotImplemented
        if self.__id == other.__id and self.__name == other.__name:
            return True
        return False

product1 = Product(1,"laptop")
product2 = Product(1,"laptop")

print(product1 == product2)#son son iguales por el método eq