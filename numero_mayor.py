#Solicicitar 5 numeros y determinar cual es mayor sin usar max()
numeros = []
while True:
    try:
        n = int(input("Ingresa un numero o 000 para sair: "))
        numeros.append(n)
        if n == "000":
            print("Saliendo del programa...")
            break
        elif n == -0:
            numeros.clear()
        mayor = numeros[0]
        for n in numeros [1:]:
            if n > mayor:
                mayor = n
        print("El numero mayor es:", mayor)
        print(numeros)
    except ValueError:
        print("Ingresa un valor numerico")