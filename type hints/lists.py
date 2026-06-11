class Beer:
    def __init__(self, name:str):
        self.name = name

#lista del tipo cervezas
beers:list[Beer] = [
    Beer("Erdinger"),
    Beer("Corona"),
    Beer("Tecate")
]
def show(beers:list[Beer]) -> None: #con none quiere decir que voy hacer algo pero no devolver nada como el void en java
    for beer in beers:
        print(beer.name)

show(beers)#imprime los nombres de las cervezas

#esto es aparte no tiene nada que ver con Beer class
print("---------------------------------")
names:list[str] = ["bob","fred","andy"]

for name in names:
    print(name)