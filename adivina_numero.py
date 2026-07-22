import random
secreto=random.randint(1, 100)
contador=0
while True:

    intento=int(input("Adivina el número (1-100): "))

    if intento < secreto:
        print("Demasiado bajo. Intenta de nuevo.")
        contador += 1
    elif intento > secreto:
        print("Demasiado alto. Intenta de nuevo.")
        contador += 1
    else:
        contador += 1
        print("¡Felicidades! Adivinaste el número secreto:", secreto)
        break
print("Fin del juego. El número secreto era:", secreto, "y fue adivinado después de ", contador, "intentos.")
