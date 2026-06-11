def fn(*args):
    print(type(args))

    for arg in args:
        print(arg)
#args inmutable
fn(1,2,3,4,5)
#recibe cualquier cosa
def concat(*args):
    result = ""
    
    for arg in args:
        result += arg
    
    return result

print(concat('a','b','c'))

#ahora con lambdas

def queue(*args):

    for arg in args:
        arg()
#paso una cola de procesos
queue(lambda:print("Hola"),lambda:print("Me llamo"),lambda:print("fer"))