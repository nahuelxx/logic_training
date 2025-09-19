## Modules ##

#Fichero, modulo, utilizar un modulo dentro de otro. No deja de ser una parte de un codgo utilizable en otra.

#1 manera de implementarlo segun el contexto
import module1

module1.sumValue(5,10)

#otra manera de implementarlo segun el contexto
from module1 import sumValue

sumValue(5,4)

import math 

print(math.pi)
print(math.pow(2,4))
print(math.factorial(4))

from math import pi as PI_VALUE 
#podemos renombrar una funcion o parametro de un modulo

print(PI_VALUE)