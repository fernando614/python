#callable recibe algo y lo devuelve
from typing import Callable
def add(x:int,y:int) -> int:
    return x + y
#fn es de tipo callable
fn:Callable[[int,int],int] = add

print(fn(5,5))

def each(list:list[int],func:Callable[[int],int]) -> None:
    for item in list:
        print(func(item))

def square(x:int) -> int:
    return x * x

#le paso una lista y una función que recibe y devuelve el mismo tipo que el parámetro de each
each([1,2,3],square)