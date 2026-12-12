#Pedir un numero y mostrar su tabla del 1 al 10
import time as t
while True:
    try:
        num=int(input("Ingresa un numero: "))
        for i in range(1,11):
            t.sleep(0.2)
            print("%d x %d = %d" % (num,i,num * i))
    except ValueError:
        print("Ingresa un valor numerico")