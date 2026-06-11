from repository import Repository
from beer import Beer
#recibo cualquier objeto que implemente esta interfaz
class Menu:
    def __init__(self,repository:Repository):
        self.repository = repository

    #método que muestra las opciones del menú
    def show_menu(self) -> None:
        print()#saldo de línea
        print("== MENÚ DE CERVEZAS ==")
        print("1. Agregar cerveza")
        print("2. Eliminar cerveza")
        print("3. ver cervezas")
        print("0. salir del programa")
        print()
    
    def create_beer(self) -> None:
        name:str = input("Ingrese el nombre de la cerveza: ").strip()
        #si viene vacío el nombre entra al if
        if not name:
            print("El nombre no puede estar vacío.")
            return #me salgo del método para volver al menu
        #si todo obtenemos el precio
        price_text = input("Ingrese el precio: ").strip()
        price = float(price_text)#convierto a float el precio
        #aquí viene la magia llamo a repository para llamar al método add
        self.repository.add(name,price)
        print("cerveza creada correctamente.")

    def delete_beer(self) -> None:
        beers= self.repository.get_all()#obtengo las cervezas
        if not beers:
            print("no hay cervezas.")
            return
        id_text = input("Ingrese el id de la cerveza a eliminar: ").strip()
        if not id_text.isdigit():
            print("id inválido")
            return
        beer_id = int(id_text)
        #recibo un booleano
        deleted: bool = self.repository.delete(beer_id)
        if deleted:
            print("cerveza ha sido borrada correctamente")
            return
        print("cerveza no encontrada")

    def show_beers(self):
        beers:list[Beer] = self.repository.get_all()
        
        #validar si viene vacía o no
        if not beers:
            print("no hay cervezas.")
        
        for beer in beers:
            print(beer)#o también podemos hacer beer.info() ya que str llama al método info de Beer

    #método para correr el menu    
    def run(self) -> None:
        while True:
            self.show_menu()
            opc:str = input("Ingrese una opción: ").strip()#strip se encarga de limpiar espacios

            if opc == "1":
                self.create_beer()
            elif opc == "2":
                self.delete_beer()
            elif opc == "3":
                self.show_beers()
            elif opc == "0":
                print("saliendo del programa...")
                break
            else:
                print("opción no válida")