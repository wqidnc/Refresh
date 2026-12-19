#Dada una lista de numeros crear una lista sin elementos duplicados
import sys
numeros = []
def fun(n):
    sin_duplicados = list(set(numeros))
    return sin_duplicados
while True:
    try:
        n = int(input(f"Ingresa un numero o -1 para terminar: "))
        numeros.append(n)
        if n < 0:
            print("Sin duplicados: ",fun(numeros))
            break
    except ValueError:
        print("Ingresa un valor valido")

