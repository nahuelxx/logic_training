### Analiza y trabaja con cadenas de texto a tra vez del modulo especial de "re" ###

import re

## match() , span ()

my_string = "Esta es la, leccion, del dia 35, para ser mejor programador PROGRAMADOR" ##agregue UN PROGRAMADOR para identificar el funcionamiento de findall()
my_other_string = "Esta no es la leccion del dia 30 para ser mejor programador"

match = re.match("Esta es la, leccion", my_string, re.I)
print(match)
start, end = match.span()
print(my_string[start:end])


match = re.match("Esta no es la leccion", my_other_string, re.I)
#if not(match == None):
#if match is not None:
if match != None:
    print(match)
    start, end = match.span()
    print(my_other_string[start:end])

## search()

search = re.search("mejor", my_string, re.I)
print(search)
#print(my_string[start:end])
start, end = search.span()
print(my_string[start:end])

## findall()

findall = re.findall("Programador", my_string, re.I)
print(findall)

#split()

print(re.split(",", my_string))

#sub()

print(re.sub("programador", "python", my_string))
print(re.sub("[p|P]rogramador", "python", my_string))

print(re.sub("(programador|PROGRAMADOR)", "python", my_string))
print(re.sub("programador", "python", my_string, re.IGNORECASE))


##Patterns
find_vocales = r"[aeiou]"
print(re.findall(find_vocales, my_string))

pattern = r"[pP]rogramador"
print(re.findall(pattern, my_string, re.I))

my_email = "nahuue2@bootlab.com"
pattern1 = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z-.]+$"
print(re.match(pattern1, my_email))
print(re.search(pattern1, my_email))
print(re.findall(pattern1, my_email))
