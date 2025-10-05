# Crea un archivo app.py:
#   - Importa Biblioteca y Libro
#   - Carga 3 libros iniciales
#   - Muestra un menú:
#       1. Prestar libro
#       2. Devolver libro
#       3. Listar libros
#       4. Salir
#   - Maneja las excepciones para que el programa no se rompa

from mini_proyecto_integrador_gestorBiblioteca import Library, BookNotAvailableError


library = Library()
book1 = library.add_book("20.000 Leguas de viaje submarino", "Julio Verne", 2)
book2 = library.add_book("20 verbos estoicos", "Julio César", 4)
book3 = library.add_book("POO", "Gentleman", 3)

print("\nInventario Inicial: ")
for t, l in library.books.items():
    print(t, l.author, l.stock)

def menu():

    while True:
        print("\n Gestor de Biblioteca")
        print("1) Prestar Libro")
        print("2) Devolver Libro")
        print("3) Inventario: ")
        print("4) Salir")

        choice = input("Elige una opcion: ")

        if choice == "1":
            print("\nInventario Inicial: ")
            for t, l in library.books.items():  
                print(t, l.author, l.stock)
            nombre = input("Elige el libro: ").strip()
            user = input("Nombre usuario: ").strip()
            try:
                msg = library.borrow_book(nombre, user)
                print(msg)
            except BookNotAvailableError as e:
                print("❌", e)
            except KeyError:
                print("❌ Ese título no existe en la biblioteca.")

        elif choice == "2":
            nombre = input("Libro a devolver: ").strip()
            try:
                msg = library.back_book(nombre)
                print(msg)
            except KeyError:
                print("❌ Ese título no existe en la biblioteca.")
        elif choice == "3":
            print("\n Libros disponibles: ")
            for t, l in library.books.items():  
                print(t, l.author, l.stock)
        elif choice == "4":
            print("👋 Saliendo del sistema...")
            break
        else:
            print("❌ Opción no válida.")       
menu()  
02614236162