import pygame as pg
from pygame import *
import pyautogui
pg.init()

screen = pg.display.set_mode((1280, 540))
icon = pg.image.load("splot.ico")
clock = pg.time.Clock()
running = True
drawPos = []
currentColor = "green"
size = 3

textFont = pg.font.SysFont("Calibri", 20)
pg.display.set_caption("Splot")
pg.display.set_icon(icon)

print("G for green. R for red. B for blue. P for purple. W for white. Y for yellow. O for orange. Up and Down arrows to change brush size. Middle Mouse Button to clear.")

def checkKeys():
    global currentColor
    global size
    keys = pg.key.get_pressed()
    if keys[pg.K_g]:
        currentColor = "green"
    elif keys[pg.K_r]:
        currentColor = "red"
    elif keys[pg.K_b]:
        currentColor = "blue"
    elif keys[pg.K_p]:
        currentColor = "purple"
    elif keys[pg.K_w]:
        currentColor = "white"
    elif keys[pg.K_y]:
        currentColor = "yellow"
    elif keys[pg.K_o]:
        currentColor = "orange"
    elif keys[pg.K_UP]:
        size += 1
    elif keys[pg.K_DOWN]:
        if size >= 2:
            size -= 1
def checkMouse():
    global drawPos
    if pg.mouse.get_pressed()[0]:
        if pg.mouse.get_pos() not in drawPos:
            drawPos.append([pg.mouse.get_pos(), currentColor, size])
    if pg.mouse.get_pressed()[1]:
        drawPos = []
def draw():
    for i in drawPos:
        pg.draw.circle(screen, i[1], i[0], i[2])
    pg.draw.circle(screen, "gray", pg.mouse.get_pos(), size, 2)
    colorSurface = textFont.render(currentColor, False, (255, 255, 255))
    screen.blit(colorSurface, (pg.mouse.get_pos()[0] - (colorSurface.get_width()/2), pg.mouse.get_pos()[1] - (size+20)))
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    screen.fill("black")
    draw()
    checkMouse()
    checkKeys()
    pg.display.flip()

    clock.tick(60)

pg.quit()