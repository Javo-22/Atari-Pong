import pygame
import configuracion as config

#funcion para mostrar texto
def mostrar_texto(pantalla, texto, tamano, x, y):

    texto = config.traducir(texto)
    fuente = pygame.font.Font(None, tamano)
    imagen = fuente.render(texto, True, config.Blanco)
    rectangulo = imagen.get_rect(center=(x, y))
    pantalla.blit(imagen, rectangulo)


#funcion para dibujar botones
def dibujar_boton(pantalla, texto, x, y, ancho, alto):

    boton = pygame.Rect(x, y, ancho, alto)

    mouse = pygame.mouse.get_pos()

    #cambiar el color al pasar cursor
    if boton.collidepoint(mouse):
        pygame.draw.rect(pantalla, config.Gris, boton)

    pygame.draw.rect(pantalla, config.Blanco, boton, 2)

    mostrar_texto(
        pantalla, texto, 32,
        boton.centerx, boton.centery
)

    return boton 

#funcion del menu principal
def menu_principal(pantalla):

    pantalla.fill(config.Negro)

    mostrar_texto(
        pantalla, "Atari Pong", 75, 400, 100
    )

    jugar = dibujar_boton(
        pantalla, "Jugar", 250, 180, 300, 55
    )

    opciones = dibujar_boton(
        pantalla, "Opciones", 250, 260, 300, 55
    )

    salir = dibujar_boton(
        pantalla, "Salir", 250, 340, 300, 55
    )

    return jugar, opciones, salir

#funcion para seleccionar el modo de juego
def menu_modo(pantalla):

    pantalla.fill(config.Negro)

    mostrar_texto(pantalla, "Modo de juego", 55, 400, 100)

    individual = dibujar_boton(
        pantalla, "Un jugador", 250, 180, 300, 55
    )

    multijugador = dibujar_boton(
        pantalla, "Dos jugadores", 250, 260, 300, 55
    )

    volver = dibujar_boton(
        pantalla, "Volver", 250, 340, 300, 55
    )

    return individual, multijugador, volver


#funcion para seleccionar la dificultad
def menu_dificultad(pantalla):

    pantalla.fill(config.Negro)

    mostrar_texto(pantalla, "Dificultad", 55, 400, 70)

    facil = dibujar_boton(
        pantalla, "Facil", 250, 130, 300, 55
    )

    intermedio = dibujar_boton(
        pantalla, "Intermedio", 250, 210, 300, 55
    )

    dificil = dibujar_boton(
        pantalla, "Dificil", 250, 290, 300, 55
    )

    volver = dibujar_boton(
        pantalla, "Volver", 250, 370, 300, 55
    )

    return facil, intermedio, dificil, volver


#funcion para seleccionar el limite de puntos
def menu_puntos(pantalla):

    pantalla.fill(config.Negro)

    mostrar_texto(pantalla, "Limite de puntos", 55, 400, 100)

    cinco = dibujar_boton(
        pantalla, "5 puntos", 250, 180, 300, 55
    )

    diez = dibujar_boton(
        pantalla, "10 puntos", 250, 260, 300, 55
    )

    volver = dibujar_boton(
        pantalla, "Volver", 250, 340, 300, 55
    )

    return cinco, diez, volver



#funcion para mostrar el ganador
def menu_ganador(pantalla, ganador):

    pantalla.fill(config.Negro)

    mostrar_texto(
        pantalla, "Fin de la partida", 60, 400, 80
    )

    #traducir el mensaje del ganador
    if config.idioma == "en":
        mensaje = "Winner: " + config.traducir(ganador)
    else:
        mensaje = "Ganador: " + ganador

    mostrar_texto(pantalla, mensaje, 45, 400, 150)

    repetir = dibujar_boton(
        pantalla, "Volver a jugar", 250, 220, 300, 55
    )

    volver = dibujar_boton(
        pantalla, "Menu principal", 250, 300, 300, 55
    )

    salir = dibujar_boton(
        pantalla, "Salir", 250, 380, 300, 55
    )

    return repetir, volver, salir


#funcion para mostrar el menu de opciones
def menu_opciones(pantalla):

    pantalla.fill(config.Negro)

    mostrar_texto(pantalla, "Opciones", 60, 400, 70)

    #estado del sonido
    if config.sonido:
        texto_sonido = "Sonido: Activado"
    else:
        texto_sonido = "Sonido: Desactivado"

    #idioma seleccionado
    if config.idioma == "es":
        texto_idioma = "Idioma: Español"
    else:
        texto_idioma = "Idioma: Ingles"

    #estado de los controles
    if config.invertir_controles:
        texto_controles = "Invertir controles: Si"
    else:
        texto_controles = "Invertir controles: No"

    sonido = dibujar_boton(
        pantalla, texto_sonido, 175, 130, 450, 55
    )

    idioma = dibujar_boton(
        pantalla, texto_idioma, 175, 210, 450, 55
    )

    controles = dibujar_boton(
        pantalla, texto_controles, 175, 290, 450, 55
    )

    volver = dibujar_boton(
        pantalla, "Volver", 175, 370, 450, 55
    )

    return sonido, idioma, controles, volver
