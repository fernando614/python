numbers = (1,2,3,4,5)#objeto inmutable
my_list = list(numbers)#cambio el tipo a lista
my_list.append(6)
print(my_list)
print(type(my_list))

my_tuple = tuple(my_list)
print(my_tuple)