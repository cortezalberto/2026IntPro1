# ══════════════════════════════════════════════════════════════════════════════
#                    TRABAJO PRÁCTICO INTEGRADOR - DOCUMENTO 1
#                    Fundamentos de Programación en Python
# ══════════════════════════════════════════════════════════════════════════════
#
#   Sistema de Análisis Demográfico de Países
#
#   Descripción:
#       Programa interactivo que permite cargar, analizar y simular datos
#       demográficos de un país utilizando estructuras de control fundamentales.
#
#   Estructuras implementadas:
#       - Variables simples (str, int, float, bool)
#       - Estructuras secuenciales
#       - Condicionales (if, if-else, if-elif-else, anidadas, match-case)
#       - Repetitivas (while, for)
#
#   Autor: [Nombre del Estudiante]
#   Fecha: [Fecha de Entrega]
#   Materia: Programación 1
#
# ══════════════════════════════════════════════════════════════════════════════


# ──────────────────────────────────────────────────────────────────────────────
#                         INICIALIZACIÓN DE VARIABLES
# ──────────────────────────────────────────────────────────────────────────────

# Variables obligatorias del sistema
nombre_pais = ""                # Nombre del país (string)
poblacion = 0                   # Cantidad de habitantes (entero positivo)
superficie = 0.0                # Extensión territorial en km² (float positivo)
continente = ""                 # Continente al que pertenece (string)
tasa_crecimiento = 0.0          # Tasa de crecimiento anual en % (float)

# Variable de control para verificar si hay datos cargados
datos_cargados = False          # Indica si se han ingresado datos del país


# ──────────────────────────────────────────────────────────────────────────────
#                              PROGRAMA PRINCIPAL
# ──────────────────────────────────────────────────────────────────────────────

# Mensaje de bienvenida al sistema
print("╔══════════════════════════════════════════════════════════════════════╗")
print("║                                                                      ║")
print("║        SISTEMA DE ANÁLISIS DEMOGRÁFICO DE PAÍSES                     ║")
print("║        Trabajo Práctico Integrador - Documento 1                     ║")
print("║                                                                      ║")
print("╚══════════════════════════════════════════════════════════════════════╝")


# ══════════════════════════════════════════════════════════════════════════════
#                    BUCLE PRINCIPAL DEL MENÚ (while)
# ══════════════════════════════════════════════════════════════════════════════
# HU-001: Navegación mediante Menú Principal
# El menú se repite mientras el usuario no seleccione la opción de salir

while True:

    # ──────────────────────────────────────────────────────────────────────────
    #                         MOSTRAR MENÚ PRINCIPAL
    # ──────────────────────────────────────────────────────────────────────────

    print("\n")
    print("╔══════════════════════════════════════════════════════════════════════╗")
    print("║                         MENÚ PRINCIPAL                               ║")
    print("╠══════════════════════════════════════════════════════════════════════╣")
    print("║                                                                      ║")
    print("║    1. Cargar / Actualizar datos del país                             ║")
    print("║    2. Mostrar resumen del país                                       ║")
    print("║    3. Analizar situación demográfica                                 ║")
    print("║    4. Simular crecimiento poblacional                                ║")
    print("║                                                                      ║")
    print("║    0. Salir del sistema                                              ║")
    print("║                                                                      ║")
    print("╚══════════════════════════════════════════════════════════════════════╝")

    # Solicitar opción al usuario
    opcion = input("\n    Ingrese una opción: ")


    # ══════════════════════════════════════════════════════════════════════════
    #                    SELECCIÓN DE OPCIÓN (match-case)
    # ══════════════════════════════════════════════════════════════════════════
    # Implementación obligatoria de match-case para el control del menú

    match opcion:

        # ══════════════════════════════════════════════════════════════════════
        #              CASO 1: CARGAR / ACTUALIZAR DATOS DEL PAÍS
        # ══════════════════════════════════════════════════════════════════════
        # HU-002: Carga de Datos del País
        # Estructuras: Secuenciales + Repetitivas (while para validación)

        case "1":
            print("\n")
            print("    ┌────────────────────────────────────────────────────────────┐")
            print("    │           CARGA DE DATOS DEL PAÍS                          │")
            print("    └────────────────────────────────────────────────────────────┘")
            print()

            # ── Solicitar nombre del país (secuencial) ──
            nombre_pais = input("    Ingrese el nombre del país: ")

            # ── Solicitar y validar población (while) ──
            # CA-002.5: La población debe ser un valor positivo (> 0)
            poblacion = int(input("    Ingrese la población: "))

            while poblacion <= 0:
                print()
                print("    ⚠ Error: La población debe ser un número positivo mayor a cero.")
                poblacion = int(input("    Ingrese la población nuevamente: "))

            # ── Solicitar y validar superficie (while) ──
            # CA-002.6: La superficie debe ser un valor positivo (> 0)
            superficie = float(input("    Ingrese la superficie en km²: "))

            while superficie <= 0:
                print()
                print("    ⚠ Error: La superficie debe ser un número positivo mayor a cero.")
                superficie = float(input("    Ingrese la superficie nuevamente: "))

            # ── Solicitar continente (secuencial) ──
            continente = input("    Ingrese el continente: ")

            # ── Marcar que los datos fueron cargados ──
            datos_cargados = True

            # ── Mensaje de confirmación ──
            # CA-002.9: Se muestra confirmación al usuario tras la carga exitosa
            print()
            print("    ┌────────────────────────────────────────────────────────────┐")
            print("    │  ✓ Datos del país cargados correctamente                   │")
            print("    └────────────────────────────────────────────────────────────┘")


        # ══════════════════════════════════════════════════════════════════════
        #                    CASO 2: MOSTRAR RESUMEN DEL PAÍS
        # ══════════════════════════════════════════════════════════════════════
        # HU-003: Visualización del Resumen del País
        # Estructuras: Secuenciales (cálculos y formateo de salida)

        case "2":
            print("\n")
            print("    ┌────────────────────────────────────────────────────────────┐")
            print("    │              RESUMEN DEL PAÍS                              │")
            print("    └────────────────────────────────────────────────────────────┘")
            print()

            # ── Verificar si hay datos cargados ──
            # HU-011: Validación de Datos No Cargados
            # CA-011.1: Se verifica si hay datos cargados antes de mostrar resumen

            if datos_cargados == False:
                print("    ⚠ No hay datos cargados.")
                print("    → Use la opción 1 para ingresar los datos del país.")
            else:
                # ── Calcular densidad poblacional ──
                # Fórmula: Densidad = población / superficie
                densidad = poblacion / superficie

                # ── Mostrar datos con formato ──
                # CA-003.1 a CA-003.6: Mostrar todos los datos formateados
                print(f"    País:           {nombre_pais}")
                print(f"    Población:      {poblacion:,} habitantes")
                print(f"    Superficie:     {superficie:,.2f} km²")
                print(f"    Continente:     {continente}")
                print()
                print("    ────────────────────────────────────────────────────────")
                print(f"    Densidad:       {densidad:.2f} hab/km²")
                print("    ────────────────────────────────────────────────────────")


        # ══════════════════════════════════════════════════════════════════════
        #                 CASO 3: ANÁLISIS DEMOGRÁFICO
        # ══════════════════════════════════════════════════════════════════════
        # HU-004 a HU-007: Análisis demográfico con todas las condicionales
        # Estructuras: if simple, if-else, if-elif-else, condicionales anidadas

        case "3":
            print("\n")
            print("    ┌────────────────────────────────────────────────────────────┐")
            print("    │           ANÁLISIS DEMOGRÁFICO                             │")
            print("    └────────────────────────────────────────────────────────────┘")
            print()

            # ── Verificar si hay datos cargados ──
            # HU-011: Validación de Datos No Cargados
            # CA-011.2: Se verifica si hay datos cargados antes del análisis

            if datos_cargados == False:
                print("    ⚠ No hay datos cargados.")
                print("    → Use la opción 1 para ingresar los datos del país.")
            else:
                print(f"    Analizando datos de: {nombre_pais}")
                print()

                # ──────────────────────────────────────────────────────────────
                #              ANÁLISIS 1: CONDICIONAL SIMPLE (if)
                # ──────────────────────────────────────────────────────────────
                # HU-004: Análisis Demográfico con Condicional Simple
                # CA-004.1 a CA-004.3: Evaluar si población > 10 millones

                print("    ── Análisis de Población (if simple) ──")

                if poblacion > 10000000:
                    print("    → El país tiene más de 10 millones de habitantes.")

                print()

                # ──────────────────────────────────────────────────────────────
                #           ANÁLISIS 2: CONDICIONAL ALTERNATIVA (if-else)
                # ──────────────────────────────────────────────────────────────
                # HU-005: Análisis de Superficie con Condicional Alternativa
                # CA-005.1 a CA-005.4: Clasificar superficie como grande o pequeña

                print("    ── Análisis de Superficie (if-else) ──")

                if superficie > 1000000:
                    print("    → País de superficie GRANDE (mayor a 1 millón de km²).")
                else:
                    print("    → País de superficie PEQUEÑA (menor o igual a 1 millón de km²).")

                print()

                # ──────────────────────────────────────────────────────────────
                #           ANÁLISIS 3: CONDICIONAL MÚLTIPLE (if-elif-else)
                # ──────────────────────────────────────────────────────────────
                # HU-006: Clasificación Poblacional con Condicional Múltiple
                # CA-006.1 a CA-006.4: Clasificar país por rangos de población

                print("    ── Clasificación Poblacional (if-elif-else) ──")

                if poblacion > 50000000:
                    print("    → Clasificación: MUY POBLADO (más de 50 millones).")
                elif poblacion >= 10000000:
                    print("    → Clasificación: POBLACIÓN MEDIA (entre 10 y 50 millones).")
                else:
                    print("    → Clasificación: POCA POBLACIÓN (menos de 10 millones).")

                print()

                # ──────────────────────────────────────────────────────────────
                #           ANÁLISIS 4: CONDICIONALES ANIDADAS
                # ──────────────────────────────────────────────────────────────
                # HU-007: Análisis Regional con Condicionales Anidadas
                # CA-007.1 a CA-007.5: Análisis diferenciado por continente

                print("    ── Análisis Regional (condicionales anidadas) ──")

                if continente == "América" or continente == "america" or continente == "AMERICA":
                    # Condicional anidada: evaluar población dentro de América
                    if poblacion > 30000000:
                        print("    → País GRANDE dentro de América (más de 30 millones).")
                    else:
                        print("    → País MEDIANO o PEQUEÑO dentro de América.")
                else:
                    print("    → Análisis no regionalizado (país fuera de América).")

                print()
                print("    ────────────────────────────────────────────────────────")
                print("    ✓ Análisis demográfico completado.")
                print("    ────────────────────────────────────────────────────────")


        # ══════════════════════════════════════════════════════════════════════
        #              CASO 4: SIMULACIÓN DE CRECIMIENTO POBLACIONAL
        # ══════════════════════════════════════════════════════════════════════
        # HU-008: Simulación de Crecimiento Poblacional
        # Estructuras: Secuenciales + Repetitivas (for con range)

        case "4":
            print("\n")
            print("    ┌────────────────────────────────────────────────────────────┐")
            print("    │        SIMULACIÓN DE CRECIMIENTO POBLACIONAL               │")
            print("    └────────────────────────────────────────────────────────────┘")
            print()

            # ── Verificar si hay datos cargados ──
            # HU-011: Validación de Datos No Cargados
            # CA-011.3: Se verifica si hay datos cargados antes de la simulación

            if datos_cargados == False:
                print("    ⚠ No hay datos cargados.")
                print("    → Use la opción 1 para ingresar los datos del país.")
            else:
                # ── Solicitar parámetros de simulación ──
                # CA-008.1: Solicitar cantidad de años a simular
                cantidad_anios = int(input("    Ingrese la cantidad de años a simular: "))

                # Validar que los años sean positivos
                while cantidad_anios <= 0:
                    print()
                    print("    ⚠ Error: La cantidad de años debe ser un número positivo.")
                    cantidad_anios = int(input("    Ingrese la cantidad de años nuevamente: "))

                # CA-008.2: Solicitar tasa de crecimiento anual
                tasa_crecimiento = float(input("    Ingrese la tasa de crecimiento anual (%): "))

                # ── Mostrar encabezado de simulación ──
                print()
                print("    ════════════════════════════════════════════════════════")
                print(f"    Simulación de crecimiento para: {nombre_pais}")
                print("    ════════════════════════════════════════════════════════")
                print(f"    Población inicial:    {poblacion:,} habitantes")
                print(f"    Tasa de crecimiento:  {tasa_crecimiento}% anual")
                print(f"    Período de simulación: {cantidad_anios} años")
                print("    ────────────────────────────────────────────────────────")
                print()

                # ── Variable para cálculo acumulativo ──
                poblacion_proyectada = poblacion

                # ══════════════════════════════════════════════════════════════
                #                    BUCLE FOR (simulación año por año)
                # ══════════════════════════════════════════════════════════════
                # CA-008.3 a CA-008.6: Simulación con bucle for
                # Fórmula: Población(n) = Población(n-1) × (1 + tasa/100)

                for anio in range(1, cantidad_anios + 1):
                    # Aplicar crecimiento acumulativo
                    poblacion_proyectada = poblacion_proyectada * (1 + tasa_crecimiento / 100)

                    # Mostrar resultado del año con formato
                    print(f"    Año {anio:3}: {poblacion_proyectada:>15,.0f} habitantes")

                # ── Mostrar resumen final de la simulación ──
                print()
                print("    ────────────────────────────────────────────────────────")

                # Calcular crecimiento total
                crecimiento_absoluto = poblacion_proyectada - poblacion
                crecimiento_porcentual = (crecimiento_absoluto / poblacion) * 100

                print(f"    Población final:      {poblacion_proyectada:,.0f} habitantes")
                print(f"    Crecimiento total:    {crecimiento_absoluto:,.0f} habitantes")
                print(f"    Crecimiento (%):      {crecimiento_porcentual:.2f}%")
                print("    ────────────────────────────────────────────────────────")
                print("    ✓ Simulación completada.")


        # ══════════════════════════════════════════════════════════════════════
        #                    CASO 0: SALIR DEL SISTEMA
        # ══════════════════════════════════════════════════════════════════════
        # HU-009: Salida Controlada del Sistema
        # CA-009.1 a CA-009.4: Finalizar programa con mensaje de despedida

        case "0":
            print("\n")
            print("    ╔════════════════════════════════════════════════════════════╗")
            print("    ║                                                            ║")
            print("    ║      Gracias por utilizar el Sistema de Análisis           ║")
            print("    ║              Demográfico de Países.                        ║")
            print("    ║                                                            ║")
            print("    ║                    ¡Hasta luego!                           ║")
            print("    ║                                                            ║")
            print("    ╚════════════════════════════════════════════════════════════╝")
            print()

            # Salir del bucle while principal
            break


        # ══════════════════════════════════════════════════════════════════════
        #                    CASO DEFAULT: OPCIÓN INVÁLIDA
        # ══════════════════════════════════════════════════════════════════════
        # HU-010: Manejo de Opciones Inválidas
        # CA-010.1 a CA-010.4: Manejo de opciones no válidas con case _

        case _:
            print("\n")
            print("    ┌────────────────────────────────────────────────────────────┐")
            print("    │  ⚠ OPCIÓN INVÁLIDA                                         │")
            print("    │                                                            │")
            print("    │  Por favor, ingrese una opción válida (0-4).               │")
            print("    └────────────────────────────────────────────────────────────┘")


# ══════════════════════════════════════════════════════════════════════════════
#                              FIN DEL PROGRAMA
# ══════════════════════════════════════════════════════════════════════════════