#List Comprehensions (01_list_comprehension.py)

#01_list_comprehension

#Ejercicio 4: Dada una lista de números, crea otra lista con los cuadrados solo de los números pares.

import math

my_list = [2,34,5,23,87,45,10,14,20]
my_other_list = []

for i in my_list:
    if i % 2 == 0:
        my_other_list.append(math.pow(i,2))
        print(my_other_list)
    else:
        pass

#Ejercicio 5: Genera una lista con todas las combinaciones posibles de dos listas distintas.

lista_1 = ["Tanjiro", "Netzuko", "Giyu", "Zenitsu", "Inosuke"]
lista_2 = [1,2,3,4,5]
lista_mix = [(a,b) for a in lista_1 for b in lista_2]

print(lista_mix)

#Ejercicio 6: A partir de una lista de palabras, crea otra que contenga solo las que tengan más de 5 letras.

nombres = ["Nahuel", "Pollo", "Roman", "Bruno", "Pikachu", "Mono", "Lolo", "Agus", "Toto"]
only_5 = [i for i in nombres if len(i) >= 5]
print(list(only_5)) 