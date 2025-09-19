## Diccionarios ##

my_dict = dict()
my_other_dict = {}

my_dict = {"Nombre": "Nahuel", "Apellido" :"Gallardo", "Edad": 24,}

my_other_dict = {
    "Marca": "Ford",
    "Modelo": "Mustang",
    "Año": 1985,
    "Precio": 80000
}

print(my_dict)
print(my_other_dict)

print(my_other_dict["Modelo"])
my_other_dict["Modelo"] = "Ranger"
print(my_other_dict)

del my_other_dict["Año"]
print(my_other_dict)

print("Ford" in my_other_dict)
print("Nissan" in my_other_dict)

print(my_dict.keys())
print(my_dict.items())
my_dict2 = my_dict.copy()
print(my_dict.clear)
print(my_dict)
print(my_dict2)
print(my_dict2.values())

#mala practica
my_new_dict = my_dict2.fromkeys("Nombre", "Ciudad")
print(my_new_dict)
print(my_new_dict.values())
print(my_new_dict.keys())

#buena practica
my_new_dict = dict.fromkeys(my_dict2)
print(my_new_dict)
my_new_dict["Nombre"]= "Nahuel"
print (my_new_dict)

my_new_dict2 = dict.fromkeys(my_new_dict)
print(my_new_dict2)
