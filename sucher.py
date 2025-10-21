import keyboard
import math

def ist_primzahl(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    sqrt_n = int(math.sqrt(n)) + 1
    for i in range(3, sqrt_n, 2):
        if n % i == 0:
            return False
    return True

n = 2
while True:
    if keyboard.is_pressed('esc'):
        print("ESC gedrückt! Programm beendet.")
        break
    if ist_primzahl(n):
        print(n)
    n += 1
