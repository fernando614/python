names:list[str] = ["bob","andy","fred"]

def first_and_last(names:list[str]) -> tuple[str,str]:
        return names[0],names[-1]

f_and_l = first_and_last(names)#recibo una tupla

print(f_and_l[0])
print(f_and_l[1])

numbers:tuple[int, ...] = [1,2,3,4,5]
print(numbers)