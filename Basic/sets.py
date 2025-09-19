## SETS ##

#los sets no son una estructura ordenada

my_set = set("Python")
my_other_set = {}

print(len(my_set))
print(type(my_set))
print(type(my_other_set)) #inicialmente es un diccionario

my_other_set = {"Nahuel", "Gallardo", 24}
print(type(my_other_set))

print(len(my_other_set))

my_other_set.add("Nahuelito")
print(my_other_set)

my_other_set.add("Nahuelito") # no admite repetidos
print(my_other_set)

print("Nahuel" in my_other_set) #validacion de los valores del set
print("Nahuelichan" in my_other_set)

my_other_set.remove("Nahuel")
print(my_other_set)

#my_other_set.clear()
print(len(my_other_set)) 

my_new_set = my_other_set.union(my_set)
print(my_new_set)
print(my_new_set.union({"Java", "Google"}))
my_new_set.difference()
print(my_new_set)