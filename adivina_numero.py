#Generar un numero aleatorio entre el 1 y 100, el usuario debera de adivinarlo señalando si su respuesta es mayor o es menor al numero
import random as r, time as t
numero_aleatorio = r.randint(1,100)
while True:
    try:
        numero_usuario = int(input("Ingresa un numero: "))
        if numero_usuario < 0 or numero_usuario > 100:
            print("Numero fuera de rango")
        elif numero_usuario < numero_aleatorio:
            print(f"El numero secreto es mayor que {numero_usuario}")
        elif numero_usuario > numero_aleatorio:
            print(f"El numero secreto es menor a {numero_usuario}")
        elif numero_usuario == numero_aleatorio:
            t.sleep(2)
            print("Has acertado!")
            print(f"El numero secreto era {numero_aleatorio}")
        else:
            print("Error")
    except ValueError:
        print("Ingresa un valor numerico!")