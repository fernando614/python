class PaymentValidation:
    #método para validar un pago, dentro de mis reglas de negocio
    def validate(self,payment):
        if payment.amount <= 0:
            print("monto inválido")
            return False
        return True
    
#si necesito otra validation por lo que sea creo otra clase
class PaymentLimit:
    def __init__(self,limit):
        self.limit = limit
        
    def validate(self,payment):
        if payment.amount <= 0:
            print("monto inválido")
            return False
        if payment.amount > self.limit:
            print(f"monto superó limite")
            return False
        return True
class Payment:
    #hago la composición mediante el objeto validation
    def __init__(self,amount,validation):
        self.amount = amount
        self.validation = validation
    
    def procces(self):
        if self.validation.validate(self):
            print(f"pago de {self.amount} se ha hecho correctamente")
        else:
            print(f"el pago no se pudo realizar")

payment_validation = PaymentValidation()
payment_limit_validation = PaymentLimit(500)
payment = Payment(1000,payment_validation)
payment.procces()