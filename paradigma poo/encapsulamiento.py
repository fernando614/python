class Account:
    def __init__(self,balance):
        self.__balance = balance #protego mi variable
    def get_Balance(self):
        return f"Balance: {self.__balance}"
    #método para depositar
    def deposit(self,amount):
        if amount > 0:
            print(f"has depositado {amount}")
            self.__balance += amount
        else:
            print(f"No puedes depositar valores negativos {amount}")
    def withdraw(self,amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
        else:
            print(f"saldo insuficiente, no puedes retirar más de lo que tienes") 

my_account = Account(2000)

#deposito
my_account.deposit(-50)
print(my_account.get_Balance())

my_account.withdraw(1000)
print(my_account.get_Balance())