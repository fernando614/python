class Product:
    def __init__(self,id,name):
        self.id = id
        self.name = name
    def info(self):
        return f"{self.id}, {self.name}"

product = Product(1,"laptop")
print(product.info())