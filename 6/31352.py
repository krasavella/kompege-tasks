from turtle import *
import tkinter as tk
screensize(3000,3000)
tracer(0)
left(90)
k = 20
for i in range(5):
    fd(33*k)
    right(135)
    fd(33*k)
    right(45)
up()

for x in range(-50,50):
    for y in range(-50,50):
        goto(x*k,y*k)
        dot(3,'red')
done()

# Ответ: 770 (целая часть площади).
