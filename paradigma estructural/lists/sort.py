numbers = [10,3,1,8,4,3]

numbers.reverse()#solo cambia el orden no los ordena
print(numbers)

numbers.sort()
print(numbers)#los ordena
numbers.sort(reverse=True) #los ordena descendentemente
print(numbers)

names = ["fred","bob","andy"]
names.sort()
print(names)#ordena los nombres pero no ordena string como números ejemplo: "1"
