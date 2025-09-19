## Manejo de errores ##

#Mas alla de lo errores necesitamos que una app continue corriendo
#Para eso esta el Exception Handling

number_one = 1
number_two = 2
number_three = 3

try:
    print( number_two + number_one)
    print("No se ha producido un error")
except:
    print("Se ha producido un error")

# try except else finally

try:
    print( number_two + number_one)
    print("No se ha producido un error")
except:
    print("Se ha producido un error")
else: #Opcional
    print("La ejecucion sigue continuando")
finally: #Opcional
    #Se ejecuta siempre, pase lo que pase
    print("La ejecucion continua correctamente")
# Si hay un try hay un except, sin embargo puedo elejir si coloco un finally o un else en mi TRY


#Excepciones por tipo
number_one = 1
number_two = "2"
number_three = 3

try:
    print(number_one + number_two)
    print("No se ha producido ningun error")
except ValueError:
    print( "Se ha producido un ValueError")
except TypeError:
    print("Se ha producido un TypeError : ")


#Captura de la informacion de la excepcion
try:
    print(number_one + number_two)
    print("No se ha producido ningun error")
except ValueError as error:
    print("¡EY, ATENCION! Se ha producido un", error)


#Podriamos simplemente tambien manejar una excepcion bruta básica
try:
    print(number_one + number_two)
    print("No se ha producido ningun error")
except ValueError as error:
    print("¡EY, ATENCION! Se ha producido un", error)
except Exception as exception: 
    print(exception)