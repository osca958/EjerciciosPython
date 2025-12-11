'''Ejercicio 7 - Tabla de multiplicar¶

Escribe un programa que pida al usuario un número entero positivo y muestre la tabla de multiplicar de ese número.
'''

numero = int(input("Introduce un número entero positivo:\n"))
for i in range ( 0, numero +1):
    print(f"{numero} X {i} = {numero*i}")