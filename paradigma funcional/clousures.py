from typing import Callable
#recibe una función de orden superior que puede devolver un función
#clousure permite mantener un estado de una variable en una función

def mul(number:int) -> Callable[[int],int]:
    def multiply(number2: int) -> int:
        return number * number2
    return multiply

#guardo función en variable double
double:Callable[[int],int] = mul(2) #este dos se guarda en double
#le paso a double un 5 que va a multiplicar con el dos estático
print(double(5))

#aquí podría crear otro estado para que multiplique al 3 por ejemplo

def hi() -> Callable[[str],int]:
    count:int = 0
    def get_count(name:str) -> int:
        nonlocal count #le digo que estoy usando la variable count de hi
        count += 1
        print(f"Hi {name}")
        return count #incremento contador
    return get_count

my_counter: Callable[[str],int] = hi() #guarda la función que devuelva esto
print(my_counter("Bob"))
print(my_counter("Fred"))
print(my_counter("Andy"))