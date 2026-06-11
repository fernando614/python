#esto cierra automaticamente el file
print("#primera forma")
with open("file.txt","r",encoding="utf-8") as file: #el segundo parametro es el permiso leer
    for line in file:
        print(f"Nombre: {line.strip()}")#imprime cada linea del file

print()
print("#segunda forma")
with open("file.txt","r",encoding="utf-8") as file:
    #lo guardo en una lista los nombres
    lines = file.readlines()#con este método leo las lineas
    for line in lines:
        print(f"Nombre: {line.strip()}")