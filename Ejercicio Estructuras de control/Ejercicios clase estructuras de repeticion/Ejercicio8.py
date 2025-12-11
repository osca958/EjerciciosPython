'''Ejercicio 11 - Media de notas¶

Escribe un programa que pida al usuario cuantas evaluaciones hay que cualificar. Seguidamente se recibirán ese número de series de notas
(números decimales entre 0 y 10) y calcule la media de esas notas. El programa debe seguir pidiendo notas hasta que el usuario ingrese un -1.
Al final, imprime la media.'''


evalucaciones = int(input("¿Cuántas evaluaciones hay?\n"))

for i in range (evalucaciones):
    nota = float(input(f"Introduce la nota de la evaluación {i+1}:\n"))
    contador_notas = 0
    suma_notas = 0
    while nota != -1:
        contador_notas +=1
        suma_notas += nota
        nota = float(input("Introduce la nota:\n"))
    if contador_notas > 0:
        print(f"La media de las notas es {suma_notas / contador_notas}")
    else:
        print("No se han introducido notas validas.")


