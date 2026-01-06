import pyttsx3
import speech_recognition as sr
import pywhatkit
import yfinance as yf
import pyjokes
import webbrowser
import datetime
import wikipedia

'''
#Diferentes voces que existen para nuestro asistente
engine=pyttsx3.init()
for voz in engine.getProperty('voices'):
    print(voz)'''

#Cargar una nueva voz
id1=r'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_ES-MX_SABINA_11.0'
id2=r'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_ZIRA_11.0'

#escuchar nuestro mic, y devolver audio como texto
def transformar_audio_en_texto():

    #almacernar recognizer en variable
    r=sr.Recognizer()

    #Configurar el microfono
    with sr.Microphone() as origen:

        #Tiempo de espera
        r.pause_threshold=0.8

        #Informar que comenzo la grabacion
        print('Ya pudes hablar')

        #guardar lo que escuche como audio
        audio=r.listen(origen)

        try:
            #buscar en google
            pedido=r.recognize_google(audio,language='es-mx')

            #prueba de que pudo ingresar
            print('Dijiste: '+pedido)

            #devolver pedido
            return pedido

        #En caso de no comprender el audio
        except sr.UnknownValueError:

            #prueba de que no comprendio el audio
            print('Ups no te entendi')

            #Devolver error
            return 'Sigo esperando'

        #En caso de no resolver el pedido
        except sr.RequestError:

            # prueba de que no comprendio el audio
            print('Ups no hay servicio')

            # Devolver error
            return 'Sigo esperando'

        #Error onesperado
        except:

            # prueba de que no comprendio el audio
            print('Ups algo ha salido mal')

            # Devolver error
            return 'Sigo esperando'

#funcion para que el asistente pueda ser escuchado
def hablar(mensaje):

    #encender el motor de pyttsx3
    engine = pyttsx3.init()
    engine.setProperty('voice',id1)

    #pronunciar mensaje
    engine.say(mensaje)
    engine.runAndWait()

#Informar el dia de la semana
def pedir_dia():

    #crear variable con datos de hoy
    dia=datetime.date.today()
    print(dia)

    #Crear variable para el dia de semana
    dia_semana=dia.weekday()
    print(dia_semana)

    #diccionario con dias
    calendario={0:'Lunes',1:'Martes',2:'Miercoles',3:'Jueves',4:'Viernes',5:'Sabado',6:'Domingo'}

    #Decir el dia de la semana
    hablar(f'Hoy es {calendario[dia_semana]}')

#Informar que hora es
def pedir_hora():

    #Crear variable con los datos de la hora
    hora=datetime.datetime.now()
    hora= f'En este momento son las {hora.hour} horas con {hora.minute} minutos y {hora.second} segundos'
    print(hora)

    #decir la hora
    hablar(hora)

#Funcion saludo inicioal
def saludo_inicial():

    #Crear variable con datos de hora
    hora=datetime.datetime.now()
    if hora.hour<6 or hora.hour>20:
        momento='Buenas noches'
    elif 6 <= hora.hour < 13:
        momento='Buen día'
    else:
        momento='Buenas tardes'

    #decir el saludo
    hablar (f'{momento}, soy Toña, tu asistente personal. Por favor, dime en que te puedo ayudar')

#Funcion central del asisstente
def pedir_cosas():

    #Activar saludo inicial
    saludo_inicial()

    #variable de corte
    comenzar=True

    #loop central
    while comenzar:

        #activar el micro y guardar el pedido en un string
        pedido=transformar_audio_en_texto().lower()

        if 'abrir youtube' in pedido:
            hablar('Con gusto, estoy abriendo Youtube')
            webbrowser.open('https://www.youtube.com')
            continue
        elif 'abrir navegador' in pedido:
            hablar('Claro, estoy en eso')
            webbrowser.open('https://www.google.com')
            continue
        elif 'qué día es hoy' in pedido:
            pedir_dia()
            continue
        elif 'qué hora es' in pedido:
            pedir_hora()
            continue
        elif 'busca en wikipedia' in pedido:
            hablar('Buscando eso en wikipedia')
            pedido=pedido.replace('busca en wikipedia','')
            wikipedia.set_lang('es')
            resultado=wikipedia.summary(pedido,sentences=1)
            hablar('Wikipedia dice lo siguiente: ')
            hablar(resultado)
            continue
        elif 'busca en internet' in pedido:
            hablar('Estoy en eso ')
            pedido=pedido.replace('busca en internet','')
            pywhatkit.search(pedido)
            hablar('Esto es lo que he encontrado')
            continue
        elif 'reproducir' in pedido:
            hablar('Buena idea reproduciendo')
            pywhatkit.playonyt(pedido)
            continue
        elif 'broma' in pedido:
            hablar(pyjokes.get_joke(language='es'))
            continue
        elif 'precio de las acciones' in pedido:
            accion=pedido.split('de')[-1].strip()
            cartera={'apple':'APPL',
                     'amazon':'AMZN',
                     'google':'GOOGL',}
            try:
                accion_buscada=cartera[accion]
                accion_buscada=yf.Ticker(accion_buscada)
                precio_actual=accion_buscada.info['regularMarketPrice']
                hablar(f'La encontre, el precio de {accion} es {precio_actual}')
                continue
            except:
                hablar('Predón no la heencontrado')
                continue
        elif 'adiós' in pedido:
            hablar('Me voy a descansar, cualquier cosa me avisas')
            break

pedir_cosas()