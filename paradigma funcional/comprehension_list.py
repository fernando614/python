salaries = [10000,20000,15000,8000,40000,42000]
#vieja forma 
new_salaries : list = []

for salarie in salaries:
    salarie_with_format = f"$ {salarie}"
    new_salaries.append(salarie_with_format)

print(new_salaries)

#nueva forma
new_salaries_with_list = [f"$ {salarie}" for salarie in salaries]#funciona igual que arriba
print(new_salaries_with_list)

new_salaries_with_condition = [f"$ {salarie}" for salarie in salaries if salarie > 40000]
print(new_salaries_with_condition)
#ahora con caractares
characters = [char for char in "bob"]
print(characters)#imprime una lista