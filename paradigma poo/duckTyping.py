#este concepto se centra en que el objeto tenga el comportamiento más no el tipo en si
def show(obj):
    #recibe cualquier objeto que tenga el método calculate
    result = obj.calculate()
    print(result)

class Circle:
    def __init__(self,radius):
        self.radius = radius
    
    def calculate(self):
        return 3.14 * self.radius ** 2
    
circle = Circle(5)
show(circle)