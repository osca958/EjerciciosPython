'''Ejercicio 10¶

Escribe un programa que, dados dos números enteros, imprima su división decimal, si división entera y su resto.
El segundo número no puede ser cero.'''

num1 = float(input("Introduce un número: \n"))
num2 = float(input("Introduce un número: \n"))


print(f"La division decimal es igual a {num1/num2}")
print(f"La division entera es igual a {num1//num2}")
print(f"El resto es igual a {num1%num2}")