import csv
#el tercer parámetro newline lo dejamos vacio con "" para que no nos haga cosas raras python
with open("data.csv","w",newline="",encoding="utf-8") as file:
    #recibe un objeto writer que importo de csv
    writer = csv.writer(file)#le paso el file
    writer.writerow(["Name","Age","country"])
    writer.writerow(["Bob",22,"Mexico"])
    writer.writerow(["Andy",25,"Colombia"])
    writer.writerow(["Bob",20,"Argentina"])

#ahora para leer
with open("data.csv","r",newline="",encoding="utf-8") as file:
    reader = csv.reader(file)#le paso el file a leer  
    for row in reader:
        print(f"{row[0]}, {row[1]}, {row[2]}")#asi me lo imprime más limpio