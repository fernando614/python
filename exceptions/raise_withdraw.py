def withdraw_money(balance:float,amount:float) -> float:
    if amount <= 0:
        raise ValueError("El monto a retirar debe ser mayour a cero.")#lanzo exception personalizada
    
    if amount > balance:
        raise RuntimeError("Fondos insuficientes")
    
    return balance - amount
    
try:
    current_balance = float(input("Escribe tu saldo actual: "))
    withdraw_amount = float(input("Escribe la cantidad a retirar: "))
    new_balance = withdraw_money(current_balance,withdraw_amount)
    print(f"Retiro realizado exitosamente, saldo restante: {new_balance}")
except ValueError as error: #le pongo nombre a la exception que venga
    print(f"Error: {error}")

except RuntimeError as error:
    print(f"Error: {error}")