
import pygame
import configuracion as config

#funcion para controlar las barras
def mover_barras(barra1, barra2):

    teclas = pygame.key.get_pressed()

    direccion = 1

    #invertir los controles si esta activado
    if config.invertir_controles:
        direccion = -1

    #movimiento del jugador 1
    if teclas[pygame.K_w]:
        barra1.y -= config.velocidad * direccion

    if teclas[pygame.K_s]:
        barra1.y += config.velocidad * direccion

    #movimiento del jugador 2
    if config.modo == "multijugador":

        if teclas[pygame.K_UP]:
            barra2.y -= config.velocidad * direccion

        if teclas[pygame.K_DOWN]:
            barra2.y += config.velocidad * direccion

    #evitar que las barras salgan de la cancha
    barra1.y = max(0, min(barra1.y, config.alto - barra1.height))
    barra2.y = max(0, min(barra2.y, config.alto - barra2.height))
