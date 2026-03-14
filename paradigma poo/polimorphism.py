#polimorfismo la capacidad de un objeto de tomar su propia forma
class Notification:
    def send(self,message):
        print("has recibido una notificación:", message)

class EmailNotification(Notification):
    def send(self,message):
        print("has recibido un email:", message)
    
class SMSNotification(Notification):
    def send(self,message):
        print("has recibido un sms:", message)

users = ["bob","fred","andy"]
def notifications(notification,message):
    for user in users:
        notification.send(f"{user} {message}")

notification = Notification()
email = EmailNotification()
sms = SMSNotification()

notifications(notification,"le informamos que tiene pagar el internet")
notifications(email,"paga el internet")