#listas son una estructura de datos para ordenar y presentar información
numbers = [1,2,3,4,5]

def show(list):
    print(list)

show(numbers)

#son un objeto mutable
numbers[0] = True
numbers[-1] = False
show(numbers)

#función append()
numbers.append("bob")
show(numbers)

#función para extender valores en listas
numbers.extend([6,7,8])
show(numbers)