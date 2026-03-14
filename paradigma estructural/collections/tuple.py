#la tupla es inmutable
#numbers = (1,2,3,4,5)así de define una tupla con paréntesis

#print(numbers) no se le pueden agregar nuevos valores
def stadistics(list):
    total = sum(list)
    count = len(list)
    average = 0
    #validación par que no venga vacía
    if count > 0:
        average = total / count
        return total,count,average
numbers = [1,2,3,4,5]
getStadisctics = stadistics(numbers)
print(getStadisctics)
print(type(getStadisctics))