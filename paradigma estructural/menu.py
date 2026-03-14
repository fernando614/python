# Función que muestra el menú de opciones
def menu():
    print("1._define rate")          # Opción para definir la tasa de cambio
    print("2._convert currency")     # Opción para convertir una cantidad de dinero
    print("3._exit")                 # Opción para salir del programa
    print("select an option")
    opc = int(input())               # Lee la opción que el usuario escribe
    return opc                       # Regresa la opción elegida


# Función para pedir la tasa de cambio
def getRate():
    print("enter the rate of dollar") # Pide al usuario la tasa de cambio
    rate = float(input())             # Lee la tasa (número decimal)
    return rate                       # Regresa la tasa ingresada


# Función para convertir la cantidad usando la tasa
def convert_currency(rate):
    print("enter the quantity to convert")  # Pide la cantidad a convertir
    amount = int(input())                   # Lee la cantidad
    return amount * rate                    # Multiplica la cantidad por la tasa


option = 0   # Variable que guardará la opción del menú
rate = 0     # Variable que guardará la tasa de cambio

# Ciclo que se ejecuta hasta que el usuario elija la opción 3 (salir)
while option != 3:
    option = menu()   # Muestra el menú y guarda la opción elegida

    if option == 1:   # Si el usuario elige definir la tasa
        rate = getRate()   # Guarda la tasa ingresada

    elif option == 2:      # Si el usuario quiere convertir moneda
        if rate == 0:      # Si todavía no se ha definido la tasa
            print("try again...")  # Muestra mensaje de error
            continue               # Regresa al inicio del ciclo

        # Si ya hay tasa definida, hace la conversión
        converted_amount = convert_currency(rate)

        # Muestra el resultado de la conversión
        print(f"total converted {converted_amount}")

    elif option == 3:      # Si el usuario decide salir
        print("exiting program...")

    else:                  # Si el usuario escribe una opción inválida
        print("invalid option")