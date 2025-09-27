import turtle
import math


def rajzolj_csillagot_SzM(pen, hossz, fordulat):
    pen.penup()

    oldal_szam = 5
    start_x = -hossz * math.cos(math.radians(180 / oldal_szam)) / 2
    start_y = hossz * math.sin(math.radians(180 / oldal_szam)) / 2

    pen.goto(start_x, start_y)
    pen.pendown()

    for _ in range(oldal_szam):
        pen.forward(hossz)
        pen.right(fordulat)


def allitsd_tollat_be(pen, szin="blue", vastagsag=3, sebesseg=0):
    pen.color(szin)
    pen.pensize(vastagsag)
    pen.speed(sebesseg)