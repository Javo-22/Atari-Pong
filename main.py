import pygame

#inicialización de pygame
pygame.init()

#dimensiones de la ventana
ancho = 800
alto = 500

#colores en formato RGB
Negro = (0,0,0)
Blanco = (255,255,255)

#creación de la ventana
pantalla = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption("Atari Pong")

#control de fotogramas
reloj = pygame.time.Clock()

# Creación de los objetos del juego
barra1 = pygame.Rect(20, 200, 15, 100)
barra2 = pygame.Rect(765, 200, 15, 100)
pelota = pygame.Rect(392, 242, 16, 16)

#velocidad de las barras
velocidad = 5

#velocidad de la pelota
velocidad_pelota_x = 4
velocidad_pelota_y = 4

#puntuación jugadores
puntos1 = 0
puntos2 = 0

#fuente del marcador
fuente = pygame.font.Font(None, 60)

ejecutando = True

# Bucle principal
while ejecutando:

    #Detectar eventos del usuario
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

    #detectar teclas
    teclas = pygame.key.get_pressed()

    #movimiento p1
    if teclas[pygame.K_w] and barra1.top > 0:
        barra1.y -= velocidad

    if teclas[pygame.K_s] and barra1.bottom < alto:
        barra1.y += velocidad

    #movimiento p2
    if teclas[pygame.K_UP] and barra2.top > 0:
        barra2.y -= velocidad

    if teclas[pygame.K_DOWN] and barra2.bottom < alto:
        barra2.y += velocidad

    pelota.x += velocidad_pelota_x
    pelota.y += velocidad_pelota_y

    if pelota.top <= 0 or pelota.bottom >= alto:
        velocidad_pelota_y *= -1

    if pelota.colliderect(barra1) and velocidad_pelota_x < 0:
        velocidad_pelota_x *= -1

    if pelota.colliderect(barra2) and velocidad_pelota_x > 0:
        velocidad_pelota_x *= -1

    #punto para p1
    if pelota.right > ancho:
        puntos1 += 1
        pelota.center = (ancho//2, alto//2)
        velocidad_pelota_x = 4

    #punto para p2
    if pelota.left < 0:
        puntos2 += 1
        pelota.center = (ancho//2, alto//2)
        velocidad_pelota_x = -4

    #Pintar el fondo
    pantalla.fill(Negro)
    #barras
    pygame.draw.rect(pantalla, Blanco, barra1)
    pygame.draw.rect(pantalla, Blanco, barra2)
    #pelota
    pygame.draw.ellipse(pantalla, Blanco, pelota)
    #dibujar cancha
    pygame.draw.line(pantalla, Blanco, (400,0), (400,500), 2)
    #puntuacion
    marcador1 = fuente.render(str(puntos1), True, Blanco)
    marcador2 = fuente.render(str(puntos2), True, Blanco)

    pantalla.blit(marcador1, (300, 30))
    pantalla.blit(marcador2, (470, 30))
    
    #Actualizar la pantalla
    pygame.display.flip()

    #limitar fps
    reloj.tick(60)

pygame.quit()

