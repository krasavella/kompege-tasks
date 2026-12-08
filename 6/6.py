from turtle import *
import tkinter as tk

tracer(0)
left(90)
k = 20
screensize(3000,3000)

for i in range(2):
    down()
    for d in range(2):
        fd(8*k)
        right(90)
        fd(8*k)
        right(90)
    up()
    fd(6*k)
    right(90)
    fd(6*k)
    left(90)
right(180)
fd(4*k)
down()
for i in range(4):
    fd(8*k)
    right(270)

up()
for x in range(-50,50):
    for y in range(-50,50):
        goto(x*k,y*k)
        dot(3, 'red')

done()

# Ответ: 80 (длина границы объединения).
