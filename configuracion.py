
# Dimensiones de la ventana
ancho = 800
alto = 500

# Colores
Negro = (0, 0, 0)
Blanco = (255, 255, 255)
Gris = (70, 70, 70)

# Configuración general
fps = 60
velocidad = 5

# Configuración de la partida
modo = "multijugador"
dificultad = "intermedio"
limite_puntos = 5

# Opciones del usuario
sonido = True
idioma = "es"
invertir_controles = False


#diccionario de traducciones
traducciones = {
    "Jugar": "Play",
    "Opciones": "Options",
    "Salir": "Exit",
    "Modo de juego": "Game mode",
    "Un jugador": "Single player",
    "Dos jugadores": "Two players",
    "Volver": "Back",
    "Dificultad": "Difficulty",
    "Facil": "Easy",
    "Intermedio": "Medium",
    "Dificil": "Hard",
    "Limite de puntos": "Score limit",
    "5 puntos": "5 points",
    "10 puntos": "10 points",
    "Fin de la partida": "Game over",
    "Jugador 1": "Player 1",
    "Jugador 2": "Player 2",
    "CPU": "CPU",
    "Volver a jugar": "Play again",
    "Menu principal": "Main menu",
    "Sonido: Activado": "Sound: On",
    "Sonido: Desactivado": "Sound: Off",
    "Idioma: Español": "Language: Spanish",
    "Idioma: Ingles": "Language: English",
    "Invertir controles: Si": "Invert controls: Yes",
    "Invertir controles: No": "Invert controls: No",
    "ESC - Volver al menu": "ESC - Back to menu"
}

#funcion para traducir textos
def traducir(texto):

    if idioma == "en":
        return traducciones.get(texto, texto)

    return texto
