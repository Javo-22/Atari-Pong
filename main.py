
import pygame
import interfaz
import configuracion as config
import motor
import audio

#inicializacion del programa
pygame.init()
audio.inicializar()

pantalla = pygame.display.set_mode(
    (config.ancho, config.alto)
)

pygame.display.set_caption("Atari Pong")

reloj = pygame.time.Clock()

ejecutando = True
estado = "principal"
ganador = ""

#bucle principal del programa
while ejecutando:

    #ejecutar la partida
    if estado == "partida":

        resultado = motor.jugar(pantalla)

        if resultado == "salir":
            ejecutando = False

        elif resultado == "principal":
            estado = "principal"

        else:
            ganador = resultado
            estado = "ganador"

        continue

    #gestor de interfaz
    if estado == "principal":
        jugar, opciones, salir = interfaz.menu_principal(pantalla)

    elif estado == "modo":
        individual, multijugador, volver = interfaz.menu_modo(pantalla)

    elif estado == "dificultad":
        facil, intermedio, dificil, volver = interfaz.menu_dificultad(pantalla)

    elif estado == "puntos":
        cinco, diez, volver = interfaz.menu_puntos(pantalla)

    elif estado == "ganador":
        repetir, volver, salir = interfaz.menu_ganador(pantalla, ganador)

    elif estado == "opciones":
        sonido, idioma, controles, volver = interfaz.menu_opciones(pantalla)

    #detectar eventos del usuario
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            ejecutando = False

        if evento.type == pygame.MOUSEBUTTONDOWN:

            if evento.button == 1:

                #menu principal
                if estado == "principal":

                    if jugar.collidepoint(evento.pos):
                        estado = "modo"

                    elif opciones.collidepoint(evento.pos):
                        estado = "opciones"

                    elif salir.collidepoint(evento.pos):
                        ejecutando = False

                #modo de juego
                elif estado == "modo":

                    if individual.collidepoint(evento.pos):
                        config.modo = "individual"
                        estado = "dificultad"

                    elif multijugador.collidepoint(evento.pos):
                        config.modo = "multijugador"
                        estado = "puntos"

                    elif volver.collidepoint(evento.pos):
                        estado = "principal"

                #dificultad
                elif estado == "dificultad":

                    if facil.collidepoint(evento.pos):
                        config.dificultad = "facil"
                        estado = "puntos"

                    elif intermedio.collidepoint(evento.pos):
                        config.dificultad = "intermedio"
                        estado = "puntos"

                    elif dificil.collidepoint(evento.pos):
                        config.dificultad = "dificil"
                        estado = "puntos"

                    elif volver.collidepoint(evento.pos):
                        estado = "modo"

                #limite de puntos
                elif estado == "puntos":

                    if cinco.collidepoint(evento.pos):
                        config.limite_puntos = 5
                        estado = "partida"

                    elif diez.collidepoint(evento.pos):
                        config.limite_puntos = 10
                        estado = "partida"

                    elif volver.collidepoint(evento.pos):

                        if config.modo == "individual":
                            estado = "dificultad"

                        else:
                            estado = "modo"

                #pantalla del ganador
                elif estado == "ganador":

                    if repetir.collidepoint(evento.pos):
                        estado = "modo"

                    elif volver.collidepoint(evento.pos):
                        estado = "principal"

                    elif salir.collidepoint(evento.pos):
                        ejecutando = False


                #menu de opciones
                elif estado == "opciones":

                    if sonido.collidepoint(evento.pos):
                        config.sonido = not config.sonido

                    elif idioma.collidepoint(evento.pos):

                        if config.idioma == "es":
                            config.idioma = "en"
                        else:
                            config.idioma = "es"

                    elif controles.collidepoint(evento.pos):
                        config.invertir_controles = not config.invertir_controles

                    elif volver.collidepoint(evento.pos):
                        estado = "principal"

                break

    pygame.display.flip()
    reloj.tick(config.fps)

pygame.quit()
