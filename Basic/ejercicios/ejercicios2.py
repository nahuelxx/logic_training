## Ejercicios 2 ##

#Crea un diccionario con 3 alumnos y sus notas. Imprime la nota del segundo alumno.
#Agrega un nuevo alumno al diccionario.
#Elimina un alumno existente.
#Recorre el diccionario e imprime Nombre: ___, Nota: ___.
#Calcula el promedio de las notas almacenadas en el diccionario.

#1) 
primer_dict = {"Nahuelito" : 9, "Juan": 10, "Mono" : 8}
print(primer_dict["Juan"])

#2)
primer_dict["Agus"] = 9
print(primer_dict)

#3)
del primer_dict["Agus"]
print(primer_dict)

#4)
for elemento, valor in primer_dict.items():
        print(f"Nombre alumno {elemento} Nota {valor}")

#5)
sum_notas = sum(primer_dict.values())
cantidad_notas = len(primer_dict)
promedio_notas = sum_notas/cantidad_notas
print(f"Suma de notas: {sum_notas} Cantidad de notas: {cantidad_notas} Promedio: {promedio_notas}")

#Pide al usuario un número y determina si es positivo, negativo o cero.
#Pide una edad e imprime:
    #“Niño” si es < 12
    #“Adolescente” si está entre 12 y 17
    #“Adulto” si es 18 o más
#Pide una contraseña y verifica si coincide con "bootlab123".
#Crea un programa que reciba un año y determine si es bisiesto.

#1)
input_1 = int(input("Ingrese su numero: "))

if input_1 > 0:
    print("Su numero es positivo")
elif input_1 < 0:
    print("Su numero es negativo")
else:
    print("Como vas a poner 0 la conch.. de t mad..")

#2)
age = int(input("Ingrese su edad: "))

if age < 18:
    print("Hola niñito")
elif age > 18 and age < 24:
    print("Caballero ¿En que lo ayudo?")
else:
    print("¿Cuanto por el baston?")

#3) 
password = input("Ingrese su contraseña: ")
if password == "bootlab123":
    print("Su contraseña coincide, avanti")
else:
    print("Denegado")

#4)
import random
for year in range(1):
    year = random.randint(1700, 2025)
    if year /4:
        print(f"Su año {year} es bisiesto")
    else: 
        print(f"Su año {year} es regular")

#Correcion de archivo "ejercicios2.py" unico a corregir:
#También mejor pedir el año al usuario en vez de random para cumplir el enunciado es buena practica.
year = int(input("Año: "))
es_bisiesto = (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)
print("Bisiesto" if es_bisiesto else "No bisiesto")

