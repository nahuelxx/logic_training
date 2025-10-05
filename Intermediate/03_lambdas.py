### Lambdas ###

#vamos a entenderlas como una funcion, pero anónimas.. Tienen parametros de entrada también

sum_two_values = lambda first_value, second_value: first_value + second_value
print(sum_two_values(2,3))

def sum_three_values(value):
    return lambda first_value, second_value: first_value + second_value + value
print(sum_three_values(2)(3+4, 2))
print(sum_three_values(2+3)(2+3,2))