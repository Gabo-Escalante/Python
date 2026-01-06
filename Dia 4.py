"""
#Operadores de comparacion (<,>,<=,>=,==,!=)
mi_variable='Hola mundo'
mi_bool=10==25
print(mi_bool)
mi_bool=5+5==18-8
print(mi_bool)
mi_bool='blanco'=='negro'
print(mi_bool)
mi_bool='blanco'=='Blanco'
print(mi_bool)
mi_bool='blanco'=='Blanco'.lower()
print(mi_bool)
mi_bool='100'==100
print(mi_bool)
mi_bool=100.0==100
print(mi_bool)

mi_bool=100!=100
print(mi_bool)
mi_bool=100!=99
print(mi_bool)

mi_bool=100>99
print(mi_bool)

mi_bool=5>=5
print(mi_bool)

mi_bool=5>=6
print(mi_bool)
"""

"""
#Operadores lógicos (and, or, not)
mi_bool=4<5 and 5>6 #se tienen que cumplir las 2 condiciones
print(mi_bool)
mi_bool=(4<5)and(5==2+3)
print(mi_bool)
mi_bool=(55<55)and('perro'=='perro')
print(mi_bool)

mi_bool=(10==10)or(3==3) #Con una buena se clasifica T si las 2 son malas F
print(mi_bool)
mi_bool=(4<5)and(5==2+3)
print(mi_bool)

texto="esta frase es breve"
mi_bool=('frase' in texto)and('breve'in texto)
print(mi_bool)
mi_bool=('frase' in texto)or('breve'in texto)
print(mi_bool)


mi_bool= not ('a'=='a') #Si no lo es
print(mi_bool)

mi_bool= not ('a'!='a')
print(mi_bool)
"""


"""
#Control de flujo (if,elif,else)
if 10>9:
    print('Es correcto')

x=True
if x:
    print('Es correcto')

if 5==2:
    print('Es correcto')
else:
    print('No es correcto')

mascota='perro'
if mascota=='gato':
    print('Tienes un gato')
elif mascota=='perro':
    print('Tienes un perro')
elif mascota=='pez':
    print('Tienes un pez')
else:
    print('No que animal tienes')

edad=16
calificacion=9
if edad<18:
    print('Eres menor de edad')
    if calificacion>=7:
        print('Aprobado')
    else:
        print('No aprobado')
else:
    print('Eres mayor de edad')
"""
"""
#Loop for (repeticion de bucles definida)
lista=['a','b','c','d']
for letra in lista:
    print("Letra: "+letra)

lista = ['a', 'b', 'c', 'd']
for letra in lista:
    numero_letra=lista.index(letra)+1
    print(f"Letra {numero_letra}: {letra}")

lista=['pablo','laura','fede','luis','julia']
for nombre in lista:
    if nombre.startswith('l'):
        print(nombre)
    else:
        print('Nombre que no inicio con L')

numeros=[1,2,3,4,5]
mi_valor=0
for numero in numeros:
    mi_valor=mi_valor+numero
    print(mi_valor)

palabra='python'
for letra in palabra:
    print(letra)

for letra in 'python':
    print(letra)

for letra in [1,2,3,4,5]: # Iterar listas
    print(letra)
for letra in (1,2,3,4,5): #Iterar Tuples
    print(letra)
for objeto in [[1,2],[3,4],[5,6]]: #Iterar listas dentro de listas
    print(objeto)
for a,b in [[1,2],[3,4],[5,6]]: #Iterar listas dentro de listas
    print(a)
    print(b)
dic={'clave1':'a','clave2':'b','clave3':'c'}
for item in dic: #Imprimir solo las claves
    print(item)
for item in dic.items(): # Imprimir todo completo
    print(item)
for item in dic.values(): #Imprime solo los valores
    print(item)
for a,b in dic.items(): #Ver todo los valores
    print(a,b)
"""
"""
#Loop While (mientras e cumpla la iteracion)
# Definimos una variable 'monedas' con valor inicial de 5
monedas = 5

# Mientras el valor de 'monedas' sea mayor que 0, se ejecutará este bucle
while monedas > 0:
    # Muestra en pantalla el número actual de monedas
    print(f"Tengo {monedas} monedas")

    # Resta 1 al valor de 'monedas' en cada iteración
    monedas = monedas - 1

    #Tambiejn podemos usar Decrementa en 1 el valor de 'monedas'
  #  monedas -=1
else: print("No tengo mas dinero")

respuesta='s'
while respuesta=='s':
    respuesta=input("Quieres seuir? (s/n): ").lower()
else:
    print("Gracias")

#Funcion pass (pasar para no generar errores)
#respuesta='s'
#while respuesta=='s':
#    pass
#print("Hola")

#Funcion brake (interrumpir la iteracion actual)
nombre=input("Nombre: ")
for letra in nombre:
    if letra=='r':
        break
    print(letra)

#Funcion continous (Interrumpe la iteracion pero no el loop)
nombre=input("Nombre: ")
for letra in nombre:
    if letra=='r':
        continue
    print(letra)
"""
"""
#Rango (establecer un rango de numeros sin una lista o variable)
for numero in range(5): #desde o hasta 4
    print(numero)
for numero in range(1,5): #desde 1 hasta 4
    print(numero)
for numero in range(10,30,2): #desde 10 hasta 30 de 2 en 2
    print(numero)

lista=list(range(1,101))
print(lista)
"""

"""
#Enumerador (acceder a los índices de una coleccion)
lista=['a','b','c']
indice=0
for item in lista:
    print(indice,item)
    indice+=1

#Sí lo queremos ver como tuples
lista=['a','b','c']
for item in enumerate(lista):
    print(item)

#Si lo queremos ver mas formalmente
lista=['a','b','c']
for a,b in enumerate(lista):
    print(a,b)

for a,b in enumerate(range(50,55)):
    print(a,b)

lista=['a','b','c']
mis_tuples=list(enumerate(lista)) #Pasar a tuples
print(mis_tuples)
print(len(mis_tuples)) #ver cuantos valores hay
print(mis_tuples[1][0]) #acceder a esos tuples
"""
"""
#Zip (Cobinar 2 o más listas entrelasando sus elementos en tuples)
nombres=['Ana','Hugo','Valeria']
edades=[65,29,42]
ciudades=['Lima','Madrid','Mexico']
combinados=list(zip(nombres,edades,ciudades)) #Zip llega hasta el largo de la lista más corta
print(combinados)

nombres=['Ana','Hugo','Valeria']
edades=[65,29,42]
ciudades=['Lima','Madrid','Mexico']
combinados=list(zip(nombres,edades,ciudades)) #Zip llega hasta el largo de la lista más corta
for nombre,edades,ciudades in combinados:
    print(f"{nombre} tiene {edades} años y vive en {ciudades}")
"""
"""
#Min y Max (sirven para detctar valores maximos y minimos)
menor=min(45,96,72,64,35)
print(menor)
mayor=max(45,96,72,64,35)
print(mayor)

lista=[45,96,72,64,35]
print(max(lista))

lista=[45,96,72,64,35]
print(f"El menor es {min(lista)}  el mayor es {max(lista)}")

nombres=['juan','pablo','valeria','alicia']
print(min(nombres)) #Ordenado alfabeticamente
print(max(nombres))

nombre="Carlos" #Busca en el orden de los str la menor alfabeticamente y empieza por las mayusculas
print(min(nombre))
nombre="carlos"
print(min(nombre))
nombre="Carlos"
print(min(nombre.lower()))

dic={'C1':45,'C2':11} #se fija en la clave que tiene menor valor
print(min(dic))
print(min(dic.values()))
"""
"""
#Random (devuelve numeros enteros aleatorios)
from random import randint

aleatorio=randint(1,50) #Número aleatorio entre 1 y 50 int
print(aleatorio)

from random import *
aleatorio=round(uniform(1,5),2) #Número aleatorio entre 1 y 5 float con 2 decimales
print(aleatorio)

aletorio=random() #Numero aleatorio float entre 0 y 1
print(aletorio)

colores=['azul','rojo','verde','amarillo'] #Elige un valor aleatorio de una lista
aleatorio=choice(colores)
print(aleatorio)

numeros=list(range(5,50,5)) 
shuffle(numeros)        #Mezcla aleatoria de numeros
print(numeros)
"""
"""
#Comprension de listas ()
palabra='python'
lista=[]
for letra in palabra:
    lista.append(letra)
    print(lista)

lista=[letra for letra in 'python']
print(lista)

lista=[numero for numero in range(0,21,2)]
print(lista)

lista=[numero/2 for numero in range(0,21,2)]
print(lista)

lista=[numero for numero in range(0,21,2) if numero*2>10]
print(lista)

lista=[numero if numero*2>10 else 'no' for numero in range(0,21,2)]
print(lista)

pies=[10,20,30,40,50]
metros=[p/3.281 for p in pies]
print(metros)
"""
"""
#Match (Switch case de c)
serire="N-02"
if serire=="N-01":
    print("Samsung")
elif serire=="N-02":
    print("Nokia")
elif serire=="N-03":
    print("Motorola")
else:
    print("No existe")


serie="N-02"
match serie:
    case "N-01":
        print("Samsung")
    case"N-02":
        print("Nokia")
    case"N-03":
        print("Motorola")
    case _:
        print("No existe")


cliente={'nome':'Gabo','edad':23,'ocupcion':'estudihambre'}
pelicula={'titulo':'Matrix','ficha_tecnica':{'protagonista':'kenu reeves', 'director':'Lana y Lilly'}}
elementos=[cliente,pelicula,'libro']
for e in elementos:
    match e:
        case {'nombre':nombre, 'edad':edad, 'ocupacion':ocupacion }:
            print("Es un cliente")
            print(nombre,edad,ocupacion)
        case{'titulo':titulo, 'ficha_tecnica':{'protagonista':protagonista, 'director':director}}:
            print("Es un pelicula")
            print(titulo,protagonista,director)
        case _:
            print("No existe")
"""
#Proyecto del dia 4
from random import *

while True:  # Bucle principal para volver a jugar
    nombre = input("¿Cuál es tu nombre?: ")
    jugar = input(f"Excelente {nombre}, tengo un número en mente \nentre el 1 y el 100. ¿Crees adivinarlo? (s/n): ").lower()

    if jugar != 's':
        print("No te preocupes, regresaré Xd")
        break

    print("Va!, tienes 8 intentos (solo numeros enteros).")
    aleatorio = randint(1, 100)
    intentos = 8

    while intentos > 0:
        respuesta = int(input(f"Te quedan {intentos} intentos. ¿Cuál piensas?: "))
        intentos -= 1

        if respuesta < 1 or respuesta > 100:
            print("El número debe estar entre 1 y 100. \nIntenta de nuevo.")
            continue  # No gasta intento

        if respuesta == aleatorio:
            print(f"¡Felicidades, acertaste en {intentos} intentos.!")
            break
        elif respuesta > aleatorio:
            print("Piensa en un número menor.")
        elif respuesta < aleatorio:
            print("Piensa en un número mayor.")
        else:
            print(" Número fuera del rango 1-100.")

    else:
        print(f" No lograste adivinar. El número era {aleatorio}.")

    repetir = input("¿Quieres volver a intentarlo? (s/n): ").lower()
    if repetir != 's':
        print("Gracias por jugar. ¡Hasta la próxima! ")
        break
