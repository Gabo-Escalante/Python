#Programacion orientada a objetos POO
#Clase:Permite agrupar un conjunto de variables y funciones para que los objetos funcionen
"""
#Clases
class Pajaro:
    pass

mi_pajaro=Pajaro()
otro_pajaro=Pajaro()
print(mi_pajaro)
print(otro_pajaro)


#Atributos
#Existen 2 tipos 1.-Los que pertenecen a la clase, 2.-Los que pertenecen a la instancia
#Atributos a las instancias
class Pajaro:
    def __init__(self,color,especie):
        self.color = color
        self.especie = especie
mi_pajaro=Pajaro('Negro','Tucan')
print(mi_pajaro.especie)
print(f'Mi pajaro es {mi_pajaro.color} y es un {mi_pajaro.especie}')

#Atributos a las clases
class Pajaro:
    alas=True
    def __init__(self,color,especie):
        self.color = color
        self.especie = especie
mi_pajaro=Pajaro('Negro','Tucan')
print(mi_pajaro.especie)
print(f'Mi pajaro es {mi_pajaro.color} y es un {mi_pajaro.especie}')
print(Pajaro.alas)
print(mi_pajaro.alas)


#Metodos
class Pajaro:
    alas=True
    def __init__(self,color,especie):
        self.color = color
        self.especie = especie

    def piar(self):
        print('pio','Mi color es {}'.format(self.color))

    def volar(self,metros):
        print(f'El pajaro ha volado {metros} metros')
piolin=Pajaro('Amarillo','Canario')
piolin.piar()
piolin.volar(50)



#Tipos de metodos
#Decoradores que son para metodos de instancia, metodos de clase y metodos estaticos
#1.-Metodos de instancias
class Pajaro:
    alas=True
    def __init__(self,color,especie):
        self.color = color
        self.especie = especie

    def piar(self):
        print('pio','Mi color es {}'.format(self.color))

    def volar(self,metros):
        print(f'El pajaro ha volado {metros} metros')
        self.piar()                                     #Acceden a otros metodos

#Acceden y modifican
    def pintar_negro(self):
        self.color='negro'
        print(f'Ahora el pajaro es {self.color}')

piolin=Pajaro('Amarillo','Canario')
piolin.pintar_negro()
piolin.volar(50)
#Modificar el estado de la clase
piolin.alas=False
print(piolin.alas)

#2.-Metodos de clase
class Pajaro:
    alas=True
    def __init__(self,color,especie):
        self.color = color
        self.especie = especie

    def piar(self):
        print('pio','Mi color es {}'.format(self.color))

    def volar(self,metros):
        print(f'El pajaro ha volado {metros} metros')
        self.piar()

    def pintar_negro(self):
        self.color='negro'
        print(f'Ahora el pajaro es {self.color}')

    @classmethod
    def poner_huevos(cls,cantidad):
        print(f'Puso {cantidad} huevos')
        cls.alas=False
        print(Pajaro.alas)
Pajaro.poner_huevos(3)


#3.-Metodos estaticos
class Pajaro:
    alas=True
    def __init__(self,color,especie):
        self.color = color
        self.especie = especie

    def piar(self):
        print('pio','Mi color es {}'.format(self.color))

    def volar(self,metros):
        print(f'El pajaro ha volado {metros} metros')
        self.piar()

    def pintar_negro(self):
        self.color='negro'
        print(f'Ahora el pajaro es {self.color}')

    @classmethod
    def poner_huevos(cls,cantidad):
        print(f'Puso {cantidad} huevos')
        cls.alas=False
        print(Pajaro.alas)

    @staticmethod
    def mirar():
        print('El pajaro mira')
Pajaro.mirar()



#Herencia
class Animal:

    def __init__(self,edad,color):
        self.edad = edad
        self.color = color

    def nacer(self):
        print('Ha nacido')

class Pajaro(Animal):
    pass
piolin=Pajaro(2,'amarillo')
print(piolin.color)


#Herncia extendida
#El hecho de tener rasgos iguales no se hereda todo
#Se pueden heredar 1.-Metodos herdados,2.-Metodos modificados,3.-Metodos nuevos
class Animal:
    def __init__(self,edad,color):
        self.edad = edad
        self.color = color

    def nacer(self):
        print('Ha nacido')

    def hablar(self):
        print('Emite sonido')

class Pajaro(Animal):
    def __init__(self,edad,color,altura_vuelo):
        super().__init__(edad,color)
        self.edad = edad
        self.color = color
        self.altura_vuelo = altura_vuelo

    def hablar(self):
        print('Pio')

    def volar(self,metros):
        print(f'El pajaro ha volado {metros} metros')

piolin=Pajaro(2,'amarillo',30)
mi_animal=Animal(5,'negro')
piolin.hablar()
piolin.volar(10)

#Herencia multiple
class Padre:
    def hablar(self):
        print('Hola')
class Hijo(Padre):
    pass
class Nieto(Hijo):
    pass

mi_nieto=Nieto()
mi_nieto.hablar()

class Padre:
    def hablar(self):
        print('Hola')
class Madre:
    def reir(self):
        print('Jaja')
    def hablar(self):
        print('Que tal')
class Hijo(Padre,Madre):
    pass
class Nieto(Hijo):
    pass

mi_nieto=Nieto()
mi_nieto.hablar()
mi_nieto.reir()
mi_nieto.hablar()#Primero hereda del padre y luego de madre por el orden
print(Nieto.__mro__)


#Polimorfismo
#Los objetos toman diferentes formas
class Vaca:
    def __init__(self,nombre):
        self.nombre = nombre

    def hablar(self):
        print(self.nombre+' muuu')

class Oveja:
    def __init__(self,nombre):
        self.nombre = nombre

    def hablar(self):
        print(self.nombre+' beee')

vaca1=Vaca('Aurora')
oveja1=Oveja('Nube')
#Con objetos
vaca1.hablar()
oveja1.hablar()
#Con lista
animales=[vaca1,oveja1]
for animal in animales:
    animal.hablar()
#Con funcion
def animal_habla(animal):
    animal.hablar()
animal_habla(vaca1)
animal_habla(oveja1)


#Metodos especiales:
mi_lista=[1,1,1,1,1,1]
print(mi_lista)
class Objeto:
    pass
mi_objeto=Objeto()
print(mi_objeto)

class CD:
    def __init__(self,autor,titulo,canciones):
        self.autor = autor
        self.titulo = titulo
        self.canciones = canciones

    def __str__(self):
        return f'Album: {self.titulo} Canciones: {self.canciones} Autor: {self.autor}'

    def __len__(self):
        return self.canciones

    def __del__(self):
        print(f'Se ha eliminado: {self.titulo}')

mi_cd=CD('PinkFloyd','The wall',24)
print(mi_cd)
print(len(mi_cd))

del mi_cd #Elimina mi estancia
"""

#Proyecto
class Persona:
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido

class Cliente(Persona):
    def __init__(self,nombre, apellido, numero_cuenta,balance=0):
        super().__init__(nombre, apellido)
        self.numero_cuenta = numero_cuenta
        self.balance = balance

    def __str__(self):
        return f'Cliente: {self.nombre} {self.apellido}\n Balance de cuenta  {self.numero_cuenta}: ${self.balance}'

    def Depositar(self,monto_deposito):
        self.balance += monto_deposito
        print('Deposito correcto')

    def Retirar(self,monto_retiro):
        if self.balance >= monto_retiro:
            self.balance -= monto_retiro
            print('Retiro correcto')
        else:
            print('fondos insuficientes')

def crear_cliente():
    nombre_cl = input('Nombre: ')
    apellido_cl = input('Apellido: ')
    numero_cuenta_cl = input('Numero de cuenta: ')
    cliente1=Cliente(nombre_cl,apellido_cl,numero_cuenta_cl)
    return cliente1

def inicio():
    mi_cliente=crear_cliente()
    print(mi_cliente)
    opcion=0

    while opcion!='S':
        print('Elige:Depositar (D), Retirar(R), o Salir(S)')
        opcion=input()

        if opcion=='D':
            monto_deposito=int(input('Monto de Deposito: '))
            mi_cliente.Depositar(monto_deposito)
        elif opcion=='R':
            monto_retiro=int(input('Monto de Retiro: '))
            mi_cliente.Retirar(monto_retiro)
        print(mi_cliente)

    print('Gracias por operar Gabanex')
inicio()