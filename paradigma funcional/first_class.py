#función de primera orden quiere decir que puedo guardar en una variable un función
def hi(first:str,last:str) -> str:
    return f"Hi {first} {last}"

fn = hi

message = fn("bob","lopez")
print(message)

#puedo guardar funciones en una lista

def sum(x:int,y:int) -> int:
    return x + y

def mul(x:int,y:int) -> int:
    return x * y

lts = [sum,mul]#guardo dos funciones

for fn in lts:
    print(fn(6,2))