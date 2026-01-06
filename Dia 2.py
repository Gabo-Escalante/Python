"""
reglasde variables
1.-legible
2.-unidad
3.-hispanismos
4.-numeros
5.-signos
6.-palabas clave
#Variables
nombre="Angel"
print(nombre)
nombre="Gabriel"
print(nombre)
edad=23
edad2=15
print(edad+edad2)
nombre = input("Dime tu nombre: ")
print("Tu nombre es: " +nombre)
nombre = "hola "
nombre2= "Python"
frase= nombre+nombre2
print(frase)
"""
"""
#integers y float (enteros y decimales)
mi_numero=1
print(mi_numero)
print(type(mi_numero)) #saber el tipo de mi variable
mi_numero=1+3
print(mi_numero+ mi_numero)
mi_numero=5.8
print(mi_numero)
print(type(mi_numero))
edad=input("Dime tu edad: ")
print("Tu edad es "+edad)
nueva_edad=1+edad   #con un input no se puede hacer una suma con orto tipo de dato
print("vas a cumplir "+nueva_edad) """


"""
#Conversion de tipos de datos
num1=20
num2=20.5
num1=num1+num2
print(type(num1))
print(type(num2))

num1=5.8
print(num1)
print(type(num1))

num2=int(num1)
print(num2)
print(type(num2))

edad=input("Dime tu edad: ")
print(type(edad))
edad=int(edad)
print(type(edad))
nueva_edad=1+edad
print(nueva_edad)
print("Tu nueva edad sera: "+nueva_edad)
"""

"""
#Formatear cadenas
X=10
Y=5
print("Mis numeros son: "+str(X)+" y "+str(Y))
print("Mis numeros son {} y {}".format(X,Y))
print("Mis numeros son {} y {} es igual a {}".format(X,Y,X+Y))

color="Rojo"
matricula=541926
print(f"El auto es {color} y su matrucla es {matricula}")
"""

"""
#Operadoresd matematicos
X=6
Y=2
Z=7
print(f"{X} mas {Y} es igual a {X+Y}")
print(f"{X} menos {Y} es igual a {X-Y}")
print(f"{X} por {Y} es igual a {X*Y}")
print(f"{X} dividido {Y} es igual a {X/Y}")

print(f"{Z} divido al piso de {Y} es igua a {Z//Y}")
print(f"{Z} modulo de {Y} es igua a {Z%Y}")
print(f"{X} elevado a la {Y} es igual a {X**Y}")
print(f"{X} elevado a la {3} es igual a {X**3}")
print(f"La raiz cuadrada de {X} es {X**0.5}")
"""

"""
#Redondeo
resultado=90/70
redondeo=round(resultado)
print(resultado)

valor=round(95.6666666666666666,2)
print(valor)
valor=round(95.6666666666666666,3)
print(valor)
valor=round(95.6666666666666666)
print(valor)
valor=round(95.6666666666666666)
print(valor)
print(type(valor))

valor=95.6666666666666666
print(round(valor))
print(type(valor))
"""

#Proyecto del dia 2
nombre=input("¿Cual es tu nombre?: ")
ventas_totales=float(input("¿Cuales fueron tus ventas totales?: "))
ganancias=round(ventas_totales*0.13,2)
print(f"Ok {nombre} tus ganancias fueron de {ganancias}")