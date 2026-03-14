#defino mi set, es una colección que no me permite duplicados
numbers = {1,2,3,4,4,5,6,6}
print(numbers)#elimina los duplicados

#solo me va agregar el 7 porque no existe
numbers.add(1)
numbers.add(2)
numbers.add(7)

print(numbers)

my_list = list(numbers)
print(my_list)

#también es iterable
for i in numbers:
    print(i)