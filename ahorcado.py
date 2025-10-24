import random

# Proponemos un conjunto de palabras 
palabras = ["platano", "fresa", "naranja", "piña", "jicama", "sandia","melon"]

# Importamos random y usamos random.choice para selecciona una palabra aleatoria de la lista del conjunto
palabra_secreta = random.choice(palabras)

# Aahora se convierte la palabra secreta en una lista de guiones bajos
# En Python, la función len() sirve para obtener la longitud (es decir, cuántos elementos tiene) de un objeto
progreso = ["_"] * len(palabra_secreta)

# Determinar el número de vidas del jugador
vidas = 3

# Lista para guardar letras proporcionada por el jugador ya intentadas
letras_intentadas = []

print("¡Bienvenido al juego del Ahorcado!")
print("Adivina la palabra secreta")
print("Tienes 3 vidas.\n")

# Usamos comando while como Bucle principal del juego, join loque hace es juntar en una frase los elementos del conjunto progreso
while vidas > 0 and "_" in progreso:
    print("Palabra: ", " ".join(progreso))
    print("Vidas restantes:", vidas)
    print("Letras intentadas:", ", ".join(letras_intentadas))
    
    letra = input("\nIngresa una letra: ").lower()
    
    # Ahora se hace la validación de entrada de laletra y si no esta en la palabra restará una vida
    # el método .isalpha() se usa para verificar si una cadena contiene únicamente letras del alfabeto 
    # (sin números, espacios ni símbolos).
    if not letra.isalpha() or len(letra) != 1:
        print("Ingresa solo una letra válida.\n")
        continue
    
    if letra in letras_intentadas:
        print("Ya intentaste esa letra.\n")
        continue

    letras_intentadas.append(letra)
    
    # Verificar si la letra está en la palabra
    if letra in palabra_secreta:
        print("¡Bien hecho! La letra está en la palabra.\n")
        # Reemplazar los guiones bajos por la letra correcta
        for i in range(len(palabra_secreta)):
            if palabra_secreta[i] == letra:
                progreso[i] = letra
    else:
        vidas -= 1
        print("Letra incorrecta. Pierdes una vida.\n")

# Resultado final
if "_" not in progreso:
    print("¡Felicidades! Has adivinado la palabra:", palabra_secreta)
else:
    print("Te has quedado sin vidas. La palabra era:", palabra_secreta)
