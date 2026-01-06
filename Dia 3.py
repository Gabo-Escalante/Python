"""
#Metodo index
#buscar la letra en el campo
mi_texto="Esta es una prueba"
resultado=mi_texto[0]
print(resultado)
mi_texto="Esta es una prueba"
resultado=mi_texto[9]
print(resultado)
mi_texto="Esta es una prueba"
resultado=mi_texto[-4]
print(resultado)

#buscar de izquierda a derecha una letra frase
mi_texto="Esta es una prueba"
resultado=mi_texto.index("n")
print(resultado)
#resultado=mi_texto.index("x")
#print(resultado)
resultado=mi_texto.index("prueba")
print(resultado)
resultado=mi_texto.index("a")
print(resultado)
#resultado=mi_texto.index("a",5,10)# buscar a de 5 a 10

#buscar de derecha a izquierda una letra frase
resu=mi_texto.rindex("a")
print(resu)
"""

"""
#Extraer sub-strings (Extraer palabras)
texto="ABCDEFGHIJKLM"
fragmento=texto[2:5]
print(fragmento)
fragmento=texto[:5]
print(fragmento)
fragmento=texto[2:10:2]#[inica:termina:va saltando de ]
print(fragmento)
fragmento=texto[::3]
print(fragmento)
fragmento=texto[::-1]
print(fragmento)
fragmento=texto[::-2]
print(fragmento)
"""

"""
#Metodos de string
#1 poner en mayusculas uper
texto="Este es el texto de Gabo"
resultado=texto.upper()
print(resultado)
resultado=texto[2].upper()
print(resultado)

#2  poner en en minusculas lower
texto="ESTE ES EL TEXTO DE GABO"
resultado=texto.lower()
print(resultado)
resultado=texto[2].lower()
print(resultado)

#3 separar texto split lo convierte en listas
texto="Este es el texto de Gabo"
resultado=texto.split() #separa solo los espacios
print(resultado)

resultado=texto.split("t")#separa por las t
print(resultado)

#4 unir con joins
a="Aprender"
b="Python"
c="es"
d="genial"
e=" ".join([a,b,c,d])
print(e)

#5 encontrar find
texto="Este es el texto de Gabo"
resultado=texto.find("s")
print(resultado)

#6 reemplzar replace
texto="Este es el texto de Gabo"
resultado=texto.replace("Gabo","Todos")
print(resultado)
texto="Este es el texto de Gabo"
resultado=texto.replace("e","o")
print(resultado)
"""

"""
#Propiedades de los Strings
#multiplicacion de strings
n1="Kari"
n2="na"
print(n1+n2)
print(n1*10)

#escribir vario texto y buscar palabras para falso o verdadero
poema="Mil pequeños peces blancos
como si hirviera
el color del agua"
print("agua" in poema)
print("sol" in poema)
print("agua" not in poema)
print("sol" not in poema)

#Ver la cantidad de caracteres que contiene
poema="Mil pequeños peces blancos"
print(len(poema))
"""

"""
#Listas
mi_lista=['a','b','c']
print(type(mi_lista))
otra_lista=['Hola',55,4.33]
print(type(otra_lista))

mi_lista=['a','b','c']
elementos=len(mi_lista)
print(elementos )

mi_lista=['a','b','c']
elemento=mi_lista[0]
print(elemento )

mi_lista=['a','b','c']
elementos=mi_lista[0:1]
print(elementos )

mi_lista=['a','b','c']
mi_lista2=['d','e','f']
print(mi_lista+mi_lista2)

mi_lista=['a','b','c']
mi_lista2=['d','e','f']
mi_lista3=mi_lista+mi_lista2
mi_lista3[0]='alfa'     #sobrescribir en la lista en el puesto 0
print(mi_lista3)

#metodos para las listas
mi_lista=['a','b','c']
mi_lista2=['d','e','f']
mi_lista3=mi_lista+mi_lista2
mi_lista3.append("g") #para agregar al final de la lista
print(mi_lista3)

mi_lista3.pop() #para eliminar el último elemento
print(mi_lista3)
mi_lista3.pop(0)#para eliminar uno en específico
print(mi_lista3)

#para ver el elemento eliminado
eliminado=mi_lista3.pop(0)
print(eliminado)


#Ordenar las listas ALFABETICAMENTE
lista=["g","o","b","m","c"]
lista.sort()
print(lista)

#Inversion del orden ALFABETICAMENTE
lista=["g","o","b","m","c"]
lista.sort()
lista.reverse()
print(lista)
"""

"""
#Diccionarios
diccionario={'c1':'valor1','c2':'valor2'}
print(type(diccionario))
print(diccionario)
resultado=diccionario['c1']
print(resultado)

cliente={'nombre':'Juan','apellido':'Fuentes','peso':88,'talla':1.76}
consulta=(cliente['apellido'])
print(consulta)
consulta=(cliente['talla'])
print(consulta)

dic={'c1':55,'c2':[10,20,30],'c3':{'s1':100,'s2':200}}
print(dic['c2'][1])
print(dic['c3']['s2'])

di={'c1':['a','b','c'],'c2':['d','e','f']}
print(di['c2'][1].upper())

dic={1:"a",2:"b"}
print(dic)
dic[3]='c'  #agregar al final
print(dic)
dic[2]='B'  #Sobrescribir
print(dic)

#Traer todas las llaves que tenemos
print(dic.keys())

#Traer todos los valores que tenemos
print(dic.values())

#Ver todos lo que está en el diccionario
print(dic.items())
"""

"""
#Tuples (Coleccion de elementos, como las listas y no se modifica la info)
mi_tuple=(1,2,3,4) # o sin parentesis
print(type(mi_tuple))
print(mi_tuple)
t=(5,5.6,'ff')
print(t)

mi_tuple=(1,2,3,4)
print(mi_tuple[0])
print(mi_tuple[-2])

#mi_tuple[0]=5    No se puede cambiar
#print(mi_tuple)

#Anidar tuple
mi_tuple=(1,2,(10,20),4)
print(mi_tuple[2][0])

#Castings en tople
mi_tuple=(1,2,(10,20),4)
mi_tuple=list(mi_tuple)
mi_tuple=tuple(mi_tuple)
print(type(mi_tuple))
print(mi_tuple)

t=(1,2,3)
x,y,z=t         #Tiene que tener la misma cantidad de variables
print(x,y,z)

t=(1,2,3,1)
print(t.count(1))   #conteo de las veces que hay un valor
print(t.count(2)) 
"""
"""

#Sets
mi_set=set([1,2,3,4,5])
print(type(mi_set))
print(mi_set)

otro_set={1,2,3}
print(type(otro_set))
print(otro_set)

mi_set=set([1,2,3,3,4,3,4,5]) #No imprime valores repetidos
print(mi_set)

#No se pueden poner listas ni diccionarios
#mi_set=set([1,2,3,[2,1,2,1],4,3,4,5])

#Si admite tuples
mi_set=set([1,2,(1,2,3,4),3,4,5])
print(mi_set)

mi_set=set([1,2,3,4,5])
print(len(mi_set))
print(2 in mi_set)

#Union de sets
s1={1,2,3}
s2={3,4,5}
s3=s1.union(s2)
print(s3)

#Agregar  sets
s1={1,2,3}
s1.add(4) #Lo agrega al final
s1.add(2) #No lo agrega por que ya existe

#Eliminar o descartar sets
s1.remove(3)
s1.discard(6) #si queremos descartar un valor que no existe en el set
print(s1)

s1={1,2,3}
sorteo=s1.pop() #Pop elimina un valor al azar
print(sorteo)

s1.clear()#Vacia el set
print(s1)
"""

"""
#Booleanos
var1=True       #Siempre va con mayusculas
var2=False
print(type(var1))
print(var1)

numero=5>2+3 #Si 5 es mayor que 2+3
print(type(numero))
print(numero)

numero=5==2+3
# = (Esto sea igua a esto), == (Comparacion de tipo boleana es decir solo entrega T o F)
print(type(numero))
print(numero)

numero=5>=2+3 #Si 5 es mayor o igual a 2+3
print(type(numero))
print(numero)

numero=5!=2+3 #Si son diferentes
print(type(numero))
print(numero)

numero=bool(5<6)
print(numero)

lista=[1,2,3,4]
control=5 not in lista
print(type(control))
print(control)

"""
mi_texto="Esta es una pruebaa"
resultado=mi_texto.count("a")
print(resultado)

#Proyecto del día 3
texto=input("Platicame como ha estado tu día: ").lower()
letras=[]
l1=input("Escribe una letra: ").lower()
letras.append(l1)
l2=input("Escribe otra letra: ").lower()
letras.append(l2)
l3=input("Escribe una ultima letra: ").lower()
letras.append(l3)
lt1=texto.count(l1)
lt2=texto.count(l2)
lt3=texto.count(l3)
print(f"La letra {l1} sale {lt1} veces!" )
print(f"La letra {l2} sale {lt2} veces!" )
print(f"La letra {l3} sale {lt3} veces!" )
print("\n")

separacion=texto.split()
print(f"El numero de palabras que hay en tu texto son: {len(separacion)}")

print("\n")
primerletra=texto[0]
print(f"Tu primer letra que escribiste fue: {primerletra}")
ultimaletra=texto[-1]
print(f"Tu ultima letra que escribiste fue: {ultimaletra}")
print("\n")

palabras=texto.split()
palabras.reverse()
textoinvertido=" ".join(palabras)
print(f"Este est tu texto invertido: \n{textoinvertido}")
print("\n")

python='python' in texto
dic={True:"si",False:"no"}
print(f"La palabra 'Python' {dic[python]} se encuentra en el texto")

#Dios mio estuvo dificil