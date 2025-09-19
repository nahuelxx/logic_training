# ------------------------------------------
# 🔹 2. Módulos (import y organización)
# ------------------------------------------

# 1) Crea un archivo matematica.py con funciones:
#    - suma(a,b)
#    - resta(a,b)
#    - es_par(n)
#    Luego impórtalo en un archivo principal y pruébalas.
from matematica import suma,dividir,resta, es_par

print("suma:", suma(4, 5))
print("resta:", resta(4, 5))
print("división:", dividir(20, 4))
print("¿8 es par?: ", es_par(8))

# ------------------------------------------

# 2) Usa el módulo estándar math para:
#    - Calcular raíz cuadrada
#    - Calcular potencias
#    - Redondear un número
import math

def raiz_cuadrada():
    try:
        n = int(input("Ingresa un número: "))
        print("La raíz cuadrada es:", math.sqrt(n))
    except ValueError:
        print("Solo números")
raiz_cuadrada()

def potencia():
    try:
        n = int(input("Ingresa un número: "))
        x = int(input("Ingrese su exponente: "))
        print("Su potencia es:", math.pow(n,x))
    except ValueError:
        print("Solo números")
potencia()

# ------------------------------------------

# 3) Usa el módulo estándar random para:
#    - Generar 5 números aleatorios entre 1 y 100
#    - Seleccionar un elemento al azar de una lista

import random
n = [random.randint(1,101) for _ in range(5)]
print(n)
    
teclados = [
    "kumara", 
    "membrana", 
    "mecanico", 
    "gamer", 
    "exotico"
    ]
print(f"Caja de teclados: {teclados} || Le tocó: {random.choice(teclados)}")
 
# ------------------------------------------

# 4) Crea un módulo inventario.py con:
#    - Clase Producto (nombre, precio, stock)
#    - Función valor_total(lista_productos)
#    Luego impórtalo en un archivo principal y úsalo.

from Producto import Producto, listar_productos, valor_total

mis_productos = {
    "teclado": Producto("teclado", 20, 5),   
    "gpu": Producto("gpu", 90, 3),
    "gabinete": Producto("gabinete", 50, 2),
    "cooler": Producto("cooler", 10, 10),
    "cpu": Producto("cpu", 70, 4)
}

listar_productos(mis_productos)
print("$",valor_total(mis_productos))


# ------------------------------------------

# 5) Usa from datetime import datetime para
#    mostrar la fecha y hora actual formateada.
from datetime import datetime

fecha_formateada = datetime.now()
print(f"{fecha_formateada}")

#respuesta del chat:
ahora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
print("Fecha y hora actual:", ahora)
