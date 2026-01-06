import pygame
import random
import math
from pygame import mixer

#Inicializa pyGabme
pygame.init()

#Creamos la panalla
pantalla=pygame.display.set_mode((800,600))

#Titulo e Icono
pygame.display.set_caption("OVNI Invasion")
icono=pygame.image.load('Ovni.jpg')
pygame.display.set_icon(icono)
fondo=pygame.image.load('espacio.jpg')


#Agregar musica
mixer.music.load('fondo.mp3')
mixer.music.set_volume(0.5)
mixer.music.play(-1)


#Variables del Jugador
img_jdr=pygame.image.load('Nve.png')
jugador_X=368
jugador_Y=500
jugador_x_cambio=0

#Variables del Enemigo
img_ene= []
enemigo_X= []
enemigo_Y= []
enemigo_x_cambio= []
enemigo_y_cambio= []
cantidad_enemigos=8

for e in range(cantidad_enemigos):
    img_ene.append(pygame.image.load('enemigo.png'))
    enemigo_X.append(random.randint(0, 736))
    enemigo_Y.append(random.randint(50, 200))
    enemigo_x_cambio.append(0.5)
    enemigo_y_cambio.append(50)


#Variables de la bala
img_bala=pygame.image.load('bala.png')
bala_X=0
bala_Y=500
bala_x_cambio=0
bala_y_cambio=3
bala_visible=False

#puntaje
puntaje=0
fuente=pygame.font.Font('Home Writing.ttf',32)
texto_X=10
texto_Y=10

#Texto final del juego
fuente_final=pygame.font.Font('Home Writing.ttf',40)
def texto_final():
    mi_fuente_final=fuente_final.render('Game Over',True,(255,255,255))
    pantalla.blit(mi_fuente_final,(60,200))


#Funcion mostrar puntaje
def mostrar_puntaje(x,y):
    texto=fuente.render(f'Puntaje: {puntaje}',True,(255,255,255))
    pantalla.blit(texto,(x,y))

#Funcion jugador
def jugador(x,y):
    pantalla.blit(img_jdr,(x,y))

#Funcion enmigo
def enemigo(x,y,ene):
    pantalla.blit(img_ene[ene],(x,y))

#Funcion dispara bala
def disparar_bala(x,y):
    global bala_visible
    bala_visible=True
    pantalla.blit(img_bala,(x+20,y+10))

#Funcion detectar colisiones
def hay_colision(x_1,y_1,x_2,y_2):
    distancia=math.sqrt(math.pow(x_1-x_2,2)+math.pow(y_2-y_1,2))
    if distancia <27:
        return True
    else:
        return False

#Evitar que la pantalla se cierre
se_ejecuta=True
while se_ejecuta:

    #RGB
#    pantalla.fill((105, 144, 228))

    #Imagen de fondo
    pantalla.blit(fondo,(0,0))

    #Iterar eventos
    for evento in pygame.event.get():

        #Evento cerrar
        if evento.type == pygame.QUIT:
            se_ejecuta=False

        #Evento presionar teclas
        if evento.type == pygame.KEYDOWN :
            if evento.key == pygame.K_LEFT:
                jugador_x_cambio=-1
            if evento.key == pygame.K_RIGHT:
                jugador_x_cambio=+1
            if evento.key==pygame.K_SPACE:
                sonido_bala=mixer.Sound('disparo.mp3')
                sonido_bala.play()
                if not bala_visible:
                    bala_X=jugador_X
                    disparar_bala(bala_X,bala_Y)

        #Evento soltar flechas
        if evento.type == pygame.KEYUP:
            if evento.key == pygame.K_LEFT or evento.key == pygame.K_RIGHT:
                jugador_x_cambio=0

    #Modificar ubicacion del jugador
    jugador_X +=jugador_x_cambio

    #Mantener dentro de ventana al jugador
    if jugador_X<=0:
        jugador_X=0
    elif jugador_X>=736:
        jugador_X=736

    #Modificar ubicacion del enemigo
    for e in range(cantidad_enemigos):

        #fin del juego
        if enemigo_Y[e]>500:
            for k in range(cantidad_enemigos):
                enemigo_Y[k]=1000
            texto_final()
            break

        enemigo_X[e] +=enemigo_x_cambio[e]

    #Mantener dentro de ventana al enemigo
        if enemigo_X[e]<=0:
            enemigo_x_cambio[e]=0.7
            enemigo_Y[e]+=enemigo_y_cambio[e]
        elif enemigo_X[e]>=736:
            enemigo_x_cambio[e]=-0.7

        # colision
        colision = hay_colision(enemigo_X[e], enemigo_Y[e], bala_X, bala_Y)
        if colision:
            sonido_colision=mixer.Sound('golpe.mp3')
            sonido_colision.play()
            bala_Y = 500
            bala_visible = False
            puntaje += 1
            enemigo_X[e] = random.randint(0, 736)
            enemigo_Y[e]= random.randint(50, 200)

        enemigo(enemigo_X[e], enemigo_Y[e],e)

    #movimiento bala
    if bala_Y<=-64:
        bala_Y=500
        bala_visible=False

    if bala_visible:
        disparar_bala(bala_X,bala_Y)
        bala_Y-=bala_y_cambio



    jugador(jugador_X,jugador_Y)

    mostrar_puntaje(texto_X,texto_Y)


    #Actualizar
    pygame.display.update()