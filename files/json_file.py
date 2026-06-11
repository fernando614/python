import json
#esto es para leer el archivo json
with open("data.json","r",encoding="utf-8") as file:
    data = json.load(file)

    #iteramos el json y limpiamos esa información
    for item in data:
        print(f"Nombre: {item["name"]}")
        print(f"Edad: {item["age"]}")
        print(f"país: {item["addres"]["country"]}")

        for hobbie in item["hobbies"]:
            print(f"Hobbie: {hobbie}")
        print("*" * 20)

#ahora para escribir
person = {
        "name":"Fred",
        "age":"21",
        "hobbies" : ["play piano","paint walls"],
        "addres":{
            "street":"Narciso 3",
            "city":"CDMX",
            "country":"Mexico"
        }
    }

with open("data.json","r+",encoding="utf-8") as file:
    data = json.load(file)
    data.append(person)
    #muevo el cursor al inicio
    file.seek(0)
    #data lo que escribo, file es a donde escribo, y la indentación
    json.dump(data,file,indent=4)