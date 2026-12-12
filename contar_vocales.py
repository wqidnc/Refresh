#Solicitar una palabra y contar cuantas vocales tiene (a,e,i,o,u)
def salida(palabra):
    return sum(1 for vocales in palabra.lower() if vocales in "aeiou")

while True:
    palabra=input("Ingresa una palabra: ")
    if palabra == "0":
        print("Saliendo...")
        break
    print(f"la palabra tiene {salida(palabra)} vocales")

