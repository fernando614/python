#importo módulo para iterar sobre cualquier cosa
from typing import Iterable

names:set[str] = {"andy","bob","fred"}
numbers:tuple[int,...] = (1,2,3,4,5)
users:dict[int,str] = {
    1:"pepe",
    2:"rodrigo",
    3:"carlos"
}

#método que recibe cualquier iterable
def show(items:Iterable[str]) -> None:
    for item in items:
        print(item)

#itero sobre el diccionario de usuarios
for id,name in users.items():
    print(f"id: {id} name: {name}")

show(names)
show(numbers)