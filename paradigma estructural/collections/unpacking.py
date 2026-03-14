data = ("Fernando",21,"México")
#puedo desenpaquetar la información con variables
name, age, country = data
print(name,age,country)
#las variables tienene que coincidir con el número de elementos de una tupla
print("-----------------------")

numbers = (1,2,3,4,5)
first, *last_numbers = numbers
print(first)
print(last_numbers)#imprime una lista

f,*middle,l = numbers
print(f)
print(middle)#imprime la lista de enmedio
print(l)

#también se puede con strings
name = "bob"

l1,*rest_letters = name
print(l1)
print(rest_letters)