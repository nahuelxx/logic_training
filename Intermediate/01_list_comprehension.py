my_original_list = [0,1,2,3,4,5,6,7,8]

my_list = [0,1,2,3,4,5,6,7]

my_list = [i +1 for i in my_list]
print(my_list)

my_list_range = range(8)
print(list(my_list_range))

my_list_range = [i + 1 for i in range(8)]
print(my_list_range)

def sum_five(number):
    return number + 5
def himself(number):
    return number * number

my_list = [sum_five(i) for i in range(7)]
print(my_list)

my_list = [himself(i) for i in range(7)]
print(my_list)



# crear listas en base a las listas que ya tenemos