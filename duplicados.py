#Dada una lista de numeros crear una lista sin elementos duplicados
numeros = [1, 2, 6, 1, 3, 2, 4, 5, 1, 6 ,4 , 2 , 9 , 8 ,7 ,4 ,2 , 1,3 ,4 , 5, 6,7]
sin_duplicar = list(set(numeros)) #lo que aca hace set es convertir la lista en un conjunto de elementos unicos
print(sin_duplicar)

