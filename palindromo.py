#Pedir una palabra y determinar si es un palindromo o no
        
while True:
        y = input("Ingresa una palabra:").lower()
        if y == y[::-1]: #[::-1] sirve para poner una palabra al revez o en general cualquier input
            print("Es un Palíndromo\n")
        else:
            print("No es un Palíndromo\n")

