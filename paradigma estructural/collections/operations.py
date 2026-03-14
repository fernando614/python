names1 = {"bob","fred","andy","froz"}
names2 = {"bob","ana","pedro","froz"}

#uno los sets es decir hago un union
all_names = names1 | names2
print(all_names)

all_names2 = names1 & names2
print(all_names2)#imprime la interseccción con el anperson

all_names3 = names1 - names2
print(all_names3)#imprime los elementos que names2 no tiene de names1

all_names4 = names2 - names1
print(all_names4)#impriem los elementos que names1 no tiene en de names2
all_names5 = names1 ^ names2
print(all_names5)#imprime la diferencia de ambos conjuntos es decir los que no se repiten