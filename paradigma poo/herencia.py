class User:
    def __init__(self,name,email):
        self.__name = name
        self.__email = email

    def info(self):
        return f"Nombre: {self.__name} Email: {self.__email}"

#así se establece la herencia en Python
class Admin(User):
    def __init__(self,name,email,country):
        super().__init__(name,email)
        self.country = country

    #sobreescribo el método info
    def info(self):
        #llamo al método del padre para guardar la información
        base_info = super().info()
        return f"{base_info} Country: {self.country}"

admin = Admin("bob","bob@site.com","USA")

print(admin.info())