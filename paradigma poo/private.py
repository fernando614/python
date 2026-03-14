class Product:
    def __init__(self):
        #inicializo valores por defecto
        self.__products = []
        self.__total_price = 0
    #obtengo el valor total
    def get_total_price(self):
        return self.__total_price
    
    def add_product(self,item):
        self.__products.append(item)
        self.__calculate_total_price()#aquí accedo al método privado

    def __calculate_total_price(self):
        #tengo que volver a inicializar el valor a 0
        self.__total_price = 0
        for product in self.__products:
            self.__total_price += product["price"]

#hereda el comportamiento del padre
class ProductWithTaxt(Product):
    def __init__(self,tax_rate):
        super().__init__()
        self.__tax_rate = tax_rate

    #obtengo el total más el impuesto
    def get_total_price_with_tax(self):
        total_price = self.get_total_price()
        return total_price + (total_price * self.__tax_rate)

product = ProductWithTaxt(0.1)
#agrego mis productos como un diccionario
product.add_product({"name" : "laptop", "price" : 1000})
product.add_product({"name" : "mouse", "price" : 500})
print(product.get_total_price())
print(product.get_total_price_with_tax())


