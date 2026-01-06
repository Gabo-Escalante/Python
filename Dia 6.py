"""
#Abrir y manipular archivos
#leer archivos
mi_archivo=open('prueba.txt')  #Abrir
print(mi_archivo.read())       #Leer y mostrar
mi_archivo.close()             #Cerrar

#Leer archivos linea por linea
mi_archivo=open('prueba.txt')
linea=mi_archivo.readline()                                                         #Imprime solo la primer linea
print(linea)
linea=mi_archivo.readline()                                                         #Imprime las siguientes lineas con una linea intermedia
print(linea)
linea=mi_archivo.readline()                                                         #Imprime las siguientes lineas con una linea intermedia
print(linea)
mi_archivo.close()

#leer archivos linea por linea unidas
mi_archivo=open('prueba.txt')
linea=mi_archivo.readline()                                                         #Imprime solo la primer linea
print(linea.rstrip())                                                               #Ayuda a quitar ese salto de linea inecesario
linea=mi_archivo.readline()                                                         #Imprime las siguientes lineas
print(linea.rstrip())
linea=mi_archivo.readline()
print(linea.rstrip())
mi_archivo.close()

#leer archivos linea por linea separadas
mi_archivo=open('prueba.txt')
for l in mi_archivo:                                                                #Por cada linea en mi archivo
    print("Aqui dice "+ l)                                                          #Imprima aqui dice ....
mi_archivo.close()

#Pasar las lineas para una lista
mi_archivo=open('prueba.txt')
todas=mi_archivo.readlines()
print(todas)
mi_archivo.close()
"""
"""
#Crear y escribir archivos
#solo lectura r, solo escritura w, solo escritura al final del archivo a
#Solo escritura
archivo=open('prueba1.txt','w')                                                     #Abrimos el archivo en modo Write aunque es prueba 1 esta creando uno nuevo
archivo.write('soy el nuevo texto ')                                                #Escribirmos en el archivo reemplazando su contenido original
archivo.close()                                                                     #Cerramos

#Modificacion del texto y varias lineas
archivo=open('prueba.txt','w')
archivo.write('Hola\n')                                                             #Escibe sobre el archivo pero si añadimos salto de linea 
archivo.write('Mundo')
archivo.close()
archivo=open('prueba.txt','w')      
archivo.write('''Hola                                                               #Otra forma de añadir saltos de linea
mudno
aqui
estoy''')
archivo.close()
archivo=open('prueba.txt','w')
archivo.writelines(['Hola ','mundo ','aqui ','estoy'])                              #Otra forma de añadir info a el txt
archivo.close()

archivo=open('prueba.txt','w')
lista=['Hola ','mundo ','aqui ','estoy']                                            #Añadimos info pero con saltos de liena
for p in lista:                                                                     #Por cada palabra en lista  
    archivo.writelines(p+'\n')                                                      #Escribir palabra con salto de linea
archivo.close()

#abrir el archivo y escribir despues de lo que hay
archivo=open('prueba.txt','a')
archivo.write('bienvenido')                                                         #Añadimos informacion despues de lo que hay
archivo.close()
"""
"""
#Directorios
#Visualizar ruta
import os
ruta=os.getcwd()                                                                    #Obtener el directorio de trabajo actual
print(ruta)

#Visualizar otra ruta
ruta=os.chdir('C:\\Users\\angel\\OneDrive\\Escritorio\\Nueva carpeta')              #Cambiar el directorio 
archivo=open('holaPython.txt')                                                      #Abrir el archivo del directorio seleccinado
print(archivo.read())

#Crear carpeta en la otra ruta
ruta=os.makedirs('C:\\Users\\angel\\OneDrive\\Escritorio\\Nueva carpeta\\Otra')     #Creamos nuevas carpetas

import os
#Obtener elementos de un archivo
ruta='C:\\Users\\angel\\OneDrive\\Documentos\\Python\\prueba.txt'                   
elemento=os.path.dirname(ruta)                                                      #Obtenemos el nombre del directorio
print(elemento)

ruta='C:\\Users\\angel\\OneDrive\\Documentos\\Python\\prueba.txt'
elemento=os.path.split(ruta)                                                        #Nos da el directorio base + aparte la ruta del elemento
print(elemento)

#Eliminar carpeta
os.rmdir('C:\\Users\\angel\\OneDrive\\Escritorio\\Nueva carpeta\\Otra')             #Eliminar carpeta Otra


otro_archivo=open('C:\\Users\\angel\\OneDrive\\Escritorio\\Nueva carpeta\\holaPython.txt') 
print(otro_archivo.read())                                                        

#Abrir rutas desde cualquier sistema operativo
from pathlib import Path                                                            #Path es un objeto
carpeta=Path('C:/Users/angel/OneDrive/Escritorio/Nueva carpeta')                    #Permite abrir la ruta en cualquier sistema operativo
archivo=carpeta/'holaPython.txt'
mi_archivo=open(archivo)
print(mi_archivo.read())
"""
"""
#Pathlib
from pathlib import Path
#no abrimos ni cerramos el archivo
#Contenido del texto
carpeta=Path("C:\\Users\\angel\\OneDrive\\Documentos\\Python\\prueba.txt")
print(carpeta.read_text())                                                          #Lee la inf sin abrir ni cerrar

#Nombre del texto
carpeta=Path("C:\\Users\\angel\\OneDrive\\Documentos\\Python\\prueba.txt")
print(carpeta.name)                                                                 #Nos mostrara el nombre del archivo

#tipo de archivo
carpeta=Path("C:\\Users\\angel\\OneDrive\\Documentos\\Python\\prueba.txt")
print(carpeta.suffix)                                                               #Nos muestra el sufijo (.txt,.pdf,etc.)

#Nombre del archivo sin sufijo
carpeta=Path("C:\\Users\\angel\\OneDrive\\Documentos\\Python\\prueba.txt")
print(carpeta.stem)                                                                 #Nombre sin la terminacion

#Ver si no existe
carpeta=Path("C:\\Users\\angel\\OneDrive\\Documentos\\Python\\prueba.txt")
if not carpeta.exists():
    print("No existe el archivo")
else:
    print('Existe el archivo')

from pathlib import Path,PureWindowsPath                                            #Convierte cualquier ruta que exista a una de windows
carpeta=Path("C:\\Users\\angel\\OneDrive\\Documentos\\Python\\prueba.txt")
ruta_windows=PureWindowsPath(carpeta)
print(ruta_windows)
"""

"""
#Path
#Construir objeto de tipo ruta
from pathlib import Path
guia=Path('Barcelona','Sagrada_Familia.txt')                                        #Construye objetos en una ruta de acceso
print(guia)

base=Path.home()#Ruta absoluta                                                      #Crea la ruta base 
guia=Path(base ,'Barcelona','Sagrada_Familia.txt')
print(base) #Crea en automatico la ruta abstoluta
print(guia)

base=Path.home()
guia=Path(base,'Europa','España',Path('Barcelona','Sagrada_Familia.txt'))           #Rutas dentro de rutas
print(guia)

base=Path.home()
guia=Path(base,'Europa','España',Path('Barcelona','Sagrada_Familia.txt'))
guia2=guia.with_name('La_Pedrera.txt')                                              #Permite reelegir la ruta prinicpal menos el ultimo que es diferente
print(guia)
print(guia2)

base=Path.home()
guia=Path(base,'Europa','España',Path('Barcelona','Sagrada_Familia.txt'))
print(guia.parent)                                                                  #No escribe la ultima ruta

base=Path.home()
guia=Path(base,'Europa','España',Path('Barcelona','Sagrada_Familia.txt'))
print(guia.parent.parent)                                                           #No escribe la ultima ruta ni la peultima y asi las veces que quieras

guia=Path(Path.home(),'Europa')                                                     #Ver la ruta base + eupa
for txt in Path(guia).glob("*.txt"):                                                #Por cada .txt en guia todos los txt
    print(txt)                                                                      #imprimir cada txt

guia=Path(Path.home(),'Europa')                                                     #Ver la ruta base + eupa
for txt in Path(guia).glob("**/*.txt"):                                             #Ver todos los txt incluso subdirectorios en Europa
    print(txt)                                                                      #Imprimir cada txt

guia=Path('Europa','España','Barcelona','Sagrada_Familia.txt')
en_europa=guia.relative_to(Path('Europa'))                                          #Rutas relacionadas entre si con el objeto establecido
en_españa=guia.relative_to(Path('Europa','España'))                                 #Rutas relacionadas entre si
"""

"""
#Limpiar la consola
from os import system                                                               #Importacion system
nombre=input('Dime tu nombre: ')
edad=input('Dime tu edad: ')
system('cls')                                                                       #Limpia pantalla en windows en otros 'clear'

print(f'Tu nombre es {nombre}, y tienes {edad} años')
"""

from os import system
from pathlib import Path
import os
Nombre=input('Hola ¿Como te llamas?: \n')
print(f'\nMucho gusto {Nombre} Bienvenido a este recetario!! las rectas estan en:')
ruta='C:\\Users\\angel\\OneDrive\\Documentos\\Python\\Recetas'
elemento=os.path.split(ruta)
print(elemento)
recetas = list(Path(ruta).glob("**/*.txt"))
# Si hay recetas encontradas
if recetas:
    print(f"\nSe encontraron {len(recetas)} recetas")
else:
    print("\nNo se encontraron archivos .txt en la carpeta Recetas.")

print('\nQue deseas hacer?')
def caso1():
    system('cls')
    print('Estamos viendo lo que hay por aqui')
    print(f"\n Categorías dentro de \n{ruta}:\n")
    categorias = [carpeta for carpeta in os.listdir(ruta) if os.path.isdir(os.path.join(ruta, carpeta))]

    if not categorias:
        print("No hay categorías disponibles.")
        return

    # Mostrar las categorías disponibles
    for i, cat in enumerate(categorias, start=1):
        print(f"{i}. {cat}")

    # Elegir una categoría
    try:
        opcion = int(input("\nElige una categoría (número): "))
        categoria_elegida = categorias[opcion - 1]
    except (ValueError, IndexError):
        print("Opción inválida.")
        return

    # Buscar recetas dentro de esa categoría
    ruta_categoria = os.path.join(ruta, categoria_elegida)
    recetas_cat = list(Path(ruta_categoria).glob("*.txt"))

    if recetas_cat:
        print(f"\nRecetas en la categoría '{categoria_elegida}':\n")
        for j, receta in enumerate(recetas_cat, start=1):
            print(f"{j}. {receta.name}")

        # Permitir abrir una receta
        try:
            num = int(input("\nElige una receta para leer (número): "))
            receta_elegida = recetas_cat[num - 1]
        except (ValueError, IndexError):
            print("Opción inválida.")
            return

        # Mostrar contenido
        print(f"\nEn {receta_elegida.name} hay: \n")
        mi_archivo = open(receta_elegida)
        print(mi_archivo.read())
        mi_archivo.close()
    else:
        print("No hay recetas en esta categoría.")
def caso2():
    system('cls')
    print('Vamos a crear una receta!')
    print(f"\n Categorías dentro de \n{ruta}:\n")
    categorias = [carpeta for carpeta in os.listdir(ruta) if os.path.isdir(os.path.join(ruta, carpeta))]

    if not categorias:
        print("No hay categorías disponibles.")
        return

    # Mostrar las categorías disponibles
    for i, cat in enumerate(categorias, start=1):
        print(f"{i}. {cat}")

    #Elegir categoria
    try:
        opcion=int(input("\nElige una categoría para crear la receta : "))
        categoria_elegida = categorias[opcion - 1]
    except (ValueError, IndexError):
        print("Opción inválida.")
        return

    ruta_categoria = os.path.join(ruta, categoria_elegida)

    #crear nombre
    nombre_receta = input("Escribe el nombre de la nueva receta: \n").strip()
    if not nombre_receta:
        print("Nombre no válido.")
        return

    nombre_archivo = nombre_receta + ".txt"
    ruta_archivo = os.path.join(ruta_categoria, nombre_archivo)

    # Crear contenido
    print("Escribe el contenido de la receta (cuando termines escribe 'FIN' en una línea):\n")
    lineas = []
    while True:
        linea = input()
        if linea.upper() == "FIN":
            break
        lineas.append(linea)

    contenido = "\n".join(lineas)

    # Guardar archivo
    with open(ruta_archivo, "w", encoding="utf-8") as archivo:
        archivo.write(contenido)

    print(f"\nReceta '{nombre_archivo}' creada con éxito en la categoría '{categoria_elegida}'.")
def caso3():
    system('cls')
    print('Vamos a crear una categoria!')
    print(f"\n Categorías dentro de \n{ruta}:\n")
    categorias = [carpeta for carpeta in os.listdir(ruta) if os.path.isdir(os.path.join(ruta, carpeta))]
    for cat in categorias:
        print(f"- {cat}")

    NombreCategoria = input('\n¿Cómo quieres nombrar esta categoría?: ').strip()

    if not NombreCategoria:
        print("Nombre inválido.")
        return

    nueva_ruta = os.path.join(ruta, NombreCategoria)

    # Validar si ya existe
    if os.path.exists(nueva_ruta):
        print(f"La categoría '{NombreCategoria}' ya existe.")
        return

    # Crear carpeta
    try:
        os.makedirs(nueva_ruta)
        print(f"Categoría '{NombreCategoria}' creada exitosamente.")
    except Exception as e:
        print(f"Error al crear la categoría: {e}")
def caso4():
    system('cls')
    print('Vamos a eliminar una receta!')
    # Obtener categorías
    categorias = [carpeta for carpeta in os.listdir(ruta)
                  if os.path.isdir(os.path.join(ruta, carpeta))]

    if not categorias:
        print("No hay categorías disponibles.")
        return

    # Mostrar categorías
    for i, cat in enumerate(categorias, start=1):
        print(f"{i}. {cat}")

    # Elegir categoría
    try:
        opcion = int(input("\nElige una categoría: "))
        categoria_elegida = categorias[opcion - 1]
    except (ValueError, IndexError):
        print("Opción inválida.")
        return

    ruta_categoria = os.path.join(ruta, categoria_elegida)

    # Mostrar recetas dentro de la categoría
    recetas = [r for r in os.listdir(ruta_categoria) if r.endswith(".txt")]

    if not recetas:
        print("\nEsta categoría NO contiene recetas.")
        return

    print("\nRecetas disponibles:\n")
    for i, rec in enumerate(recetas, start=1):
        print(f"{i}. {rec}")

    # Elegir receta a eliminar
    try:
        num = int(input("\nElige la receta a eliminar: "))
        receta_elegida = recetas[num-1]
    except (ValueError, IndexError):
        print("Opción inválida.")
        return

    ruta_receta = os.path.join(ruta_categoria, receta_elegida)

    # Confirmar eliminación
    confirm = input(f"\n¿Seguro que deseas eliminar '{receta_elegida}'? (s/n): ").lower()
    if confirm != 's':
        print("Operación cancelada.")
        return

    # Eliminar archivo
    try:
        os.remove(ruta_receta)
        print(f"\nLa receta '{receta_elegida}' fue eliminada exitosamente.")
    except Exception as e:
        print(f"Error al eliminar la receta: {e}")
def caso5():
    system('cls')
    print('Vamos a eliminar una categoria!')
    # Obtener categorías
    categorias = [carpeta for carpeta in os.listdir(ruta)
                  if os.path.isdir(os.path.join(ruta, carpeta))]

    if not categorias:
        print("No hay categorías disponibles.")
        return

    # Mostrar categorías
    for i, cat in enumerate(categorias, start=1):
        print(f"{i}. {cat}")

    # Elegir categoría
    try:
        opcion = int(input("\nElige una categoría a eliminar : "))
        categoria_elegida = categorias[opcion - 1]
    except (ValueError, IndexError):
        print("Opción inválida.")
        return

    # Confirmación
    confirmar = input(f"\n¿Seguro que deseas eliminar la categoría '{categoria_elegida}'? (s/n): ").lower()
    if confirmar != 's':
        print("Operación cancelada.")
        return

    # Eliminar archivo
    try:
        ruta_categoria = os.path.join(ruta, categoria_elegida)
        os.rmdir(ruta_categoria)
        print(f"\nLa categoria '{categoria_elegida}' fue eliminada exitosamente.")
    except Exception as e:
        print(f"Error al eliminar la receta: {e}")
def caso6():
    system('cls')
    print('Vamos a terminar')
    exit()

switch = {
    1: caso1,
    2: caso2,
    3: caso3,
    4: caso4,
    5: caso5,
    6: caso6,
}

opcion = int(input("""
 [1] Leer receta
 [2] Crear receta
 [3] Crear categoria
 [4] Eliminar receta
 [5] Eliminar categoria
 [6] Cerrar programa
 Elige una opción:"""))
funcion = switch.get(opcion, lambda: print("Opción no válida"))
funcion()
