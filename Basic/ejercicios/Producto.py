class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = str(nombre)
        self.precio = float(precio)
        self.stock = int(stock)

# Listar productos disponibles
def listar_productos(lista_articulos):
    print("\n--- Productos disponibles ---")
    for _, producto in lista_articulos.items():
        print(f"{producto.nombre} | Precio: ${producto.precio} | Stock: {producto.stock}")

def valor_total(lista_articulos):
    return sum(p.precio * p.stock for p in lista_articulos.values())