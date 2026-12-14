#Solicicitar 5 numeros y determinar cual es mayor sin usar max()
numeros = []
for i in range (5):
    try:
        n = int(input(f"Ingresa el numero {i + 1}: "))
        numeros.append(n)
        if n == 0:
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
        print("Valor invalido, se usara 0")
        numeros.append(0)