def suma(a,b):
    return (a + b)

def resta(a,b):
    return (a - b)

def dividir(a,b):
    if b == 0:
        raise ZeroDivisionError("No se puede dividir por cero.")
    return a / b

def es_par(n):
    return n % 2 == 0