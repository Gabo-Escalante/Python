"""
#Metodos, ayuda y  documentacion
# Los metodos son funciones de los objetos que permiten su manipulacion
dic={'clave1':100,'clave2':500}
a=dic.popitem()
print(a)
print(dic)
#Con el contro las el mouse cuando ponemos el puntero sobre un metodo nos explicara como funciona
"""
from posixpath import devnull

"""
#Funciones def(todo olo que sigue despues de esto es una funcion)
def saludar_persona(nombre):
    #Esta funcion es para saludar a las personas
    print('Hola '+nombre)
saludar_persona('Gabo')
saludar_persona('Lula')
"""
"""
#Return (debolver el resultado de la funcion)
def multiplicar(num1,num2):
    return num1*num2
resultado=multiplicar(5,10)
print(resultado)

def multiplicar(num1,num2):
    total=num1*num2

    return total
print(multiplicar(5,10))
"""
"""
#Funciones dinamicas (funviones,loops,if,esle,elif)
def chequear_3_cifras(numero):
    return numero in range(100,1000)
resul=chequear_3_cifras(65)
print(resul)

def chequear_3_cifras(lista):
    for numero in lista:
        if numero in range(100,1000):
            return True
        else:
            pass
    return False
resul=chequear_3_cifras([55,555,5555])
print(resul)

def chequear_3_cifras(lista):
    lista3=[]
    for numero in lista:
        if numero in range(100,1000):
            lista3.append(numero)
        else:
            pass
    return lista3
resul=chequear_3_cifras([55,555,5555])
print(resul)
"""

"""
#Ejemplo de funcion
precios_cafe=[('capucino',1.5), ('Expreso',1.2),('Moka',1.0)]
for elemento in precios_cafe:
    print(elemento)

for cafe,precio in precios_cafe:
    print(cafe)

def cafe_mas_caro(lista_precios):
    precio_mayor=0
    cafe_mas_caro=''
    for cafe,precio in lista_precios:
        if precio>precio_mayor:
            precio_mayor=precio
            cafe_mas_caro=cafe
        else:
            pass
    return(cafe_mas_caro,precio_mayor)
print(cafe_mas_caro(precios_cafe))
cafe,precio=cafe_mas_caro(precios_cafe)
print(f'El cafe mas caro es {cafe} cuyo precio es {precio}')

#Interacciones entre funciones
from random import *
#Lista inicial
palitos=['-','--','---','----']

#Mezclar palitos
def mezclar(lista):
    shuffle(lista)
    return lista

#Pedir intento
def probar_suerte():
    intento=''
    while intento not in ['1','2','3','4']:
        intento=input('Elige un numero del 1 al 4: ')
    return int(intento)

#Comprobar el intento
def chequear_intento(lista,intento):
    if lista[intento-1]=='-':
        print('A lavar los platos')
    else:
        print('Esta vez te has salvado')
    print(f'Te ha tocado {lista[intento-1]}')

palitos_mezclados=mezclar(palitos)
seleccion=probar_suerte()
chequear_intento(palitos_mezclados,seleccion)"""

'''
#Argumentos indefinidos (*args)
def suma(a,b):
    return a+b
#print(suma(5,6,7))

def suma(*args):
    total=0
    for arg in args:
        total+=arg
    return total
print(suma(1,2,3,4,5,6,7,8,9,10))

def suma(*args):
    return sum(args)
print(suma(1,2,3,4,5,6,7,8,9,10))
'''
'''
#Argumentos indefinidos (**Kwargs)
def suma(**kwargs):
    print(type(kwargs))
suma(x=3,y=4,z=5)

def suma(**kwargs):
    total=0
    for clave,valor in kwargs.items():
        print(f'{clave}= {valor}')
        total+=valor
    return total
print(suma(x=3,y=4,z=5))

def prueba(num1,num2,*args,**kwargs):
    print(f'El primer valor es {num1}')
    print(f'El segundo valor es {num2}')

    for arg in args:
        print(f'arg={args}')

    for clave,valor in kwargs.items():
        print(f'{clave}= {valor}')

#prueba(15,50,100,200,300,500,x='uno',y='dos',z='tres')
args=[100,200,300,400]
kwargs={'x':'uno','y':'dos','z':'tres'}
prueba(15,50,*args,**kwargs)
'''

'''
#Problema practico 1
def devolver_distintos(*args):
    total=sum(args)
    if total>15:
        return max(args)
    elif total<10:
        return min(args)
    else:
        numeros=sorted(args)
        return numeros[1]

args=[10,5,1]
print(devolver_distintos(*args))


#Ejercicio 2
def palabra(aprender):
    lista=[]
    for letra in aprender:
        lista.append(letra)
    lista=list(set(lista))
    lista.sort()
    return lista
print(palabra('funcion'))

#Ejercicio 3
def repetido(*args):
    for n in range(len(args)-1):
        if args[n]==0 and args[n+1]==0:
            return True
    return False
print(repetido(0,0,1,2,3,4,5,6,7,8,9,10))
print(repetido(1,2,3,4,5,6,7,8,7,0))

#Ejercicio 4
def contar_primos(n):
    primos=[]
    for num in range(2,n+1):
        primo=True
        for p in range(2,int(num**0.5)+1):
            if num%p==0:
                primo=False
                break
        if primo:
            primos.append(num)
    print(f'Hay {primos} primos')
    return len(primos)
print(contar_primos(10))
'''

from random import *
#escoger palabra al azar y contar
palabras = ['mercado','tienda','plaza','libreria','jugueteria']
ahorcado = choice(palabras)
numero_de_letras = len(ahorcado)
intentos = 6

print(f'Esta palabra tiene {numero_de_letras} letras es un lugar que vende cosas')
guiones = ['_'] * numero_de_letras
print(' '.join(guiones))


# Función para pedir una letra al usuario
def usuario():
    intento = input('Digita una letra que creas que está: ').lower()
    return intento


# Función para comprobar si la letra está en la palabra
def esta(intento, palabra):
    posiciones = [i for i, letra in enumerate(palabra) if letra == intento]
    return posiciones


# --- Bucle principal del juego ---
while intentos > 0 and '_' in guiones:
    intento = usuario()
    posiciones = esta(intento, ahorcado)

    if posiciones:
        print(f'La letra "{intento}" está en la palabra.')
        for pos in posiciones:
            guiones[pos] = intento  # Reemplaza guiones con la letra acertada
    else:
        intentos -= 1
        print(f'La letra "{intento}" no está. Te quedan {intentos} intentos.')

    print(' '.join(guiones))

    if '_' not in guiones:
        print(f'Correcto la palabra es "{ahorcado}"')
        break
else:
    print(f'No lograste adivinar. La palabra era "{ahorcado}".')
