'''Ejercicio 10 - Akinator numérico¶

Escribe un programa que escoja un número aleatorio entre 1 y 100 y le pida al usuario que adivine el número.
El programa debe dar pistas al usuario si el número es mayor o menor que el número elegido.
El programa debe seguir pidiendo números hasta que el usuario adivine el número correcto.'''

import random

random = random.randint(1,100)
numero = int(input("Introduce el número que creas que es: \n"))
while random != numero:
    if random < numero:
        print("El número es más pequeño.")
    else:
        print("El número es más grande")
    numero = int(input("Introduce otro número maquina: \n"))

print(f"Bien hecho, has adivinado el número, era: {random}")
