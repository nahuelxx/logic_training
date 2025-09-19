## strings ##

my_string = "este es mi primer string"
my_other_string = "Es es mi otro primer string"

print(len(my_string))
print(len(my_other_string))

print(my_string + "" + my_other_string)

my_new_line_string = "Este es mi string  \n con salto de linea"
print(my_new_line_string)

my_new_tab_string = "\tEste es mi otro string tabulado"
print(my_new_tab_string)

my_scape_string = "\tEste es una scape string \n (combina el tab con salto de linea)"
print(my_scape_string)

# formateo 

name, surname, age = "Nahuel", "Gallardo", 24
print("Mi nombre es:",name, surname, "y tengo", age)
print("Mi nombre es {} {} y tengo {} años".format(name,surname,age))
print("Mi nombre es %s %s y tengo %d años" %(name,surname,age))

#inferencia de datos
print(f"Mi nombre es {name} {surname} y tengo {age} años") # GODD

#mala practica
print("Mi nombre es " + name + "" + surname + "" + " y mi edad es " + str(age))


#Desempaquetado de caracteres

language = "python"
a, b, c, d, e, f = language
print(a, b)
print ( c, d, e, f)

#Division
language_slice = language[1:]
print(language_slice)
language_slice = language[0:3]
print(language_slice)
language_slice = language[-1]
print(language_slice)

#Reverse 

reversed_language = language[::-1]
print(reversed_language)

#Funciones
print(len(language))
print(language.capitalize())
print(language.upper())
print(language.capitalize().count("P"))
print(language.count("p"))
print("1".isnumeric())
print("a".isnumeric())
print(language.lower())
print(language.upper().islower())
print(language.upper().isupper())
print(language.startswith("Py"))