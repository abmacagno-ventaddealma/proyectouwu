import pygame
import random
import sys
import time

pygame.init()

# --- CONFIGURACIÓN DE PANTALLA ---
# Cambiar la configuración de la pantalla para que sea en modo ventana estándar
ANCHO, ALTO = 800, 600
ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("🌱 Plantamanía - Cuida el planeta 🌍")

# --- COLORES ---
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)

# --- FUENTES ---
fuente_titulo = pygame.font.SysFont("impact", 90)
fuente_texto = pygame.font.SysFont("georgia", 36)

# --- IMÁGENES ---
fondo_inicio = pygame.image.load("fondo_entrada.png")
fondo_inicio = pygame.transform.scale(fondo_inicio, (ANCHO, ALTO))

fondo_gameover = pygame.image.load("game_over.png")
fondo_gameover = pygame.transform.scale(fondo_gameover, (ANCHO, ALTO))

fondo_juego = pygame.image.load("fondo.jpg")
fondo_juego = pygame.transform.scale(fondo_juego, (ANCHO, ALTO))

# Ajustar el tamaño del personaje para hacerlo un poco más grande
jugador_derecha = pygame.transform.scale(pygame.image.load("adelante.png"), (48, 48))
jugador_derecha_caminar = pygame.transform.scale(pygame.image.load("adelante_caminar.png"), (48, 48))
jugador_izquierda = pygame.transform.scale(pygame.image.load("atras.png"), (48, 48))
jugador_izquierda_caminar = pygame.transform.scale(pygame.image.load("atras_caminar.png"), (48, 48))

basura_imgs = [pygame.image.load(f"basura{i}.png") for i in range(1, 5)]
for i in range(len(basura_imgs)):
    basura_imgs[i] = pygame.transform.scale(basura_imgs[i], (32, 32))

enemigo_img = pygame.image.load("enemigo.png")
enemigo_img = pygame.transform.scale(enemigo_img, (64, 64))

# Variable global para almacenar el récord de puntos
record_puntos = 0

# Variable global para el nivel
nivel = 1

# --- FUNCIONES ---
def pantalla_opciones():
    while True:
        ventana.fill(NEGRO)
        texto_titulo = fuente_titulo.render("Opciones", True, BLANCO)
        texto_volver = fuente_texto.render("Presiona ESC para volver", True, BLANCO)
        ventana.blit(texto_titulo, (ANCHO // 2 - texto_titulo.get_width() // 2, 100))
        ventana.blit(texto_volver, (ANCHO // 2 - texto_volver.get_width() // 2, 300))
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return

def pantalla_inicio():
    while True:
        ventana.blit(fondo_inicio, (0, 0))
        texto_titulo = fuente_titulo.render("Plantamanía", True, NEGRO)
        texto_start = fuente_texto.render("Presiona ENTER para empezar", True, BLANCO)
        texto_opciones = fuente_texto.render("Presiona O para opciones", True, BLANCO)
        texto_salir = fuente_texto.render("Presiona ESC para salir", True, BLANCO)
        ventana.blit(texto_titulo, (ANCHO // 2 - 200, ALTO // 2 - 100))
        ventana.blit(texto_start, (ANCHO // 2 - 200, ALTO // 2 + 50))
        ventana.blit(texto_opciones, (ANCHO // 2 - 200, ALTO // 2 + 100))
        ventana.blit(texto_salir, (ANCHO // 2 - 200, ALTO // 2 + 150))
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return
                if event.key == pygame.K_o:
                    pantalla_opciones()
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

def pantalla_gameover(puntos):
    global record_puntos
    # Actualizar el récord si los puntos actuales son mayores
    if puntos > record_puntos:
        record_puntos = puntos

    while True:
        ventana.blit(fondo_gameover, (0, 0))
        # Mostrar el récord de puntos en la parte superior central
        texto_record = fuente_texto.render(f"Récord: {record_puntos} puntos", True, BLANCO)
        ventana.blit(texto_record, (ANCHO // 2 - texto_record.get_width() // 2, 50))

        texto_reintentar = fuente_texto.render("Presiona ENTER para reintentar", True, BLANCO)
        ventana.blit(texto_reintentar, (ANCHO // 2 - 200, ALTO - 100))
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                pantalla_inicio()
                juego()

def juego():
    global nivel
    # Ajustar la posición inicial del personaje para que no esté fuera de la pantalla
    x_jugador, y_jugador = 400, 450
    velocidad_jugador = 5
    direccion = "derecha"
    paso_contador = 0

    x_enemigo, y_enemigo = 0, 450  # Cambiar la altura inicial del enemigo
    velocidad_enemigo = 3

    basuras = []
    # Ajustar la posición de las basuras y el enemigo para que estén a la misma altura que el personaje
    for _ in range(6):
        basura_rect = pygame.Rect(random.randint(50, 750), 450, 32, 32)  # Cambiar la altura de las basuras
        tipo = random.choice(basura_imgs)
        basuras.append({"rect": basura_rect, "img": tipo})

    puntos = 0
    tiempo_inicio = time.time()
    # Cambiar el tiempo límite para pasar el nivel a 10 segundos
    TIEMPO_LIMITE = 10

    reloj = pygame.time.Clock()

    # Agregar variables para el salto
    en_suelo = True
    vel_y = 0
    gravedad = 0.5

    # Modificar el bucle principal para incluir el salto y la animación alternada
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        teclas = pygame.key.get_pressed()
        moviendo = False

        # Movimiento horizontal
        if teclas[pygame.K_LEFT]:
            x_jugador -= velocidad_jugador
            direccion = "izquierda"
            moviendo = True
        elif teclas[pygame.K_RIGHT]:
            x_jugador += velocidad_jugador
            direccion = "derecha"
            moviendo = True

        # Salto
        if teclas[pygame.K_SPACE] and en_suelo:
            vel_y = -10
            en_suelo = False

        # Aplicar gravedad
        y_jugador += vel_y
        vel_y += gravedad
        if y_jugador >= 450:  # Asegurar que el personaje no caiga por debajo del suelo
            y_jugador = 450
            vel_y = 0
            en_suelo = True

        x_jugador = max(0, min(x_jugador, ANCHO - 32))

        rect_jugador = pygame.Rect(x_jugador, y_jugador, 64, 64)
        for basura in basuras[:]:
            if rect_jugador.colliderect(basura["rect"]):
                basuras.remove(basura)
                puntos += 1

        x_enemigo += velocidad_enemigo
        if x_enemigo > ANCHO or x_enemigo < 0:
            velocidad_enemigo *= -1

        # Reducir la hitbox del enemigo para que sea más justa
        rect_enemigo = pygame.Rect(x_enemigo + 10, y_enemigo + 10, 44, 44)  # Ajustar tamaño y posición
        if rect_jugador.colliderect(rect_enemigo):
            pantalla_gameover(puntos)
            return

        # Asegurar que las basuras reaparezcan a la misma altura que el personaje después del nivel 1
        if not basuras:
            for _ in range(6):
                basura_rect = pygame.Rect(random.randint(50, 750), 450, 32, 32)  # Mantener la altura de las basuras
                tipo = random.choice(basura_imgs)
                basuras.append({"rect": basura_rect, "img": tipo})
            tiempo_inicio = time.time()
            velocidad_enemigo *= 1.1
            nivel += 1  # Incrementar el nivel

        ventana.blit(fondo_juego, (0, 0))

        for basura in basuras:
            ventana.blit(basura["img"], (basura["rect"].x, basura["rect"].y))

        paso_contador += 1
        if direccion == "derecha":
            jugador_img = jugador_derecha_caminar if moviendo and (paso_contador // 10) % 2 == 0 else jugador_derecha
        else:
            jugador_img = jugador_izquierda_caminar if moviendo and (paso_contador // 10) % 2 == 0 else jugador_izquierda

        ventana.blit(jugador_img, (x_jugador, y_jugador))
        ventana.blit(enemigo_img, (x_enemigo, y_enemigo))

        tiempo_restante = TIEMPO_LIMITE - int(time.time() - tiempo_inicio)
        if tiempo_restante <= 0:
            pantalla_gameover(puntos)
            return

        texto_puntos = fuente_texto.render(f"Puntos: {puntos}", True, BLANCO)
        # Ajustar la posición del texto del tiempo para que esté más a la izquierda
        texto_tiempo = fuente_texto.render(f"Tiempo: {tiempo_restante}", True, BLANCO)
        ventana.blit(texto_tiempo, (500, 10))  # Cambiar la posición X para que entre en la pantalla
        ventana.blit(texto_puntos, (10, 10))

        # Dibujar el nivel en la pantalla
        texto_nivel = fuente_texto.render(f"Nivel: {nivel}", True, BLANCO)
        ventana.blit(texto_nivel, (ANCHO // 2 - texto_nivel.get_width() // 2, 10))

        pygame.display.flip()
        reloj.tick(60)

# --- PROGRAMA PRINCIPAL ---
pantalla_inicio()
juego()
