import random #Nos va a importar TODA lalibrería
from random import choice #aqui solo elegimos una opción solamente,solo va a jalar choice
from time import sleep #estamos jalando de la librería time solo sleep
from os import system



#Lista delas categorías que debemos adivinar en el juego
categorias = ["Nombre","Fruta","Lugar","Animal"]
puntosTotales = 0
contadorRondas= 0


#1.- Elegir laletra para jugar
#2.-Mostrar categorás
#3.-Preguntar los valores de las categorías
#4.-Preguntar puntos
#5.-Sumar puntos a Totales
#6.-Preguntar si quiere seguir jugando




while True:
    contadorRondas += 1
    #Elegir una letra random del abecedario
    letra = choice("abcdefghjjkllmnopqrstuvwxyz")
    print(f"\n!Comienza la ronda {contadorRondas}, con laletra: {letra.upper()}!")
    print("Categorías: ", ",".join(categorias))

    print("Pensando ....")
    sleep(3)

    palabras = {} #Diccionario para almacenar las palabras que ingrese elusuario por
    for categoria in categorias:
        palabra = input(f"\nCon la letra {letra.upper()}, introduce {categoria}: ")
        palabras[categoria] = palabra

    print("\n--Tus entradas fueron-- ")
    for categoria, palabra in palabras.items():
        print(f"{categoria} --> {palabra.capitalize()}")
  
    sleep(3)  
    print("\n--Ingresa tus puntos por categoría--")  
    puntosRonda = 0
    for categoria in categorias:
        puntosCategoria = input(f"Puntos obtenidos en {categoria}: ")
        if puntosCategoria == "" or puntosCategoria.isalpha():
           puntosCategoria = 0
    else:
        puntosRonda +=int (puntosCategoria)   

    print(f"\nPuntos Ronda: {puntosRonda}")
    puntosTotales += puntosRonda

    sleep(5)
    system("cls") #Limpia la terminal
  

    continuar = input ("\n¿Quieres seguir jugando? (s/n)")
    if continuar.lower() != "s":
        break

print("\nPuntos Totales: ", puntosTotales)
print("¡Adiós!")


    # AGREGAR FUNCIONALIDAD PARA QUE EL USUARIO SELECIONE CON UN MENÚ QUÉ
    # CATEGORÍA QUIERE IR LLENANDO, DE MANERA QUE SI SE LE OCURRE
    # PRIMERO EL ANIMAL, PUEDA LLEGAR PRIMERO ESA CATEGORÍA Y LUEGO EL RESTO
    # INDAGA SOBRE LA PALABRA RESERVADA CONTINUE QUE SIRVE EN ESTRUCTURAS
    # COMO IF, ELIF ELSE Y OTRAS
    # AGREGAR LA FUNCIONALIDAD DE IR ELIMNANDO LAS LETRAS QUE VAYAN SALIENDO
    # EN EL JUEGO PARA NO REPETIRLAS EN DIFERENTES RONDAS
