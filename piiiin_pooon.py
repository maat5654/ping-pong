from pygame import *
w, h = 700, 500
window = display.set_mode((w, h))
game = True
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
    display.update()
    time.delay(50)

