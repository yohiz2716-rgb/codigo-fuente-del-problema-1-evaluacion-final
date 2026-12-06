'''

                            Online Python Compiler.
                Code, Compile, Run and Debug python program online.
Write your code in this editor and press "Run" button to execute it.

'''

print("Hello World")

# 1. Definición de constantes para índices de la matriz

INDICE_ID = 0
INDICE_DURACION = 1
INDICE_CLICS = 2

# 2. Matriz de datos iniciales

# Formato: [ID Cliente, Duración en segundos, Número de clics]

MATRIZ_SESIONES = [
    [101, 240, 12],
    [102, 45, 5],
    [103, 120, 2],
    [104, 200, 6],
    [105, 300, 15],
    [106, 150, 5],
    [107, 30, 1]
]

# 3. Función para clasificar el nivel de compromiso

def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"

# 4. Función para generar el informe de compromiso

def generar_informe_compromiso(matriz_sesiones):

    print("\n" + "=" * 70)
    print("       INFORME DE EVALUACIÓN DE COMPROMISO DE CLIENTES")
    print("=" * 70)

    print(f"{'ID Cliente':<12} | {'Duración (s)':<14} | {'Clics':<8} | {'Nivel Compromiso':<16}")

    print("-" * 70)

    cant_alto = 0
    cant_medio = 0
    cant_bajo = 0

    for sesion in matriz_sesiones:

        cliente_id = sesion[INDICE_ID]
        duracion = sesion[INDICE_DURACION]
        clics = sesion[INDICE_CLICS]

        nivel = clasificar_compromiso(duracion, clics)

        if nivel == "Alto":
            cant_alto += 1

        elif nivel == "Medio":
            cant_medio += 1

        else:
            cant_bajo += 1

        print(f"{cliente_id:<12} | {duracion:<14} | {clics:<8} | {nivel:<16}")

    print("=" * 70)
    print("                  RESUMEN ESTADÍSTICO")
    print("=" * 70)

    total_sesiones = len(matriz_sesiones)

    print(f"Total de sesiones evaluadas : {total_sesiones}")
    print(f"Sesiones con Compromiso ALTO : {cant_alto}")
    print(f"Sesiones con Compromiso MEDIO: {cant_medio}")
    print(f"Sesiones con Compromiso BAJO : {cant_bajo}")

    print("=" * 70)

# 5. Función para ejecutar las pruebas de funcionamiento

def ejecutar_pruebas():

    pruebas = [

        # Pruebas de compromiso alto
        (240, 12, "Alto"),
        (181, 9, "Alto"),
        (300, 15, "Alto"),

        # Pruebas de compromiso bajo
        (45, 5, "Bajo"),
        (120, 2, "Bajo"),
        (30, 1, "Bajo"),
        (59, 10, "Bajo"),
        (200, 2, "Bajo"),

        # Pruebas de compromiso medio
        (200, 6, "Medio"),
        (150, 5, "Medio"),
        (180, 8, "Medio"),
        (60, 3, "Medio"),
        (181, 8, "Medio"),
        (180, 9, "Medio"),

        # Pruebas de valores límite
        (59, 2, "Bajo"),
        (60, 2, "Bajo")
    ]

    aprobadas = 0
    fallidas = 0

    print("\n" + "=" * 70)
    print("             PRUEBAS DE FUNCIONAMIENTO")
    print("=" * 70)

    for duracion, clics, esperado in pruebas:

        resultado = clasificar_compromiso(duracion, clics)

        if resultado == esperado:

            print("PRUEBA CORRECTA:",
                  "Duración:", duracion,
                  "Clics:", clics,
                  "Resultado:", resultado)

            aprobadas += 1

        else:

            print("PRUEBA FALLIDA:",
                  "Duración:", duracion,
                  "Clics:", clics)

            print("Resultado esperado:", esperado)
            print("Resultado obtenido:", resultado)

            fallidas += 1

    print("-" * 70)
    print("Total de pruebas realizadas:", len(pruebas))
    print("Pruebas aprobadas:", aprobadas)
    print("Pruebas fallidas:", fallidas)

    if fallidas == 0:

        print("TODAS LAS PRUEBAS FUERON APROBADAS")

    else:

        print("SE DEBEN REVISAR LOS RESULTADOS")

    print("=" * 70)

# 6. Ejecución principal del programa

if __name__ == "__main__":

    # Primero se ejecutan las pruebas automáticas
    ejecutar_pruebas()

    # Después se genera el informe de los clientes
    generar_informe_compromiso(MATRIZ_SESIONES)