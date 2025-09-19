## Lists ##

my_list = list()
my_other_list = []

print(len(my_list))

my_list = [32,34,35,13,34,123,343]
print(len(my_list))

my_other_list = ["nahuel", "gallardo", 34, 1.75]

print(type(my_other_list))
print(len(my_other_list))

print(my_other_list[0])
print(my_other_list[1])
print(my_other_list[-1])
print(my_other_list[-2])
print(my_other_list[-3])
print(my_other_list.count(34))
print(my_other_list)

name, surname, age, height = my_other_list
print(name)

print(my_list + my_other_list)

#funciones de listas
my_list.append("XXX") #agrega un nuevo valor al final
print(my_list)

my_list.insert(0, "Rojo") #reemplaza el valor indicando primero la posicion y luego el nuevo valor
print(my_list)

my_list[0] = "Verde"
print(my_list)

my_list.remove("Verde") #elimina un valor que nosotros sabemos que esta en la lista
print(my_list)

my_list.remove(32)
print(my_list)

my_list.pop() #saber el valor del indice recortado
print(my_list)
print(my_list.pop())
print(my_list)

del my_list[1] #del ELIMINA POR INDICE
print(my_list)

my_list.reverse() #da vuelta la lista
print(my_list)

my_list.sort() #ordena de mayor a menor
print(my_list)

my_new_list = my_list.copy() #crea una copia de la lista
print(my_new_list)

my_list.clear() #limpia la lista
print(my_list)
print(my_new_list)

print(my_new_list[0:1]) 