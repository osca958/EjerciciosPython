'''Ejercicio 6¶

Escribe un programa que pida al usuario un número entero e imprima:

    Su doble
    Su triple
    Su mitad
    Su cuadrado
    Su raíz cuadrada
'''

numero = int(input("Introduce un número:\n"))

print(f"El doble de {numero} es {numero*2}")
print(f"El triple de {numero} es {numero*3}")
print(f"La mitad de {numero} s {numero/2}")
print(f"El cuadrado de {numero} es {numero**2}")
print(f"La raíz cuadrada de {numero} es {numero**0.5}")