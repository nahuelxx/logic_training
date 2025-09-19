## Challenges ##

"""
#El famoso "FIZZ BUZZ":
Escribe un programa que muestre por consola (con un print) los numero 
"""
def fizzbuzz():
    for i in range(0, 101):
        if i %3 == 0:
            print("fizz")
        elif i %5 == 0:
            print("buzz")
        elif i %3 == 0 and i %5 == 0:
            print("fizzbuzz")
        else:
            print(i)
            
fizzbuzz()

""""
  Escribe una función que reciba dos palabras (String) y retorne
  verdadero o falso (Bool) según sean o no anagramas.
 * - Un Anagrama consiste en formar una palabra reordenando TODAS
 *   las letras de otra palabra inicial.
 * - NO hace falta comprobar que ambas palabras existan.
 * - Dos palabras exactamente iguales no son anagrama.
 */
"""

def is_anagrama(word_one,word_two):
    if word_one.lower() == word_two.lower():
        return False
    return sorted(word_one.lower()) == sorted(word_two.lower())
    
print(is_anagrama("gato", "toga"))

"""
 * Escribe un programa que imprima los 50 primeros números de la sucesión
 * de Fibonacci empezando en 0.
 * - La serie Fibonacci se compone por una sucesión de números en
 *   la que el siguiente siempre es la suma de los dos anteriores.
 *   0, 1, 1, 2, 3, 5, 8, 13...
 */
 """

def fibonacci_50():
    posicion_anterior = 0
    siguiente_numero = 1

    for i in range(0,50):
        fibonacci = posicion_anterior + siguiente_numero
        posicion_anterior = siguiente_numero
        siguiente_numero = fibonacci
        print(fibonacci)

    print()
fibonacci_50()

"""
/* ¿ES UN NUMERO PRIMO?
 * Escribe un programa que se encargue de comprobar si un número es o no primo.
 * Hecho esto, imprime los números primos entre 1 y 100.
 */
"""
def is_primo(numero):
    if numero < 2:
        return False
    if numero  /1 == numero and numero / numero == 1: 
        return True
    else:
        print("No es numero primo")
print(is_primo(4))

def is_primo():
    for numero in range(1,101):

        if numero >= 2:
            is_divisible = False
            
            for i in range(2,numero):
                if numero % i == 0: 
                    is_divisible = True
                    break
        
            if not is_divisible:
                print(numero)
       
is_primo()