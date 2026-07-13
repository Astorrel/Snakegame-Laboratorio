import sys
import random
import pygame
 
 
TAMANOCELDA = 20
COLORFONDO = (20, 20, 20)
COLORPARED = (90, 90, 90)
COLORCOMIDA = (220, 60, 60)
COLORCABEZA = (255, 255, 255)
COLORCUERPO = (80, 200, 120)
COLORTEXTO = (255, 255, 255)
 
 
mapa1 = [
    "########################################",
    "#                                      #",
    "#                                      #",
    "#                                      #",
    "#                                      #",
    "#                                      #",
    "#                                      #",
    "#                                      #",
    "#                                      #",
    "#                                      #",
    "#                                      #",
    "#                                      #",
    "#                                      #",
    "#                                      #",
    "#                                      #",
    "#                                      #",
    "########################################",
]
 
mapa2 = [
    "########################################",
    "#                                      #",
    "#                                      #",
    "#         ######            ######     #",
    "#                                      #",
    "#                                      #",
    "#      ##########      #########       #",
    "#                                      #",
    "#                                      #",
    "#                                      #",
    "#      #########       #########       #",
    "#                                      #",
    "#                                      #",
    "#         ######            ######     #",
    "#                                      #",
    "#                                      #",
    "########################################",
]
 
MAPAS = [mapa1, mapa2]
 
ANCHOVENTANA = len(mapa1[0]) * TAMANOCELDA
ALTOVENTANA = len(mapa1) * TAMANOCELDA + 40
 
 
pygame.init()
ventana = pygame.display.set_mode((ANCHOVENTANA, ALTOVENTANA))
pygame.display.set_caption("Snake")
reloj = pygame.time.Clock()
fuente = pygame.font.SysFont(None, 28)
fuentegrande = pygame.font.SysFont(None, 48)
 
 
def dibujarmapa(mapa):
    for fila in range(len(mapa)):
        for columna in range(len(mapa[fila])):
            if mapa[fila][columna] == "#":
                rectangulo = pygame.Rect(
                    columna * TAMANOCELDA,
                    fila * TAMANOCELDA + 40,
                    TAMANOCELDA,
                    TAMANOCELDA,
                )
                pygame.draw.rect(ventana, COLORPARED, rectangulo)
 
 
def dibujarserpiente(serpiente):
    for indice in range(len(serpiente)):
        fila, columna = serpiente[indice]
        rectangulo = pygame.Rect(
            columna * TAMANOCELDA,
            fila * TAMANOCELDA + 40,
            TAMANOCELDA,
            TAMANOCELDA,
        )
        if indice == 0:
            color = COLORCABEZA
        else:
            color = COLORCUERPO
        pygame.draw.rect(ventana, color, rectangulo)
 
 
def dibujarcomida(comida):
    fila, columna = comida
    rectangulo = pygame.Rect(
        columna * TAMANOCELDA,
        fila * TAMANOCELDA + 40,
        TAMANOCELDA,
        TAMANOCELDA,
    )
    pygame.draw.rect(ventana, COLORCOMIDA, rectangulo)
 
 
def dibujarpuntaje(puntaje):
    texto = fuente.render("Puntaje: " + str(puntaje), True, COLORTEXTO)
    ventana.blit(texto, (10, 8))
 
 
def generarcomida(mapa, serpiente):
    while True:
        fila = random.randint(1, len(mapa) - 2)
        columna = random.randint(1, len(mapa[0]) - 2)
 
        estaenpared = mapa[fila][columna] == "#"
        estaenserpiente = (fila, columna) in serpiente
 
        if not estaenpared and not estaenserpiente:
            return (fila, columna)
 
 
def jugar(mapa):
    serpiente = [(5, 10), (5, 9), (5, 8)]
    direccion = "DERECHA"
    comida = generarcomida(mapa, serpiente)
    puntaje = 0
 
    intervalomovimiento = 150
    tiempoacumulado = 0
 
    while True:
        milisegundospasados = reloj.tick(60)
        tiempoacumulado += milisegundospasados
 
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
 
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    return puntaje
                elif evento.key in (pygame.K_UP, pygame.K_w) and direccion != "ABAJO":
                    direccion = "ARRIBA"
                elif evento.key in (pygame.K_DOWN, pygame.K_s) and direccion != "ARRIBA":
                    direccion = "ABAJO"
                elif evento.key in (pygame.K_LEFT, pygame.K_a) and direccion != "DERECHA":
                    direccion = "IZQUIERDA"
                elif evento.key in (pygame.K_RIGHT, pygame.K_d) and direccion != "IZQUIERDA":
                    direccion = "DERECHA"
 
        if tiempoacumulado >= intervalomovimiento:
            tiempoacumulado = 0
 
            cabezafila, cabezacolumna = serpiente[0]
 
            if direccion == "ARRIBA":
                nuevacabeza = (cabezafila - 1, cabezacolumna)
            elif direccion == "ABAJO":
                nuevacabeza = (cabezafila + 1, cabezacolumna)
            elif direccion == "IZQUIERDA":
                nuevacabeza = (cabezafila, cabezacolumna - 1)
            else:
                nuevacabeza = (cabezafila, cabezacolumna + 1)
 
            nuevafila, nuevacolumna = nuevacabeza
            chocopared = mapa[nuevafila][nuevacolumna] == "#"
            chococuerpo = nuevacabeza in serpiente
 
            if chocopared or chococuerpo:
                return puntaje
 
            serpiente.insert(0, nuevacabeza)
 
            if nuevacabeza == comida:
                puntaje += 1
                comida = generarcomida(mapa, serpiente)
            else:
                serpiente.pop()
 
        ventana.fill(COLORFONDO)
        dibujarmapa(mapa)
        dibujarcomida(comida)
        dibujarserpiente(serpiente)
        dibujarpuntaje(puntaje)
        pygame.display.flip()
 
 
def mostrarmenu():
    pygame.event.clear()
 
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
 
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    return True
                elif evento.key == pygame.K_ESCAPE:
                    return False
 
        ventana.fill(COLORFONDO)
 
        titulo = fuentegrande.render("JUEGO DE LA SERPIENTE", True, COLORTEXTO)
        linea1 = fuente.render("Presiona ENTER para jugar", True, COLORTEXTO)
        linea2 = fuente.render("Presiona ESC para salir", True, COLORTEXTO)
 
        ventana.blit(titulo, (ANCHOVENTANA // 2 - titulo.get_width() // 2, 150))
        ventana.blit(linea1, (ANCHOVENTANA // 2 - linea1.get_width() // 2, 240))
        ventana.blit(linea2, (ANCHOVENTANA // 2 - linea2.get_width() // 2, 280))
 
        pygame.display.flip()
        reloj.tick(30)
 
 
def mostrargameover(puntaje):
    pygame.event.clear()
 
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
 
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    return True
                elif evento.key == pygame.K_ESCAPE:
                    return False
 
        ventana.fill(COLORFONDO)
 
        titulo = fuentegrande.render("GAME OVER", True, COLORTEXTO)
        textoPuntaje = fuente.render("Puntaje final: " + str(puntaje), True, COLORTEXTO)
        linea1 = fuente.render("Presiona ENTER para reintentar", True, COLORTEXTO)
        linea2 = fuente.render("Presiona ESC para salir", True, COLORTEXTO)
 
        ventana.blit(titulo, (ANCHOVENTANA // 2 - titulo.get_width() // 2, 130))
        ventana.blit(textoPuntaje, (ANCHOVENTANA // 2 - textoPuntaje.get_width() // 2, 200))
        ventana.blit(linea1, (ANCHOVENTANA // 2 - linea1.get_width() // 2, 260))
        ventana.blit(linea2, (ANCHOVENTANA // 2 - linea2.get_width() // 2, 300))
 
        pygame.display.flip()
        reloj.tick(30)
 
 
def main():
    while True:
        quierejugar = mostrarmenu()
        if not quierejugar:
            break
 
        mapa = random.choice(MAPAS)
        puntajefinal = jugar(mapa)
 
        quierereintentar = mostrargameover(puntajefinal)
        if not quierereintentar:
            break
 
    pygame.quit()
    sys.exit()
 
 
if __name__ == "__main__":
    main()
