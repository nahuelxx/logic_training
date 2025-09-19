## Funciones ##

#Escribe una función que reciba dos números y devuelva su suma.
#Escribe una función que reciba una lista de números y devuelva el mayor.
#Escribe una función que determine si una palabra es palíndromo.
#Escribe una función que convierta grados Celsius a Fahrenheit.
#Escribe una función que reciba una lista de diccionarios de alumnos ({"nombre":..., "nota":...}) y devuelva el alumno con la mejor nota.

def sum_two_values(primer_value, second_value):
    print(primer_value + second_value)
sum_two_values(1,3)

def list_number(x):
    print(max(x))

lista= [1,2,3,4,20]
list_number(lista)

def palindromo(word):
    if word == "":
        print("Valor invalido")
    elif word [::-1] == word:
        print("Es palindromo")
    else:
        print("No es palindromo")

palindromo("popop")

#solucion del chat: mejor devolver bool y normalizar
def es_palindromo(word: str) -> bool:
    if not word:
        return False
    w = ''.join(ch.lower() for ch in word if ch.isalnum())
    return w == w[::-1]

es_palindromo("retorno")


def celsius_to_fahrenheit(celsius: float) -> float:
    farhenheit = celsius * 9/5 + 32  
    return(farhenheit)

print(celsius_to_fahrenheit(6))
print(celsius_to_fahrenheit(0))
print(celsius_to_fahrenheit(9))

alumnos = [
    {"Nombre" : "Manuel", "Edad": 30, "Nota": 10},
    {"Nombre" : "Lolo", "Edad": 20, "Nota": 8},
    {"Nombre" : "Sofi", "Edad": 23, "Nota": 12}
]

def mejor_estudiante(champ):
    for diccionario in champ:
        print("Nuevo Diccionario")
        for clave, valor in diccionario.items():  
            max(diccionario)
            print(f"{clave} {valor}")

mejor_estudiante(alumnos)

#mejor_estudiante: estás iterando y llamando max(diccionario) (eso toma la clave máxima del dict, no sirve aquí). Querés el máximo por Nota entre una lista de diccionarios.
#✔ Solución correcta:

def mejor_estudiante(alumnos):
    # Suponiendo clave "Nota"
    return max(alumnos, key=lambda d: d.get("Nota", float("-inf")))

#Y usás el retorno:
top = mejor_estudiante(alumnos)
print("Mejor:", top)

