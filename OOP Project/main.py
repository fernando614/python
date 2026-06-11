from menu import Menu
from beer_repository import BeerRepository

def main() -> None:
    repository = BeerRepository()
    menu = Menu(repository)
    menu.run()

#lo ejecutamos
main()