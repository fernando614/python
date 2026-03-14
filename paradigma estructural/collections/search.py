names = ["bob","andy","fred"]

unique_names = set(names)#convierto a la lista a un set para buscar más fácil un nombre 

while True:
    name = input("ingrese un nombre(presione 3 para salir): ")

    if name == "3":
        print("saliendo del programa...")
        break
    if name in unique_names:
        print(f"{name} si existe en la lista")
    else:
        print(f"{name} no existe en la lista")