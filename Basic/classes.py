## CLASSES ##
#identificar nuestro codigo en un ambito de actuacion
#organiza datos y comportamientos en una misma estructura, lo que facilita reutilizar, mantener y escalar código.

#el self se refiere a el mismo, es obligatorio es una clase
# __init__ es el constructor pra crear datos y comportamientos
class Person:
    def __init__(self): 
        pass

class my_person:
    def __init__(self, name, surname):
        self.full_name = f"{name} {surname}"

    def walk(self):
        print(f"{self.full_name} esta caminando" )

person = my_person("Nahuel", "Gallardo")
print(person.full_name)
person.walk()

#Atributos: (name, surname, edad, etc)
class Perro:     
    def __init__(self,name):
        self.name = f"Mi perro se llama {name}"
        self.__name = name #propiedad privada

    def get_name (self):
        return self.__name

    def ladrar(self): #METODO ladrar()
        print(f"{self.name} y esta ladrando")

#objetos
mi_perro = Perro("Toby")
print(mi_perro.name)
mi_perro.ladrar()

mi_perro2 = Perro("Luna")
#print(mi_perro2.name)
mi_perro2.ladrar()