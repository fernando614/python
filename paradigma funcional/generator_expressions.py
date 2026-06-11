#sirven para obtener los valores cuando los necesito una vez, cuando ya los ocupe, ya no puedo usarlos
numbers = [1,2,3,4,5,6,7,8,9]

#comprehensionList
numbers_2 = [x * 2 for x in numbers]
print(numbers_2)

numbers_3 = (x * 3 for x in numbers)
print(numbers_3)#imprime el objeto
print("x"*20)
#itero para obtener cada valor
for x in numbers_3:
    print(x)

print("x"*20)
#también puedo filtrar
even = (x for x in numbers if x % 2 == 0)
for x in even:
    print(x)