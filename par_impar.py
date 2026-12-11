#Crear un programa que diga si el numero es par, impar, si es negativo o cero
while True:
    try:
        n = int(input("Introduce el numero que desees: "))
        if n == 0:
            print("El numero es cero! \n")
        elif n < 0:
            print("El numero es negativo \n")
        elif n % 2 == 0:
            print(f"El numero {n} es par \n")
        else:
            print(f"El numero {n} es impar \n")
        
    except ValueError:
        print("Introduce un valor numerico! \n")