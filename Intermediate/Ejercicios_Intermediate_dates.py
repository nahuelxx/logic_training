#1. Fechas y Tiempos (00_dates.py)

#Ejercicio 1: Calcula cuántos días faltan para tu próximo cumpleaños usando datetime.

from datetime import datetime, date, timedelta
import time

cumpleaños_siguiente = date(2026, 5, 27)

fecha_actual = date.today()

def calcular_dias_proximo_cumpleaños(fecha_actual, proximo_cumpleaños):
    dias_restantes = proximo_cumpleaños - fecha_actual 
    print(f"Faltan {dias_restantes} para tu proximo cumpleaños")

calcular_dias_proximo_cumpleaños(fecha_actual, cumpleaños_siguiente)

#Ejercicio 2: Escribe una función que convierta una fecha en formato YYYY-MM-DD a una 
# frase legible como “2 de enero de 2026”.

now = datetime.today()

def fecha_legible(fecha):

    return fecha.strftime("%A %B %d of %Y")

print(fecha_legible(now))

#Ejercicio 3: Implementa un temporizador de cuenta regresiva con timedelta que se 
# actualice cada segundo hasta llegar a cero. 


tiempo_inicial = timedelta(minutes=1)

tempo = tiempo_inicial.seconds

while tempo >0:
        print(tempo)
        tempo -= 1
        time.sleep(1)
print("¡Tiempo Terminado!")