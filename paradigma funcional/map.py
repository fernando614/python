#map es una función de orden superior, voy a crear mi propio map
def my_map(fn,list):
    result = []
    for item in list:
        response = fn(item)#función de primera clase
        result.append(response)#transformo mi lista
    return result

numbers:list = [1,2,3,4,5]
list_transformed = my_map(lambda s : s * 2, numbers)

print(numbers)
print(list_transformed)

#ahora si con map de python
list_with_map = list(map(lambda s : s * 3, numbers))
print(list_with_map)