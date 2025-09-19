#Imprime los números del 1 al 10 con un for.
#Imprime los números pares entre 1 y 20 con un while.
#Recorre una lista de palabras e imprime cada una en mayúsculas.
#Calcula la suma de los números del 1 al 100 usando un bucle.
#Pide al usuario números hasta que ingrese "0". Muestra la suma total

#1)
for number in range(1,11):
    print(number)

#2)
numero = 1
while numero <=20:
    if numero %2 == 0:
        print(numero)
    numero += 1

    # b) otra solucion, "range con paso"
for n in range(2, 21, 2):
    print(n)
    
#3)

list = ["nahuel", "gallardo", "nahue", "nahuelito", "nahu"]

for i, palabra in enumerate(list):
    if palabra.islower():
        palabra = palabra.upper()
        print( f"Palabra {i + 1} {palabra}")
    
#4)
sumaTotal = 0
for numero in range(1,101):
    sumaTotal += numero
print(sumaTotal)

#5)
numero = 0
while True:
    SumaTotalUser = int(input("Ingrese numeros aleatorios y luego 0 para salir: "))
    try:
        numero += SumaTotalUser
    except ValueError:
        print("Te la mandaste chango")
    if SumaTotalUser == 0:
        break
    print(numero)

#Solucion del chat. Yo estaba imprimiendo la suma en cada loop cuando me pedia que solo la imprima cuando el user inserte 0
total = 0
while True:
    s = input('Número (0 para salir): ')
    try:
        n = int(s)
    except ValueError:
        print("Entrada inválida, probá de nuevo.")
        continue
    if n == 0:
        break
    total += n
print("Suma total:", total)

