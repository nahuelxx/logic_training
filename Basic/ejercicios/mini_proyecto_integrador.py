#🔥 #Mini-Proyecto Integrador

## Sistema simple de gestión de BootLab ##

#Crear una clase Producto con nombre, precio, stock.
#Guardar varios productos en un diccionario (clave = nombre, valor = objeto).
#Implementar funciones para:
#Listar productos disponibles.
#Vender un producto (disminuye stock si hay suficiente).
#Reponer stock.
#Calcular el valor total del inventario.
#Usar bucles y condicionales para mostrar un menú al usuario hasta que elija salir


class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

mis_productos = {
    "teclado": Producto("teclado", 20, 5),   
    "gpu": Producto("gpu", 90, 3),
    "gabinete": Producto("gabinete", 50, 2),
    "cooler": Producto("cooler", 10, 10),
    "cpu": Producto("cpu", 70, 4)
}

    
    # Listar productos disponibles
def listar_productos():
    print("\n--- Productos disponibles ---")
    for nombre, producto in mis_productos.items():
        print(f"{producto.nombre} | Precio: ${producto.precio} | Stock: {producto.stock}")


# Vender un producto
def vender_producto(nombre, cantidad):
    if nombre in mis_productos:
        producto = mis_productos[nombre]
        if producto.stock >= cantidad:
            producto.stock -= cantidad
            print(f"✅ Vendiste {cantidad} {producto.nombre}(s). Stock restante: {producto.stock}")
        else:
            print("❌ No hay suficiente stock.")
    else:
        print("❌ El producto no existe.")


# Reponer stock
def reponer_stock(nombre, cantidad):
    if nombre in mis_productos:
        producto = mis_productos[nombre]
        producto.stock += cantidad
        print(f"✅ Se repusieron {cantidad} unidades de {producto.nombre}. Stock actual: {producto.stock}")
    else:
        print("❌ El producto no existe.")


# Calcular valor total del inventario
def valor_inventario():
    total = 0
    for producto in mis_productos.values():
        total += producto.precio * producto.stock
    print(f"\n💰 Valor total del inventario: ${total}")

def menu():
    while True:
        print("\n--- Menú ---")
        print("1. Listar productos")
        print("2. Vender producto")
        print("3. Reponer stock")
        print("4. Calcular valor inventario")
        print("5. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            listar_productos()
        elif opcion == "2":
            nombre = input("Producto a vender: ").lower()
            cantidad = int(input("Cantidad: "))
            vender_producto(nombre, cantidad)
        elif opcion == "3":
            nombre = input("Producto a reponer: ").lower()
            cantidad = int(input("Cantidad: "))
            reponer_stock(nombre, cantidad)
        elif opcion == "4":
            valor_inventario()
        elif opcion == "5":
            print("👋 Saliendo del sistema...")
            break
        else:
            print("❌ Opción no válida.")
menu()