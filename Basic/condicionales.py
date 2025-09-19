## CONDICIONALES ##
#si se cumple la condicion determinada por usuario se da por aprobado
#si no se cumple la condicion, se cancela o aborta condicional

my_condition = True

if my_condition:
    print("Se ejecuta la condicion del if")

my_condition2 = 5*9

if my_condition2 == 10:
    print("Se ejecuta la condicion del segundo if")

#El else funciona cuando no se cumple la condicion y ejecuta lo insertado en el else
else:
    print("No es igual a 10")

my_condition3 = 3 * 5

#orden de jerarquia
#elif funciona como una condicion que quiero que se cumpla en particular dentro del condicional compuesto(if,elif,else)
if my_condition3 >=12 and my_condition2 <= 20:
    print("El numero lo tenes adentro")
elif my_condition3 >=12 and my_condition2 <=40:
    print("Ups, no entro bien pero este sí.")
else:
    print("Te sacaron el numero")

#no admite vacíos, osea que en este caso como la
#variable SÍ esta vacía porque no tiene texto adentro el condicional if
#de todas maneras lo recibe como False

my_string = "Mi cadena de textoooooo"

if my_string:
    print("Cadena de texto vacía")

if my_string == "Mi cadena de textoooooo":
    print("Estas cadenas de texto coinciden")

