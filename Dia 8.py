"""
#1 descargar librerias en pypi
#2 Modulos y paquetes
# modulo=archivo'.py' importacion entre ventanas
def Saludar():
    print("Hola estoy en el la primer hoja")
from paquete_gabor import sumyrest
sumyrest.resta(10,2)"""

"""#Manejo de errores
#Se usan 3 opciones, try: intenta esto, except: si sale mal, haz esto, finally:pase lo que pase, hazesto.

#Version sin error
def suma():
    n1=int(input("Introduce un numero: "))
    n2=int(input("Introduce un numero: "))
    print(n1+n2)
    print('Gracias por sumar'+n1)

try:
    #Codigo que queremos probar
    suma()
except :
    #Codigo a ejecutar si no hay un error
    print("Algo no ha salido bien")
else:
    #Codigo a ejecutar si no hay un error
    print("Hiciste todo bien")
finally:
    #Codigo que se va a ejecutar de todos modos
    print("Eso fue todo")

#Version con error
def suma():
    n1=int(input("Introduce un numero: "))
    n2=int(input("Introduce un numero: "))
    print(n1+n2)
    print('Gracias por sumar'+n1)

try:
    #Codigo que queremos probar
    suma()
except TypeError:
    #Codigo a ejecutar si no hay un error
    print("Estas intentando concatenar tipos distintos")
except ValueError:
    print("Ese no es un numero")
else:
    #Codigo a ejecutar si no hay un error
    print("Hiciste todo bien")
finally:
    #Codigo que se va a ejecutar de todos modos
    print("Eso fue todo")

def pedir_numero():
    while True:
        try:
            n=int(input("Introduce un numero: "))
        except:
            print("El numero no es un numero")
        else:
            print(f"Ingresaste el numero: {n}")
            break
    print("Gracias por sumar")
pedir_numero()"""
"""
#Buscar errores con pylint, unittest


def una_funcion():
    numero1=500
    print(numero1)


una_funcion()
"""
#Unittest
"""
#Decoradores
def decorar_saludo(funcion):
    def otra_funcion(palabra):
        print('hola')
        funcion(palabra)
        print('adios')
    return otra_funcion

def mayusculas(texto):
    print(texto.upper())

def minusculas(texto):
    print(texto.lower())


mayuscula_decorada=decorar_saludo(mayusculas)
mayuscula_decorada('Gabo')"""
"""
#Generadores
def mi_funcion():
    lista=[]
    for i in range(1,5):
        lista.append(i*10)
    return lista

def mi_generador():
    for i in range(1,5):
        yield i*10

print(mi_funcion())
print(mi_generador())

g=mi_generador()
print(next(g))
print(next(g))
print(next(g))

def mi_generador1():
    x=1
    yield x

    x+=1
    yield x

    x+=1
    yield x

g=mi_generador1()
print(next(g))
print(next(g))
print(next(g))"""