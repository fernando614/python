names = ["bob","fred","andy"]

names.append("froz")
print(names)

names.insert(1,"paloma")
print(names)

names.remove("andy")#remueve el elemento
print(names)

name = names.pop(1)#guarda el string paloma no le elimina como el remove
print(f"{"Nombre extaido: " + name}")
print(names)

#editar un valor
names[0] = "fer"
print(names)