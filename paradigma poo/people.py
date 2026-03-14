class People:
    def __init__(self,name,age):
        self.__name = name
        self.__age = age
    
    @property #esto lo que hace es dejarme acceder a este método como si fuera un atributo
    def info(self):
        return f"Nombre: {self.__name} Edad: {self.__age}"
    @property
    def age(self):
        return f"{self.__age}"
    
    @age.setter #este es el método setter pero para que exista debo crear un property antes
    def age(self,value):
        if value < 0:
            print("la edad no puede ser negativa")
        else:
            self.__age = value
    
people = People("bob",22)
print(people.info)

people.age = -1 #protege de negativos
print(people.age)
    
