import pygame

pygame.init()

CELLSIZE = 12
CHUNKSIZE = 8
SCREENW, SCREENH = 900, 600
FPSPLAY = 10

screen = pygame.display.set_mode((SCREENW, SCREENH))
pygame.display.set_caption("Juego de la Vida")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 22)

COLORBG = (20, 20, 20)
COLORGRID = (40, 40, 40)
COLORALIVE = (80, 200, 150)

alivecells = set()
activechunks = set()

camerax, cameray = 0, 0
runningsim = False
generation = 0


def celltochunk(x, y):
    return x // CHUNKSIZE, y // CHUNKSIZE


def activatechunkandneighbors(cx, cy):
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            activechunks.add((cx + dx, cy + dy))


def markactivechunksfromalive():
    activechunks.clear()
    for (x, y) in alivecells:
        cx, cy = celltochunk(x, y)
        activatechunkandneighbors(cx, cy)


def countneighbors(x, y):
    count = 0
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if dx == 0 and dy == 0:
                continue
            if (x + dx, y + dy) in alivecells:
                count += 1
    return count


def computenextgeneration():
    global alivecells, generation

    candidates = set()
    for (cx, cy) in activechunks:
        basex, basey = cx * CHUNKSIZE, cy * CHUNKSIZE
        for x in range(basex - 1, basex + CHUNKSIZE + 1):
            for y in range(basey - 1, basey + CHUNKSIZE + 1):
                candidates.add((x, y))

    nextalive = set()
    for (x, y) in candidates:
        n = countneighbors(x, y)
        isalive = (x, y) in alivecells
        if isalive and n in (2, 3):
            nextalive.add((x, y))
        elif not isalive and n == 3:
            nextalive.add((x, y))

    alivecells = nextalive
    generation += 1
    markactivechunksfromalive()


def draw():
    screen.fill(COLORBG)

    colsvisible = SCREENW // CELLSIZE
    rowsvisible = SCREENH // CELLSIZE

    for i in range(colsvisible + 1):
        px = i * CELLSIZE
        pygame.draw.line(screen, COLORGRID, (px, 0), (px, SCREENH))
    for j in range(rowsvisible + 1):
        py = j * CELLSIZE
        pygame.draw.line(screen, COLORGRID, (0, py), (SCREENW, py))

    for (x, y) in alivecells:
        screenx = (x - camerax) * CELLSIZE
        screeny = (y - cameray) * CELLSIZE
        if -CELLSIZE <= screenx <= SCREENW and -CELLSIZE <= screeny <= SCREENH:
            rect = pygame.Rect(screenx, screeny, CELLSIZE, CELLSIZE)
            pygame.draw.rect(screen, COLORALIVE, rect)

    pygame.display.flip()


def togglecellatmouse(pos):
    mx, my = pos
    x = mx // CELLSIZE + camerax
    y = my // CELLSIZE + cameray
    if (x, y) in alivecells:
        alivecells.remove((x, y))
    else:
        alivecells.add((x, y))
    markactivechunksfromalive()


laststeptime = 0
stepinterval = 1000 // FPSPLAY

run = True
while run:
    clock.tick(60)
    now = pygame.time.get_ticks()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            togglecellatmouse(event.pos)

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                runningsim = not runningsim
            elif event.key == pygame.K_c:
                alivecells.clear()
                activechunks.clear()
                generation = 0
            elif event.key == pygame.K_RIGHT:
                camerax += 5
            elif event.key == pygame.K_LEFT:
                camerax -= 5
            elif event.key == pygame.K_DOWN:
                cameray += 5
            elif event.key == pygame.K_UP:
                cameray -= 5

    if runningsim and now - laststeptime >= stepinterval:
        computenextgeneration()
        laststeptime = now

    draw()

pygame.quit()