#permisos o modos -> r,a,w,a+,w+
with open("file.txt","w+",encoding="utf-8") as file:
    file.write("Fer\n")
    file.write("Palo\n")
    file.write("Bob\n")
    #función para llevar el cursor a la posición 0
    file.seek(0)
    content = file.read() #obtengo todo el contenidos
    print(content)#lo imprime mientras escribe