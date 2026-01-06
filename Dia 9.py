"""
#1 modulo collections
from collections import Counter
numeros=[8,5,6,7,6,5,6,7,8,9,7,4,3,3]
print(Counter(numeros))
print(Counter('mississippi'))
frase='al pan pan y al vino vino'
print(Counter(frase.split()))
serie=Counter([1,1,1,1,1,1,2,2,2,2,2,2,3,3,3,3,4])
print(serie.most_common())
print(list(serie))

from collections import defaultdict
mi_dic={'uno':'verde','dos':'azul','tres':'rojo'}
print(mi_dic['uno'])
mi_dic=defaultdict(lambda:'nada')
mi_dic['uno']='verde'
print(mi_dic['dos'])
print(mi_dic)

from collections import namedtuple
mi_tupla=(500,18,65)
print(mi_tupla[1])
Persona=namedtuple('Persona',['nombre','altura','peso'])
ariel=Persona(nombre='ariel', altura=11, peso=100)

print(ariel.altura)
print(ariel.peso)
print(ariel[0])

#2 Modulos OS y Shutil
import os
print(os.getcwd())
archivo=open('curso.txt','w')
archivo.write('texto de prueba')
archivo.close()

print(os.listdir())
import shutil
shutil.move('curso.txt','C\\Users\\angel\\Documentos')      #Mover archivos de lugar

######shutil.rmt #Elimina todo lo que esta en una ruta especifica

send2trash.send2trash('ll.txt')    #Eliminar archivo pasandolo a la papelera

import os
print(os.walk('C:\\Users\\angel\\OneDrive\\Python\\EjemploDia9\\Ejemplo 9.1'))        #Nos dara todo el recorrido de una ruta especifica
ruta='C:\\Users\\angel\\OneDrive\\Python\\EjemploDia9'
for carpeta,subcarpeta,archivo in os.walk(ruta):
    print(f'En la carpeta: {carpeta}')
    print(f'Las subcarpetas son: ')
    for sub in subcarpeta:
        print(f'\t{sub}')
    print('Los archivos son: ')
    for ar in archivo:
        print(f'\t{ar}')
    print('\n')

"""
from re import finditer

"""
#Modulo Datetime
import datetime
mi_hora=datetime.time(17,35,50,1500)
print(mi_hora)
print(mi_hora.hour)

mi_dia=datetime.date(2017,11,12)
print(mi_dia)
print(mi_dia.year)
print(mi_dia.ctime())
print(mi_dia.today())

from datetime import datetime
mi_fecha=datetime(2017,11,12,22,10,15,2500)
print(mi_fecha)
mi_fecha=mi_fecha.replace(month=8)
print(mi_fecha)

#Calcular Fechas y Horas
from datetime import date
nacimiento=date(1995,3,5)
defuncion=date(2095,6,19)
vida=defuncion-nacimiento
print(vida)

from datetime import datetime
despierta=datetime(2017,11,12,5,30)
duerme=datetime(2017,11,12,22)
tiempo_despierto=duerme-despierta
print(tiempo_despierto)
print(tiempo_despierto.seconds)

hora=datetime.today()
minutos=hora.minute
print(minutos)"""

"""
#Modulos para medir el tiempo
import time
def prueba_for(numero):
    lista=[]
    for num in range(1,numero+1):
        lista.append(num)
    return lista
def prueba_while(numero):
    lista=[]
    contador=1
    while contador<=numero:
        lista.append(contador)
        contador+=1
    return lista

#Time
inicio=time.time()
prueba_for(15000)
final=time.time()
print(final-inicio)

inicio=time.time()
prueba_while(15000)
final=time.time()
print(final-inicio)

#Timeit
import timeit
declaracion='''
prueba_for(10)
'''

mi_setup='''
def prueba_for(numero):
    lista=[]
    for num in range(1,numero+1):
        lista.append(num)
    return lista
'''

duracion=timeit.timeit(declaracion,mi_setup, number=1000000)
print(duracion)

declaracion2='''
prueba_while(10)
'''

mi_setup2='''
def prueba_while(numero):
    lista=[]
    contador=1
    while contador<=numero:
        lista.append(contador)
        contador+=1
    return lista
'''

duracion2=timeit.timeit(declaracion2,mi_setup2, number=1000000)
print(duracion2)"""

"""
#Math
import math
resultado=math.floor(89.665) #redondeo hacia abajo
print(resultado)
resultado=math.ceil(89.665) #redondeo hacia arriba
print(resultado)
resultado=math.pi           #valor absoluto de pi
print(resultado)
resultado=math.log(25,5) #Logariotmo (Cuanto deberiamos exponer una base para llegar al obj)
print(resultado)
resultado=math.tan(2565) #tangente
print(resultado)
resultado=math.cos(2565) #coseno
print(resultado)"""

"""
#Modulo RE
import re
texto='Si necesitas ayuda llama al (52)5527321967 las 24 horas al servicio de ayuda online'
#palabra='ayuda' in texto        Visto anteriormente
#print(palabra)                 Visto anteriormente

#Buscar
patron='nada'
busqueda=re.search(patron,texto)
print(busqueda)
patron='ayuda'
busqueda=re.search(patron,texto)
print(busqueda)

print(busqueda.span())    #Solo la ubicacion
print(busqueda.start())    #Solo el comienzo
print(busqueda.end())      #Solo el final

busqueda=re.findall(patron,texto)       #Encontrar a todas
print(busqueda)
print(len(busqueda))                    #Cuenta todas las que hay

for hallazgo in re.finditer(patron,texto):
    print(hallazgo.span())                  #Mostrara su inicio y final de cada una de las existentes

texto='llama al 565-543-4324 ya mismo'
patron=r'\d\d\d-\d\d\d-\d\d\d\d'            #Utilizaremos la busqueda de este patron 3-3-4
#Otra opcion viable es: patron=r'\d{3}-\d{3}-\d{4}'
resultado=re.search(patron,texto)
print(resultado)
print(resultado.groups())                   #Muestra los digitos que encuentra


patron=re.compile(r'(\d{3})-(\d{3})-(\d{4})')       #Podemos obtener los valores del orden que existe
resultado=re.search(patron,texto)
print(resultado.group(2))                 #De los datos muestra la posicion 2

#Revisar que cumpla
clave=input('Clave: ')
patron=r'\D{1}\w{7}'
chequear=re.search(patron,clave)
print(chequear)

texto='No atendemos los lunes por la tarde'
buscar=re.search(r'lunes|martes',texto)    #|o
print(buscar)

buscar=re.search(r'.demos',texto)    #Aparece la parte de una palabra
print(buscar)

buscar=re.search(r'....demos....',texto)    #Aparece la parte de una palabra con mas .
print(buscar)

buscar=re.search(r'^\D$',texto)    #Vemos si un patrron existe al inicio del texto
print(buscar)

buscar=re.findall(r'[^\s]',texto)    #Imprime todo el texto que no esta separado
print(buscar)

buscar=re.findall(r'[^\s]+',texto)    #Imprime todo el texto que no esta separado en palabras junats
print(buscar)"""


#Comprimir y descomprimir desde python

import zipfile              #Para comprimir
"""
mi_zip=zipfile.ZipFile('archivo_comprimido.zip','w')
mi_zip.write('mi_textoD9.txt')
#mi_zip.write('mi_textoD9.1.1.txt')
mi_zip.close()"""

#Para descomprimir
zip_abierto=zipfile.ZipFile('archivo_comprimido.zip','r')
zip_abierto.extractall()

import shutil
#Para Comprimir
carpeta_origen='\ruta'
archivo_destino='Comprimido_Todo'
shutil.make_archive(archivo_destino,'zip',carpeta_origen)

shutil.unpack_archive('Comprimido_Todo.zip','Extraccion Termionada', 'zip  ')