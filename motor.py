
import pygame
import configuracion as config
import interfaz
import entradas
import random
import audio

#funcion para ejecutar una partida
def jugar(pantalla):

    reloj = pygame.time.Clock()

    #creacion de los objetos
    barra1 = pygame.Rect(20, 200, 15, 100)
    barra2 = pygame.Rect(765, 200, 15, 100)
    pelota = pygame.Rect(392, 242, 16, 16)

    velocidad_pelota_x = 5
    velocidad_pelota_y = 5

    puntos1 = 0
    puntos2 = 0

    #velocidad del oponente segun la dificultad
    if config.dificultad == "facil":
        velocidad_cpu = 2

    elif config.dificultad == "intermedio":
        velocidad_cpu = 3

    else:
        velocidad_cpu = 5

    partida_activa = True

    #bucle principal de la partida
    while partida_activa:

        #detectar eventos
        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                return "salir"

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    return "principal"

        #gestor de entradas
        entradas.mover_barras(barra1, barra2)

        #oponente automatico
        if config.modo == "individual":

            if pelota.centery < barra2.centery - 10:
                barra2.y -= velocidad_cpu

            elif pelota.centery > barra2.centery + 10:
                barra2.y += velocidad_cpu

            barra2.y = max(
                0, min(barra2.y, config.alto - barra2.height)
            )

        #movimiento de la pelota
        pelota.x += velocidad_pelota_x
        pelota.y += velocidad_pelota_y

        #colisiones verticales
        if pelota.top <= 0:
            pelota.top = 0
            velocidad_pelota_y = abs(velocidad_pelota_y)

        elif pelota.bottom >= config.alto:
            pelota.bottom = config.alto
            velocidad_pelota_y = -abs(velocidad_pelota_y)

        #colision con la barra izquierda
        if pelota.colliderect(barra1) and velocidad_pelota_x < 0:
            pelota.left = barra1.right
            velocidad_pelota_x *= -1
            audio.reproducir(audio.sonido_rebote)

        #colision con la barra derecha
        if pelota.colliderect(barra2) and velocidad_pelota_x > 0:
            pelota.right = barra2.left
            velocidad_pelota_x *= -1
            audio.reproducir(audio.sonido_rebote)

        #punto para el jugador 2
        if pelota.right < 0:

            puntos2 += 1
            pelota.center = (config.ancho // 2, config.alto // 2)
            velocidad_pelota_x = 5
            velocidad_pelota_y = random.choice([-5, 5])
            audio.reproducir(audio.sonido_punto)

        #punto para el jugador 1
        elif pelota.left > config.ancho:

            puntos1 += 1
            pelota.center = (config.ancho // 2, config.alto // 2)
            velocidad_pelota_x = -5
            velocidad_pelota_y = random.choice([-5, 5])
            audio.reproducir(audio.sonido_punto)

        #comprobar si existe un ganador
        if puntos1 >= config.limite_puntos:
            audio.reproducir(audio.sonido_victoria)
            return "Jugador 1"

        if puntos2 >= config.limite_puntos:

            audio.reproducir(audio.sonido_victoria)

            if config.modo == "individual":
                return "CPU"

            return "Jugador 2"
        

        #dibujar el fondo
        pantalla.fill(config.Negro)

        #dibujar la cancha
        pygame.draw.line(
            pantalla, config.Blanco,
            (400, 0), (400, 500), 2
        )

        #dibujar los objetos
        pygame.draw.rect(pantalla, config.Blanco, barra1)
        pygame.draw.rect(pantalla, config.Blanco, barra2)
        pygame.draw.ellipse(pantalla, config.Blanco, pelota)

        #mostrar puntuacion
        interfaz.mostrar_texto(pantalla, str(puntos1), 60, 300, 50)
        interfaz.mostrar_texto(pantalla, str(puntos2), 60, 500, 50)

        #mostrar instrucciones
        interfaz.mostrar_texto(
            pantalla, "ESC - Volver al menu", 22, 400, 480
        )

        pygame.display.flip()
        reloj.tick(config.fps)
