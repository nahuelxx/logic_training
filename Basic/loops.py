## LOOPS ##
#Bucle que itera sobre los valores otorgados por usuario

#while

my_condition = 0

#se va a repetirar tantas veces como la condicion se cumpla
while my_condition < 10:
    print(my_condition)
    my_condition += 2
else: # es opcional (if y elif no son soportados por el bucle while)
    #sin embargo podes usar un if o elif dentro del while no desde su estructura en sí
    print("Mi condicion es igual o mayor a 20'")

#ejemplo de if dentro de un while
while my_condition <20:
    my_condition += 1
    #Se puede dar una condicion muy concreta para detener la ejecucion (break)
    #detencion súbita o detencion intermedia
    if my_condition == 15:
        print("Mi condicion es 15")
        break

    print(my_condition)

# For
#nos sirve para iterar un listado de elementos
# se va a repetir tanto como haya una lista de elementos iterables
my_list = [35,34,22,334,545,3,24,23]

for element in my_list:
    print(element)


#imprime las keys no los values
my_dict = {"Nombre": "Nahuel", "Apellido" :"Gallardo", "Edad": 24,}

for element in my_dict:
    print(element)
else: 
    print("el bucle for ha finalizado")

# amenos que traigas la funcion dentro de dict -> .values
for element in my_dict.values():
    print(element)

for element in my_dict:
    print(element)
    if element == "Edad":
        break # tambien puede ser un 'continue'
            #para que tome el 'else' aunque actualmente se lo considera una mala practica
else: 
    print("el bucle for ha finalizado")