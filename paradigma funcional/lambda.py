#solo escribo lambda literalmente y en este caso devuelve algo y lo guardo en una variale
hi = lambda : "hi"
#son funciones de primera clase
print(hi())

add = lambda a,b: a + b

print(add(10,10))

#conjunto de operaciones
operations = {
    "add" : lambda a,b: a + b,
    "mul" : lambda a,b: a * b,
    "div" : lambda a,b: a / b
}

print(operations["add"](10,10))#20
print(operations["mul"](4,4))

def opr(list: list[int],func) -> int:
    for e in list:
        func(e)
#le paso la lista y la lambda como parámetro
print(opr([1,2,3],lambda a : print(a + 10)))
