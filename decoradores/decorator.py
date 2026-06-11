#es basicamente una función de orden superior
def decorator(fn): #recibe función
    def wrapper(): #función que envuelve
        print("inicio")
        fn()
        print("fin")
    return wrapper

def hi():
    print("hi")

dec = decorator(lambda:print("hi")) #o llamar a hi() directamente

dec()

#aquí usamos el decorador solo tiene que ser el nombre de la función
def separator(fn):
    def wrapper(*args):
        print("-"*20)
        fn(*args)
    return wrapper
@separator #ya no tengo que hacer lo de arriba
def greet(name:str) -> None:
    print(name)

greet("bob")
greet("andy")
greet("fred")

