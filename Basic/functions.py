## FUNCTIONS ##
# intentamos resolver 2 problemas con ellas:

#1 encapsular una logica muy oncreta
#2 evitamos errores dentro del codigo fuente 
#ya que la funcion se va a encargar de solucionar determinado problema asique solo la llamamos y listo

def my_function ():
    print("Mi primer funcion")

my_function()
my_function()
my_function()

def sum_two_values(first_value, second_value):
    print(first_value + second_value)
sum_two_values(5,2)
sum_two_values("5","2")
sum_two_values(5.4,2.6)
sum_two_values(53213,23123123)

def multi_two_values(first_value : int, second_value: int):
    print(first_value * second_value)
multi_two_values(5,2)


def sum_two_values_with_return(first_value, second_value):
    return first_value * second_value

my_result = sum_two_values_with_return(5,10)
print(my_result)

#tambien es valido, para darle complejidad a una def
def sum_two_values_with_return(first_value, second_value):
    my_multi = first_value * second_value
    return my_multi

my_result2 = sum_two_values_with_return(1,3)
print(my_result2)
print(sum_two_values_with_return(1,5))

#aplicando str
def sum_two_strings(first_str, second_str):
    print(f"{first_str} {second_str}")

sum_two_strings("Nahuel","Gallardo")
def sum_two_strings(first_str, second_str):
    print(f"{first_str} {second_str}")

sum_two_strings(second_str="Nahuel", first_str="Gallardo")

def print_name(name, surname, alias = "Sin alias"):
    print(f"{name} {surname} {alias}")

print_name("Nahuel","Gallardo")
print_name("Nahuel","Gallardo", "nahuelito")

#parametros de textos ilimitados
def print_texts(*text):
    print(text)

print_texts("hola", "3434", "listo para programar?")
print_texts("OStia, que si", 5)

def print_upper_texts(*texts):
    for text in texts:
        print(text.upper())

print_upper_texts("lolo","gorrion")

#se entienden las operaciones principales que podemos hacer con las funciones
