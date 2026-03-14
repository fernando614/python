#los diccionarios son una estructura de datos muy utilizada en python para estructurar mejor la información
data = {
    "name":"bob",
    "age":"22",
    "country": "mexico",
    "hobbies": ["gym","swim","eat"],
    "addres": {
        "street":"narciso no.10",
        "city":"cdmx",
        "zip":"879809"
    }
}
print(data["name"])#output: bob
print(data["addres"]["city"])#output: cdmx
print(data)

#iterar por llaves e imprimirlas
for key in data:
    print(f"key: {key}")

#iterar por valores e imprirmlos
for value in data.values():
    print(f"value {value}")

#iterar por valor llave y valor
for key,value in data.items():
    print(f"{key} {value}")

for key,value in data["addres"].items():
    print(f"{key}:{value}")
    