#DEV 1 (INICIO)

# FUNCIÓN 1: MUESTRA EL TÍTULO DEL SIMULADOR Y PIDE EL NOMBRE.
# "def" CREA LA FUNCIÓN. "return" ENTREGA EL NOMBRE HACIA AFUERA.
def pedir_nombre():
    print("======================================")
    print("         SURVIVAL ON MARS 🚀         ")                        # TÍTULO DEL SIMULADOR.
    print("======================================")
    nombre = input("Ingrese el nombre de la Estacion Espacial: ")         # PEDIMOS EL NOMBRE.
    print("======================================")
    while nombre.strip() == "":                                           # VALIDAMOS QUE NO ESTÉ VACÍO.
        print("⚠ El nombre no puede estar vacío.")
        nombre = input("Ingresa el nombre de la Estacion Espacial: ")
        print("======================================")
    print("Bienvenido a la Estacion Espacial:", nombre)                   # SALUDO CON EL NOMBRE.
    print("======================================")
    return nombre                    # ENTREGAMOS EL NOMBRE HACIA AFUERA.
nombre = pedir_nombre()              # LLAMAMOS LA FUNCIÓN Y GUARDAMOS EL RESULTADO EN "nombre".


# FUNCIÓN 2: MUESTRA EL MENÚ DE DIFICULTAD Y PIDE UNA OPCIÓN VÁLIDA.
def pedir_dificultad():
    print("Seleccione nivel de dificultad:")                              # MOSTRAMOS EL MENÚ.
    print("\n1. Fácil     (recursos abundantes)")
    print("2. Medio     (recursos estándar)")
    print("3. Difícil   (recursos al límite)")
    dificultad = input("\nIngrese el número de la dificultad: ")          # PEDIMOS LA OPCIÓN.
    print("======================================")
    while dificultad.strip() == "" or dificultad not in ["1", "2", "3"]:  # VALIDAMOS QUE SEA 1, 2 O 3.
        print("⚠ Opción inválida. Escribe solo 1, 2 o 3 ")
        dificultad = input("\nIngrese el número de la dificultad: ")
        print("======================================")
    return dificultad                  # ENTREGAMOS LA DIFICULTAD HACIA AFUERA.
dificultad = pedir_dificultad()        # LLAMAMOS LA FUNCIÓN Y GUARDAMOS EL RESULTADO EN "dificultad".


# FUNCIÓN 3: ASIGNA LOS RECURSOS SEGÚN LA DIFICULTAD ELEGIDA.
# RECIBE "dificultad" COMO PARÁMETRO Y DEVUELVE 5 VALORES A LA VEZ.
def asignar_recursos(dificultad):      # "dificultad" ES EL DATO QUE RECIBE LA FUNCIÓN.
    if dificultad == "1":              # FÁCIL.
        oxigeno = 100
        baterias = 100
        repuestos = 50
        nivel = "Fácil"
        multiplicador = 1              # CAMBIE VARIABLE "mult" A "multiplicador" PARA MAYOR CLARIDAD.
    elif dificultad == "2":            # MEDIO.
        oxigeno = 80
        baterias = 80
        repuestos = 40
        nivel = "Normal"
        multiplicador = 1.2
    elif dificultad == "3":            # DIFÍCIL.
        oxigeno = 60
        baterias = 60
        repuestos = 30
        nivel = "Difícil"
        multiplicador = 1.6

    print("Has seleccionado la dificultad:", nivel)              # MOSTRAMOS LA DIFICULTAD SELECCIONADA.
    print("======================================")
    print("\nRecursos iniciales.")
    print("Oxígeno:", oxigeno)
    print("Baterías:", baterias)
    print("Repuestos:", repuestos)
    return oxigeno, baterias, repuestos, nivel, multiplicador    # DEVOLVEMOS LOS 5 VALORES A LA VEZ.

oxigeno, baterias, repuestos, nivel, multiplicador = asignar_recursos(dificultad)  # GUARDAMOS LOS 5 VALORES.


# FUNCIÓN 4: MUESTRA EL RESUMEN VISUAL DE INICIO.
# RECIBE TODOS LOS DATOS COMO PARÁMETROS, NO DEVUELVE NADA (SIN return).
def mostrar_resumen(nombre, dificultad, oxigeno, baterias, repuestos, multiplicador):
    tripulacion = 100                                            # SALUD INICIAL DE LA TRIPULACIÓN.
    niveles = {1: "Fácil", 2: "Medio", 3: "Difícil"}             # DICCIONARIO PARA MOSTRAR EL NOMBRE DE LA DIFICULTAD.
    print()
    print("==============================================")      # LÍNEA DECORATIVA DE APERTURA.
    print(f"  Bienvenido a Marte Nave {nombre}!")                # SALUDO CON EL NOMBRE DE LA ESTACIÓN.
    print(f"  Nivel seleccionado : {niveles[int(dificultad)]}")  # NOMBRE DE LA DIFICULTAD DESDE EL DICCIONARIO.
    print("==============================================")

    # RECURSOS SEGÚN DIFICULTAD.

    print(f"  Oxígeno inicial    : {oxigeno}%")                  # MUESTRA EL OXÍGENO ASIGNADO SEGÚN LA DIFICULTAD.
    print(f"  Baterías iniciales : {baterias}%")                 # ""
    print(f"  Repuestos iniciales: {repuestos} Unds")            # ""
    print(f"  Multiplicador      : x{multiplicador}")            # EL DEV 4 USARÁ ESTE VALOR PARA EL CONSUMO DIARIO.
    print("----------------------------------------------")      # LÍNEA DECORATIVA QUE SEPARA RECURSOS DE TRIPULACIÓN.
    print("  TRIPULACION:")                                      # ENCABEZADO DE LA SECCIÓN DE TRIPULACIÓN.
    print(f"  Salud de la tripulación    | {tripulacion}%")      # SALUD INICIAL DE LA TRIPULACIÓN.
    print("==============================================")
    print()                                                      # LÍNEA EN BLANCO PARA DAR ESPACIO VISUAL.
    print("\nLa misión comienza. ¡Buena suerte!")                # MENSAJE FINAL QUE INDICA QUE EL JUEGO ESTÁ POR COMENZAR.
    print()

mostrar_resumen(nombre, dificultad, oxigeno, baterias, repuestos, multiplicador)  # LLAMAMOS LA FUNCIÓN CON TODOS LOS DATOS.



#DEV 2 (MOTOR)
import random

dia = 1
total_dias = 10

# Probabilidad de evento negativo según dificultad elegida en DEV1
if dificultad == "1":
    porcentaje_evento = 20
elif dificultad == "2":
    porcentaje_evento = 40
elif dificultad == "3":
    porcentaje_evento = 70

while dia <= total_dias and oxigeno > 0 and baterias > 0 and repuestos > 0:
    print("\n" + "="*45)
    print("DIA " + str(dia) + " DE " + str(total_dias) + " EN MARTE")
    print("ESTADO ACTUAL: O2: " + str(oxigeno) + "% | Energia: " + str(baterias) + "% | Repuestos: " + str(repuestos))
    print("="*45)

    # MENSAJE DE PROBABILIDAD
    print("Probabilidad de evento negativo hoy:", str(porcentaje_evento) + "%")

    numero = random.randint(1, 100)

    if numero <= porcentaje_evento:

        evento = random.randint(1, 12)

        if evento == 1:
            print("\nEVENTO: Tormenta de arena leve")
            baterias -= 10
            repuestos -= 5
            print("Afectacion: Bateria -10, Repuestos -5")

        elif evento == 2:
            print("\nEVENTO: Falla critica de oxigeno menor")
            oxigeno -= 15
            print("Afectacion: Oxigeno -15")

        elif evento == 3:
            print("\nEVENTO: Crisis psicologica inicial")
            baterias -= 10
            print("Afectacion: Bateria -10")

        elif evento == 4:
            print("\nEVENTO: Impacto de micrometeorito")
            repuestos -= 15
            oxigeno -= 10
            print("Afectacion: Repuestos -15, Oxigeno -10")

        elif evento == 5:
            print("\nEVENTO: Enfermedad marciana")
            oxigeno -= 10
            baterias -= 15
            print("Afectacion: Oxigeno -10, Bateria -15")

        elif evento == 6:
            print("\nEVENTO: Oleada solar moderada")
            baterias -= 20
            repuestos -= 10
            print("Afectacion: Bateria -20, Repuestos -10")

        elif evento == 7:
            print("\nEVENTO: Explosion en reactor secundario")
            baterias -= 20
            repuestos -= 20
            oxigeno -= 15
            print("Afectacion: Bateria -20, Repuestos -20, Oxigeno -15")

        elif evento == 8:
            print("\nEVENTO: Fuga masiva de oxigeno")
            oxigeno -= 25
            repuestos -= 15
            print("Afectacion: Oxigeno -25, Repuestos -15")

        elif evento == 9:
            print("\nEVENTO: Colapso del sistema solar")
            baterias -= 30
            repuestos -= 15
            print("Afectacion: Bateria -30, Repuestos -15")

        elif evento == 10:
            print("\nEVENTO: Impacto directo de meteorito grande")
            repuestos -= 25
            oxigeno -= 20
            baterias -= 15
            print("Afectacion: Repuestos -25, Oxigeno -20, Bateria -15")

        elif evento == 11:
            print("\nEVENTO: Evento nulo")
            print("Afectacion: Ninguna")

        elif evento == 12:
            print("\nEVENTO: Sistema recuperado")
            oxigeno += 10
            baterias += 10
            print("Afectacion: Oxigeno +10, Bateria +10")

    else:
        print("\nEVENTO: Evento nulo")
        print("Afectacion: Ninguna")

    print(f"ESTADO ACTUAL: O2: {oxigeno}% | Energía: {baterias}% | Repuestos: {repuestos}")

    # LOGICA CONDICIONAL GRUPO 2: Priorizacion
    if oxigeno < 20:
        print("AVISO: Oxigeno bajo el 20%. Luces e investigacion APAGADAS.")

    # CONSUMO DIARIO
    oxigeno -= int(5 * multiplicador)
    baterias -= int(5 * multiplicador)

    # VALIDACION
    if oxigeno <= 0 or baterias <= 0 or repuestos <= 0:
        print("\nMISION ABORTADA: Se han agotado los recursos vitales.")
    else:
        dia += 1
        input("\nPresiona Enter para terminar el dia...")

if dia > total_dias:
    print("\nMISION EXITOSA: Has sobrevivido los 10 dias en Marte.")

#DEV 3 (EVENTOS)

eventos = {

    "facil": {

        "negativos": {

            "Tormenta de arena leve": {
                "bateria": -10,
                "repuesto": -5,
                "oxigeno": 0
            },

            "Falla Critica de oxigeno menor": {
                "bateria": 0,
                "repuesto": 0,
                "oxigeno": -15
            },

            "Crisis psicologica inicial": {
                "bateria": -10,
                "repuesto": 0,
                "oxigeno": 0
            },

            "Impacto de micrometeorito": {
                "bateria": 0,
                "repuesto": -15,
                "oxigeno": -10
            }
        },  

        "nulo": {   

            "Evento nulo": {
                "bateria": 0,
                "repuesto": 0,
                "oxigeno": 0
            }

        }  

    },  
    
    "medio": {

        "negativos": {

            "Enfermedad marciana": {
                "bateria": -15,
                "repuesto": 0,
                "oxigeno": -10
            },

            "Oleada solar moderada": {
                "bateria": -20,
                "repuesto": -10,
                "oxigeno": 0
            },

            "Explosion en reactor secundario": {
                "bateria": -20,
                "repuesto": -20,
                "oxigeno": -15
            },

            "Fuga masiva de oxigeno": {
                "bateria": 0,
                "repuesto": -15,
                "oxigeno": -25
            } 
        },

        "nulo": {

            "Evento nulo": {
                "bateria": 0,
                "repuesto": 0,
                "oxigeno": 0
            }
        }
    },

    "dificil": {
       
        "negativos": {

            "Colapso del sistema solar": {
                "bateria": -30,
                "repuesto": -15,
                "oxigeno": 0
            },

            "Impacto directo de meteorito de gran tamaño": {
                "bateria": -15,
                "repuesto": -25,
                "oxigeno": -20
            },

            "Fallo total del sistema de soporte vital": {
                "bateria": -20,
                "repuesto": 0,
                "oxigeno": -30
            },

            "Tormenta solar extrema": {
                "bateria": -35,
                "repuesto": -20,
                "oxigeno": 0
            }
        },

        "nulo": {

            "Evento nulo": {
                "bateria": 0,
                "repuesto": 0,
                "oxigeno": 0
            }
        }
    }
}

import random

probabilidades = {
    "facil": 0.15,
    "medio": 0.3,
    "dificil": 0.4
}

def generar_evento(nivel, bateria, repuesto, oxigeno):

    prob_negativo = probabilidades[nivel]

    numero = random.random()

    if numero <= prob_negativo:
        evento = random.choice(
            list(eventos[nivel]["negativos"].keys())
        )
        datos = eventos[nivel]["negativos"][evento]

    else:
        evento = "Evento nulo"
        datos = eventos[nivel]["nulo"][evento]

    bateria += datos["bateria"]
    repuesto += datos["repuesto"]
    oxigeno += datos["oxigeno"]

    bateria = max(0, bateria)
    repuesto = max(0, repuesto)
    oxigeno = max(0, oxigeno)

    return evento, bateria, repuesto, oxigeno