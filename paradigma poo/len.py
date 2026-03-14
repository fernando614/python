class ShoopingCart:
    def __init__(self):
        self.__items = []

    def add_item(self,item):
        self.__items.append(item)
    #método mágico para obtener la longitud
    def __len__(self):
        return len(self.__items)

shoopingCart = ShoopingCart()

shoopingCart.add_item("laptop")
shoopingCart.add_item("mouse")
shoopingCart.add_item("keyboard")

#utilizo len() para imprimir y usar el método mágico de arriba len, no se puede usar sin la implementación del método mágico
print(len(shoopingCart))#ouput 3 elementos
