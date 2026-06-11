#mismo caso que con map, pero ahora con filter
#la programación funcional se centra en el que más no en el como
def my_filer(fn,list):
    result = []
    for item in list:
        if fn(item):#me devuelve un booleano
            result.append(item)#y si vienen como verdadero lo agrego  
    return result

numbers = [1,2,3,4,5,6,7,8,9]
even = my_filer(lambda s : s % 2 == 0,numbers)
print(even)

#usando la función filter
tri = list(filter(lambda s : s % 3 == 0, numbers))
print(tri)