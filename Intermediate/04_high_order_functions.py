## HIGH ORDER FUNCTIONS ###
from functools import reduce

def sum_five(value):
    return value + 5
print(sum_five(10))

def multiply_2_values_and_sum_five(value_1, value_2):
    return value_1 * value_2

print(sum_five(multiply_2_values_and_sum_five(2,3)))

def sum_two_values_and_add_value(value1, value2, f_sum):
    return f_sum(value1 + value2)

print(sum_two_values_and_add_value(3,4, sum_five))

###  CLOSURES  ###

def sum_ten(original_value):
    def add(value):
        return value + 10 + original_value
    return add

add_closure = sum_ten(1)
print(add_closure(5))

### BUILT_IN HIGHER ORDER FUNCTIONS ###

#Map
lista1 = [2,3,10,20,9,15,83]

def multiply2_each_item(value):
        return value * 2

#print(multiply2_each_item(lista1))
print(list(map(multiply2_each_item,lista1)))
#otra forma igual de map
print(list(map(lambda number : number *2, lista1)))

#filter 

def filter_greater_than_10(number):
    if number > 10:
        return True
    return False
print(list(filter(filter_greater_than_10, lista1)))
print(list(filter(lambda number : number > 10, lista1)))


#reduce 
lista1 = [2,3,10,20,9,15,83]
def sum_two_values(value_1, value_2):
    return value_1 + value_2
print(reduce(sum_two_values, lista1))

#next()
#Busqueda por condicion y si no la encuentra devuelve un valor otorgado. Por ejemplo "None"