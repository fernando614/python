#este es un diccionario lo que devuelve
def some(**kwargs):
    
    for key,value in kwargs.items():
        print(f"{key} {value}")

some(name = "bob",age = 22)#en automático sabe que pasarle

