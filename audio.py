
import pygame
import math
import configuracion as config
from array import array

sonido_rebote = None
sonido_punto = None
sonido_victoria = None

#generar un sonido retro
def crear_sonido(frecuencia, duracion):

    tasa, formato, canales = pygame.mixer.get_init()

    muestras = array("h")

    for i in range(int(tasa * duracion)):

        valor = int(
            5000 * math.sin(
                2 * math.pi * frecuencia * i / tasa
            )
        )

        for canal in range(canales):
            muestras.append(valor)

    return pygame.mixer.Sound(buffer=muestras)


#inicializar los efectos de sonido
def inicializar():

    global sonido_rebote, sonido_punto, sonido_victoria

    try:
        if not pygame.mixer.get_init():
            pygame.mixer.init()

        sonido_rebote = crear_sonido(440, 0.08)
        sonido_punto = crear_sonido(220, 0.20)
        sonido_victoria = crear_sonido(660, 0.40)

    except pygame.error:
        print("No se pudo inicializar el audio")


#reproducir un efecto si el sonido esta activado
def reproducir(efecto):

    if config.sonido and efecto is not None:
        efecto.play()
