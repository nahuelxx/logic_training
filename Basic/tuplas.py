## TUPLAS ##

#es un conjunto de valores,
#podemos guardar valores pero son inmutables,
#osea no los podemos modificar como en una lista

my_tuple = tuple()
my_other_tuple = ()
my_other_tuple = ("Nahuel", "Gallardo", 24)
my_tuple = (35, 40, "Nahuel", "Gallardo")
print(my_tuple)
print(type(my_tuple))

print(my_tuple[0])
print(my_other_tuple[-1])

print(my_tuple.count("Nahuel"))
print(my_tuple.index("Nahuel"))

#my_tuple[1] = 35  'tuple' object does not support item assignment

my_sum_tuple = my_tuple + my_other_tuple
print(my_sum_tuple)

#podemos convertir una tupla en lista y ahi si editarla y forzarla a nuestro antojo
my_tuple = list(my_tuple)
my_tuple[3] = "NahuelDev"
print(my_tuple)
print(type(my_tuple))
my_tuple.insert(1, "Rojo")
print(my_tuple)

#la retransformamos y vuelve a ser una tupla
my_tuple = tuple(my_tuple)
print(my_tuple)
print(type(my_tuple))

#del my_tuple 'tuple' object does not support item assignment