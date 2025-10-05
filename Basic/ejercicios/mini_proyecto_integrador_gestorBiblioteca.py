# ------------------------------------------
# 🔥 Mini-Proyecto Integrador: Gestor Biblioteca
# ------------------------------------------

# Crea un archivo biblioteca.py:
#   - Clase Libro con titulo, autor, stock
#   - Excepción personalizada LibroNoDisponibleError
#   - Clase Biblioteca con métodos:
#       agregar_libro, prestar_libro, devolver_libro

# Crea un archivo app.py:
#   - Importa Biblioteca y Libro
#   - Carga 3 libros iniciales
#   - Muestra un menú:
#       1. Prestar libro
#       2. Devolver libro
#       3. Listar libros
#       4. Salir
#   - Maneja las excepciones para que el programa no se rompa

## Bibilioteca ##
class BookNotAvailableError(Exception):
    pass

class Book:
    def __init__(self, title, author, stock):
        self.title = str(title)
        self.author = str(author)
        self.stock = int(stock)

class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, title, author, stock):
        title = title.strip()
        if title in self.books:
            self.books[title].stock += stock
            return f"Has agregado {stock} libros mas de {title}"
        else:
            self.books[title] = Book(title,author,stock)
    
    def borrow_book(self, title, user):
        if title not in self.books:
            raise BookNotAvailableError ("Libro no disponible")
        book = self.books[title]
        if book.stock <= 0:
            raise BookNotAvailableError("Sin stock")
        book.stock -= 1
        return f"Has prestado el libro {title} a {user} "       

    def back_book(self, title): 
        book = self.books[title]
        if book not in self.books:
            book.stock += 1
            return f"Se ha devuelto 1 copia(s) del libro {title}. Stock {book.stock}"
        else:
            raise BookNotAvailableError ("Este libro no existe en esta biblioteca")

library = Library()

"""
library.add_book("El Quijote", "Cervantes", 3)
library.add_book("Martin Fierro", "Jose Hernandez", 2)
print(library.borrow_book("El Quijote", "Nahuel"))


print("\nInventario Inicial: ")
for t, l in library.books.items():
    print(t, l.author, l.stock)

print("\nPréstamos:")
for i in range(3):
    try:
        library.borrow_book("El Quijote", "Nahuel")
        print("Prestado El Quijote")
    except BookNotAvailableError:
        print("No hay más stock de El Quijote")

print("\nInventario Inicial: ")
for t, l in library.books.items():
    print(t, l.author, l.stock)
    
print(library.back_book("El Quijote"))
library.back_book("El Quijote")

print("\nInventario Inicial: ")
for t, l in library.books.items():
    print(t, l.author, l.stock)
"""