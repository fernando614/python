#funcion sorted pasar el elemento a comparar

people = [
    {"name":"karla","age":30},
    {"name":"pedro","age":43},
    {"name":"bob","age":21},
    {"name":"fred","age":9},
    {"name":"andy","age":17}
]

def sort_by_age(person):
    return person["age"]

#recibe lista de diccionarios, y una función de primera clase que es la de arriba recibe la función
people_sorted = sorted(people, key=sort_by_age)

print(people_sorted)

people_sorted_by_name = sorted(people, key= lambda person: person["name"])#también se le puede agregar un tercer parámetro reverse
print(people_sorted_by_name)