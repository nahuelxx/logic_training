## Clases ##

#Clase Persona:
#Atributos: nombre, edad.
#Método: presentarse() que imprima "Hola, soy ___ y tengo ___ años".

#Clase Coche:
#Atributos: marca, modelo, año.
#Método: arrancar() que imprima "El coche ___ está arrancando".

#Clase CuentaBancaria:
#Atributos: titular, saldo.
#Métodos: depositar(monto), retirar(monto) y mostrar_saldo().

#Clase Producto:
#Atributos: nombre, precio, stock.
#Métodos: vender(cantidad) (resta stock) y reposicionar(cantidad) (aumenta stock).

#Clase Alumno:
#Atributos: nombre, nota.
#Método: aprobado() que devuelva True si la nota >= 6.

class Persona:
    def __init__(self, name, surname, edad):
        self.full_name = f"{name} {surname}"
        self.edad = f"{edad}"
    def presentarse(self):
        print(f"Hola soy {self.full_name} y tengo {self.edad} años")

person = Persona("Nahuel", "Gallardo", 24)
Persona.presentarse(person)

class Coche:
    def __init__(self, marca, modelo, año):
        self.full_coche = f"{marca} {modelo}"
        self.año = f"{año}"
    def arrancar(self):
        print(f"El {self.full_coche} año {self.año} esta encendido")

car = Coche("Ford", "Mustang", 1985)
Coche.arrancar(car)

class CuentaBancaria:
    def __init__(self, titular, banco, saldo = 0):
        self.titular = f"{titular}"
        self.banco = f"{banco}"
        self.saldo = float(saldo)
    
    def crearUsuario(self):
        print(f"Bienvenido {self.titular} a {self.banco}")
    
    def depositar(self,monto):
        self.saldo = float(monto)
        print(f"Felicidades {self.titular} usted a ingresado ${monto}")

    def retirar(self, monto):
        monto = float(monto)
        if monto <= self.saldo:
            self.saldo -= monto
            return print(f"usted a retirado ${monto} y ahora posee ${self.saldo}")
        else:
            print("No es posible retirar ese dinero")
    #print("imposible retirar ese dinero")

    def mostrar_saldo(self):
        print(f"saldo: ${self.saldo: .2f}")

titular = CuentaBancaria("Nahue01", "BBVA")
CuentaBancaria.depositar(titular, 100) 
CuentaBancaria.retirar(titular,100)

class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = f"{nombre}"
        self.precio = float(precio)
        self.stock = int(stock)
    
    def vender(self, cantidad):
        if cantidad <= self.stock:
            self.stock -= cantidad
            return print(f"Usted a vendido {cantidad} {self.nombre}, Stock: {self.stock}")
        else:
            print("Sin stock suficiente")
        
    def reponer(self, cantidad):
            self.stock += cantidad 
            print(f"Usted a agregado {cantidad} {self.nombre}, Stock: {self.stock}")

producto = Producto("CPU", 5, 10)
Producto.vender(producto, 2)
Producto.reponer(producto, 3)  

class Estudiante:
    def __init__(self, nombre, nota):
        self.nombre = f"{nombre}"
        self.nota = int(nota)
    
    def aprobado(self):
        if self.nota >= 6:
            return print("Estudiante Aprobado")
        else:
            print("Demonios bart, otra vez")
estudiante = Estudiante("Ceresole", 8)
Estudiante.aprobado(estudiante)


#MEJORABLE#
#Guardá números como números (edad, precio, stock, año). No los conviertas a str en __init__; eso te fuerza a castear en cada operación.
#Invocá métodos desde la instancia (obj.metodo()), no desde la clase con la instancia como parámetro (aunque funciona, no es la práctica usual).
    