from random import randint
import random
## EJERCICIOS listas ##

#Crea una lista con 5 números enteros y muestra el primero y el último.

#Agrega un número nuevo a la lista y ordénala de menor a mayor.

#Elimina el segundo elemento y muestra la lista actualizada.

#Recorre la lista con un for e imprime solo los números pares.

#Calcula la suma y el promedio de todos los números de la lista.

my_list = [1, 4, 7, 8, 14]
print(my_list[0])
print(my_list[4])
print(my_list)

my_list.append(12)
print(my_list.sort())
print(my_list)

my_list.remove(1)
print(my_list)

# 1°solucion a recorrido de lista par
my_list_pares = []

for x in my_list:
    if x % 2 == 0:
        my_list_pares.append(x)
print(my_list_pares)

# 2° solucion a recorrido de lista par
my_list_pares = [x for x in my_list if x % 2 ==0]
print(my_list_pares) 

suma_list = sum(my_list)
cantidad_list = len(my_list)
promedio = suma_list / cantidad_list
print(f"La suma total de la lista es {suma_list} divido la cantidad {cantidad_list} da el promedio de {promedio}")

## EJERCICIOS TUPLAS ##
#Crea una tupla con los nombres de 4 colores.

#Intenta modificar un elemento de la tupla (¿qué ocurre?).

#Convierte la tupla a lista, agrega un nuevo color y vuelve a convertirla a tupla.

#Crea una tupla con 5 números y muestra el valor máximo y mínimo.

my_tuple = ("Azul", "Rojo", "Negro")
my_second_tuple = tuple()
my_second_tuple = ("Blanco", "Naranja")
print(my_second_tuple)
print(type(my_tuple))

my_tuple = list(my_tuple)
print(type(my_tuple))

my_tuple.extend(my_second_tuple)
print(my_tuple)
my_tuple = tuple(my_tuple)
print(type(my_tuple))

my_tuple_numbers = (1,2,34,56,12)
valor_max = max(my_tuple_numbers)
valor_min = min(my_tuple_numbers)
print(f"El valor max de mi tupla es {valor_max} y el minimo es {valor_min}")

## EJERCICIOS STRINGS ##

#Pide un nombre por teclado y muéstralo en mayúsculas, minúsculas y capitalizado.

#Cuenta cuántas veces aparece la letra "a" en la palabra "programacion".

#Reemplaza todas las vocales de un string por "*".

#Invierte un string usando slicing ([::-1]).

#Verifica si una palabra es palíndromo (ej: "reconocer").

name = input("Coloque su nombre: ")
print(name.capitalize(),name.upper(), name.lower())

x = "programacion"
print(x.count("a"))

vocales = "aeiouAEIOU"

#for v in range(len(vocales)):
    #name= name.replace(v, "*")
#print(name)

name2 = "Roberto"
print(name2[::-1])


palindromo = "solos"
if palindromo == palindromo[::-1]:
    print("Es un palindromo")
else:
    print("No es palindromo")

## EJERCICIOS OPERADORES ##

#Pide dos números y muestra la suma, resta, multiplicación y división.

#Calcula si un número es par o impar usando el operador %.

#Pide la edad de un usuario y determina si puede votar (>=18).

#Usa operadores lógicos: pide dos números e imprime True si ambos son mayores a 10, si no False.

#Calcula el área de un triángulo con base y altura (usa * y /).

entrada1 = input("ingrese numero1:")
entrada2 = input("ingrese numero2:")

a = int(entrada1) 
b = int(entrada2)

suma = a + b
resta = a - b
multi = a * b
div = a / b
print(f"SUMA:{suma} RESTA: {resta} MULTIPLICACION: {multi} DIVISION: {div}" )

#Respuesta del chat:
#entrada1 = input("ingrese numero1:")
#entrada2 = input("ingrese numero2:")

#a, b = int(entrada1), int(entrada2)
#print(f"SUMA:{a+b} RESTA:{a-b} MULT:{a*b} DIV:{a/b}")



for numero in range(1):
    numero = random.randint(1,10)
    if numero % 2 == 0:
        print(numero, "Es par")
    if numero % 2 != 0:
        print(numero, "Es impar")

#respuesta del chat :
#numero = random.randint(1,10)
#print(f"{numero} es {'par' if numero % 2 == 0 else 'impar'}")



age= int(input("Ingrese su edad:"))
if age >= 18:
    print("Puedes votar!")
else:
    print("Ups, no puedes votar")



number1= int(input("Ingrese un numero:"))
number2= int(input("Ingrese otro numero:"))

#Error: por precedencia de errores
if number1 and number2 >10:
    print(True)
else:
    print(False)

#Correcto :
#if number1 > 10 and number2 > 10:
#    print(True)
#else:
#    print(False)




base_triangulo = 30
high_triangulo = 3

superface_triangulo = base_triangulo * high_triangulo / 2

print(f"Triangulo de base {base_triangulo} y altura de {high_triangulo} con una sup de {superface_triangulo}")

## SETS ##
#Crea un set con 5 números y muestra cuántos elementos tiene.
#Agrega un número nuevo al set y elimina otro.
#Crea dos sets: {1, 2, 3} y {3, 4, 5}.
#Muestra la unión, la intersección y la diferencia.
#Verifica si el número 3 está en el set.
#Convierte una lista con valores repetidos [1,2,2,3,4,4,5] en un set para eliminar duplicados.

set1 = {3,5,15,10,4}
set1.add(1)
print(type(set1))
print(set1)

set2 = {11,90,54,7,5,10}
print(set2)

set3 = set1.union(set2)
print(set3)

set4 = set1.intersection(set2)
print(set4)

set5 = set1.difference(set2)
print(type(set5))
print(set5)

list_1 = [1,2,2,3,4,5,5,6,7,8,9,9,9,10]
print(list_1)
print(type(list_1))
list_1 = set(list_1)
print (list_1)
print(type(list_1))