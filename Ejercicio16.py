contrasena_correcta = "1234"

contrasena = input("Ingrese la contraseña: ")

while contrasena != contrasena_correcta:
    print("Contraseña incorrecta, intenta de nuevo")
    contrasena = input("Ingrese la contraseña: ")

print("Acceso concedido")
