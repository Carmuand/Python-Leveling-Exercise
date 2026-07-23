numero_secreto = 7

intento = int(input("Adivina el número: "))

while intento != numero_secreto:
    print("Incorrecto, intenta de nuevo")
    intento = int(input("Adivina el número: "))

print("¡Correcto! Adivinaste el número")
