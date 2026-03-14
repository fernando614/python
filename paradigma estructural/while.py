#ejemplo usando while
count = 0
while count < 10:
    print(count)
    count +=1
print("**********************")
count2 = 0
#imprime los números primos
while count2 < 10:
    count2 += 1
    if count2 % 2 == 0:
        continue
    print(count2)

#imprime hasta que diga que no se sale
result = True
while result:
    print("do you want to continue?")
    res = input()

    if res == "n":
        result = False