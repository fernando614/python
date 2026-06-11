from functools import reduce #reduce es un acumulador, sumatoria strings etc.
def my_reduce(fn,list):
    result = list[0]#ya obtengo el primer valor
    for i in range(1,len(list)):
        result = fn(result,list[i])
    return result

numbers = [1,2,3,4,5]
total = my_reduce(lambda x,y: x + y,numbers)

print(total)

names = ["bob","fred","andy"]

concatenated = reduce(lambda x,y : x + ", " + y,names)
print(concatenated)