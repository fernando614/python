#importo un paquete para hacer la clase abstracta
from abc import ABC, abstractmethod
class Invoice(ABC):
    def __init__(self,customer,amount):
            self.customer = customer,
            self.amount = amount
    #agrego decorador para decirle que es un método abstracto
    @abstractmethod
    def generate():
          pass
    #agrego dos decoradores que envuelven el método/propiedad
    @property
    @abstractmethod
    def total():
         pass
class InvoiceWithTax(Invoice):
    def __init__(self,customer,amount,tax_rate):
          #llamo al constructor a pesar que es una clase abstracta se puede
          super().__init__(customer,amount)
          self.tax_rate = tax_rate
          #variable privada
          self.__total = 0
    #sobreescribo el método
    def generate(self):
         self.__total = self.amount + (self.amount * self.tax_rate)
         print(f"Generando factura a nombre de: {self.customer} con un monto de: {self.amount} y un impuesto de: {self.tax_rate}")
    
    @property
    def total(self):#protego mi variable y la pueden llamar como un atributo más
         return self.__total  
class InvoiceWithDisccount(Invoice):
    def __init__(self, customer, amount,disccount):
          super().__init__(customer, amount)
          self.disccount = disccount
          self.__total = 0
    #implemento método para cumplir el contrato
    def generate(self):
        self.__total = self.amount - (self.amount * self.disccount)
        print(f"Generando factura a nombre de: {self.customer} con un monto de: {self.amount} y un descuento de: {self.disccount}")
    
    @property
    def total(self):
         return self.__total    
    
class Printer:
      def print(self,invoice):
         print(f"Imprimiendo factura con el nombre: {invoice.customer} total: {invoice.total}") 

#duckTyping
def create_invoice(invoice,printer):
     invoice.generate()
     printer.print(invoice)

#invoice = InvoiceWithTax("bob",1000,0.16)
invoice = InvoiceWithDisccount("fred",1000,0.1)
printer = Printer()
#llamo al método para que cree la factura, si en un futuro creo otra clase con otro comportamiento este método
#no se tiene que enterar del cambio de factura
create_invoice(invoice,printer)
