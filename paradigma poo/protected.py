class Employee:
    def __init__(self,name,department):
        self.name = name
        #atributo protected
        self._departement = department
    
class Manager(Employee):
    def __init__(self, name, department,salary):
        super().__init__(name, department)
        self.__salary = salary

    def display(self):
        return f"{self.name}-{self._departement} tiene un salario de {self.__salary}"

manager = Manager("bob","it",16000)
print(manager._departement)#imprimo elemento protegido con un solo guión
print(manager.display())