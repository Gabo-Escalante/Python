'''
#Extraer Titulo
import bs4
import requests

resultado=requests.get('https://escueladirecta-blog.blogspot.com/')
#print(resultado.text) #Obtener el codigo duente de la pagina
sopa=bs4.BeautifulSoup(resultado.text, 'lxml')
#print(sopa)         #Objeto para navegar entre sus componentes
print(sopa.select('title'))     #Obtenemos justo lo que queremos de esa pagina
print(sopa.select('title')[0])
print(sopa.select('title')[0].get_text())

parrafo_especial=sopa.select('p')[3].getText        #Para obtener solo el parrafo 3 y quitarle su etiqueta
print(parrafo_especial)
'''

#EXTRAER ELEMENTOS DE UNA CLASE
'''
caracter=" sintaxis=suop.select('div') resultados=Todos los elementos de la eiqueta div
caracter=# sintaxis=suop.select('#estilo_4') resultados=Elementos que contengan id='estilo4'
caracter=. sintaxis=suop.select('.columna_der') resultados=Elementos que contengan class='columna_der'
caracter=(ESPACIO) sintaxis=suop.select('div span') resultados=Cualquier elemento llamado span dentro de un 'div'
caracter=> sintaxis=suop.select('div>span') resultados=Cualquier elemento llamado span directamente dentro de un elemento 'div' sin nada en el medio
'''
'''
import bs4
import requests
resultado=requests.get('https://escueladirecta-blog.blogspot.com/')
sopa=bs4.BeautifulSoup(resultado.text, 'lxml')
columna_lateral=sopa.select('.sidebar-block')
print(columna_lateral)

columna_lateral=sopa.select('.content p')
for p in columna_lateral:
    print(p.getText())'''
'''
#EXTRAER IMAGENES
import bs4
import requests
resultado=requests.get('https://www.escueladirecta.com/l/products?sortKey=name&sortDirection=asc&page=1')
sopa=bs4.BeautifulSoup(resultado.text, 'lxml')

imagenes=sopa.select('img')
for i in imagenes:
    print(i)'''

import bs4
import requests

#Crear una url sin numero de pagina
url_base='https://books.toscrape.com/catalogue/page-{}.html'

#Lista de titulos con 4 o 5 estrellas
titulos_rating_alto=[]

#iterar paginas
for pagina in range(1,51):
    #Crear sopa en cada pagina
    url_pagina=url_base.format(pagina)
    resultado=requests.get(url_pagina)
    sopa=bs4.BeautifulSoup(resultado.text, 'lxml')

    #seleccionar datos de los libros
    libros=sopa.select('.product_pod')

    #iterar en los libros
    for libro in libros:

        #Chequear que tengan 4 o 5 estrellas
        if len(libro.select('.star-rating.Four'))!=0 or len(libro.select('.star-rating.Five'))!=0:

            #Guardar el titulo en variable
            titulo_libro=libro.select('a')[1]['title']

            #agregar el titulo a la lista
            titulos_rating_alto.append(titulo_libro)

#Ver libros 4 u 5 estrellas en consola
for t in titulos_rating_alto:
    print(t)