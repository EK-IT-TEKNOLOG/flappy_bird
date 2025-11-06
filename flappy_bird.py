import os
import random
import time
from machine import Pin
import time
from gpio_lcd import GpioLcd
#from sprites import *
from hw import *

print("LCD 20x4 write test. Adjust contrast if necessary")

# Create the LCD object
lcd = GpioLcd(rs_pin=Pin(27), enable_pin=Pin(25),
              d4_pin=Pin(33), d5_pin=Pin(32), d6_pin=Pin(21), d7_pin=Pin(22),
              num_lines=4, num_columns=20)
#lcd.custom_char(0, bird)
pb1 = Pin(4, Pin.IN)                 # External pull-up and debounce

SCREEN=[[' ']*20]*4
PLAYERPOS=1
PLAYERCHAR='P'
T=0

def print_screen(showplayer = True):
    lcd.clear()
    if showplayer:
        SCREEN[PLAYERPOS][0] = PLAYERCHAR
    for line in SCREEN:
        lcd.putstr(''.join(line))

def generate_line_on_screen():
    return random.randint(0,3)

def update_screen():
    #move screen one to the left
    #if the three last chars in line 1 is empty then generate new pipe
    for i in range(4):
        SCREEN[i] = SCREEN[i][1:]
    a=-1
    if SCREEN[0][16:] == [' ',' ',' '] and SCREEN[1][16:] == [' ',' ',' ']:
        a = generate_line_on_screen()
        for j in range(4):
            SCREEN[j].append(' ' if j == a else '#')
    else:
        for j in range(4):
            SCREEN[j].append(' ')

def update_player_pos_from_key():
    global T, PLAYERPOS
    PLAYERPOS -= 1
    if PLAYERPOS < 0:
        PLAYERPOS = 0
    T=0

def update_player_pos():
    global T, PLAYERPOS
    if T == 1:
        PLAYERPOS+=1
        if PLAYERPOS > 3:
            PLAYERPOS = 3
        T=0
    else:
        T+=1

def handle_interrupt(pin):
    update_player_pos_from_key()
           
pb1.irq(trigger=Pin.IRQ_RISING, handler=handle_interrupt)

def show_gameover(score):
    global SCREEN
    SCREEN=[[' ']*20]*4
    SCREEN[1] = '***** You lost *****'
    SCREEN[2] = f'Score: {score}'
    print_screen(False)

def gameloop():
    score = 0
    for i in range(100):
        update_player_pos()
        update_screen()
        if SCREEN[PLAYERPOS][0] == '#':
            print('YOU LOST')
            print('SCORE',score)
            show_gameover(score)
            break
        print_screen()
        time.sleep(.5)
        score += 1

gameloop()
