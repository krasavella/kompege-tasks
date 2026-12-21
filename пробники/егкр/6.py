from turtle import *
import tkinter
tracer(0)
screensize(2000*2000)
lt(90)
k = 20
for i in range(8):
    fd(16*k)
    rt(90)
    fd(21*k)
    rt(90)
up()
fd(8*k)
rt(90)
fd(8*k)
lt(90)
down()
for i in range(8):
    fd(53*k)
    rt(90)
    fd(71*k)
    rt(90)
up()
for x in range(-50,50):
    for y in range(-50,50):
        goto(x*k,y*k)
        dot(3,'red')
done()
