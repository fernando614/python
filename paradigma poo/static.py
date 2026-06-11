class Operation:
    
    total_operations = 0

    @staticmethod
    def add(x,y):
        return x + y
    @classmethod #a este hay que pasarle cls como parámetro
    def mul(cls,x,y):
        cls.total_operations += 1
        return x * y
    
print(Operation.add(2,2))#4
print(Operation.mul(2,2))#4
print(Operation.total_operations)#1