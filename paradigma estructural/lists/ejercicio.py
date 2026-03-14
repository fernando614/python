names = []

def menu():
    print("1._agregar nombre")
    print("2._elminar nombre")
    print("3._ver nombres")
    print("4._salir del programa")

def add():
    name = input("ingrese el nombre que quiere agregar: ")    
    names.append(name)
    names.sort()#ordeno y muestro que ya lo he agregado
    print(f"{name} ha sido agregado")

def delete():
    if len(names) == 0:
        print("lista vacía")
    else:
        name = input("ingrese el nombre que desea eliminar: ")
        if name in names:
            names.remove(name)
            print(f"{name} ha sido borrado")
            names.sort()#ordeno una vez que se haya eliminado el nombre
        else:
                print(f"{name} no existe en la lista")

def show():
    if len(names) == 0:
        print("lista vacía")
    for name in names:
        print(f"-{name}")

while True:
    menu()
    opc = input("seleccione una opción: ")

    if opc == '1':
        add()
    elif opc == '2':
        delete()
    elif opc == '3':
        show()
    elif opc == '4':
        print("saliendo del programa...")
        break
    else:
        print("opción inválida")