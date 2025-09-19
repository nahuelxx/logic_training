# ==========================================
# 📝 Guía de Ejercicios – Excepciones y Módulos
# Nivel: Principiante
# ==========================================

# ------------------------------------------
# 🔹 1. Excepciones (try/except/finally)
# ------------------------------------------

# 1) Pide al usuario un número y muestra su raíz cuadrada.
#    Maneja el error si el usuario ingresa texto no válido.

import math

try:
    n = int(input("Ingresa un número: "))
    print("La raíz cuadrada es:", math.sqrt(n))
except ValueError:
    print("❌ Error: Debes ingresar un número válido.")


# ------------------------------------------

# 2) Crea una calculadora que divida dos números.
#    Maneja la excepción si el divisor es 0.


try:
    n1 = int(input("Ingrese primer número: "))
    n2 = int(input("Ingrese segundo número(divisor): "))
    print("Resultado: ", n1 / n2) 
except ZeroDivisionError:
    print("No puedes dividir por 0, manco")
except ValueError:
    print("Ingresa solo numeros")

# ------------------------------------------

# 3) Escribe un programa que abra un archivo "datos.txt".
#    Maneja la excepción si el archivo no existe.
try:
    with open("datos.txt", "r") as f:
        contenido = f.read()
        print(contenido)
except FileNotFoundError:
    print("El archivo no existe")
# ------------------------------------------

# 4) Usa try/except/finally para imprimir un mensaje
#    de “proceso terminado” siempre, aunque haya error.
try:
    a= int("Proceso Terminado")
except ValueError:
    print("Error al convertir el numero")
finally:
    print("Proceso terminado, con o sin error")

# ------------------------------------------

# 5) Define una excepción personalizada StockInsuficienteError
#    y úsala en una función que intente vender más productos
#    de los disponibles.
class StockInsuficienteError(Exception):
    #print("ojito eh, estas sobrevendiendo")
    pass

def vender_producto(stock, cantidad):
    if cantidad > stock:
        raise StockInsuficienteError(
            f"Stock Insuficiente: {stock}, se pidieron {cantidad}."
        )
    return stock - cantidad
try:
    stock_actual = 5
    stock_actual = vender_producto(stock_actual, 10)
    print(stock_actual)
except StockInsuficienteError as e:
    print("¡Error! Se ha sobrevendido: ", e)


