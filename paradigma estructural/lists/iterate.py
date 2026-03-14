names = ["bob","andy","fred"]

#iterar usando for
for name in names:
    print(f"Name: {name}")
print("------------")
#usando enumerate para saber el índice
for index,name in enumerate(names):
    print(f"{index+1} Nombre: {name}")
print("------------")
#usando range
for name in range(len(names)):
    print(f"Nombre: {name}")
print("------------")
#usando while no recomendado
i = 0
while i < len(names):
    print(f"Nombre: {names[i]}")
    i+=1