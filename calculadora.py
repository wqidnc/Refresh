#Crear una calculadora que permita hacer lo basico
def Menu():
    while True:
        try:
            opcion = int(input("""
1.- Suma
2.- Resta
3.- Multiplicacion
4.- Division
0.- Salir

Ingresa la opcion que desees: """))
            if opcion == 0:
                break
                exit()
            elif opcion == 1:
                print("Suma")
                x,y = float(input("Numero 1: ")), float(input("Numero 2: "))
                print(f"El resultado es {suma(x,y)}")
            elif opcion == 2:
                print("Resta")
                x,y = float(input("Numero 1: ")), float(input("Numero 2: "))
                print(f"El resultado es {resta(x,y)}")
            elif opcion == 3:
                x,y = float(input("Numero 1: ")), float(input("Numero 2: "))
                print(f"El resultado es {multiplicacion(x,y)}")
            elif opcion == 4:
                x,y = float(input("Numero 1: ")), float(input("Numero 2: "))
                print(f"El resultado es {division(x,y)}")
            elif opcion < 0  or opcion > 4:
                print("Opcion fuera de rango")
        except ValueError:
            print("Ingresa una opcion del menu")

def suma (x,y):
    return x + y

def resta(x,y):
    return x - y

def multiplicacion(x,y):
    return x * y

def division(x,y):
    try:
        return x / y
    except ZeroDivisionError:
        print("No se puede dividir por cero")
        return None
Menu()
