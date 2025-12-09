# ============================================
# TRABAJO PRÁCTICO INTEGRADOR - DOCUMENTO 2
# Refactorización con Funciones y Excepciones
# ============================================
# Asignatura: Programación 1
# Tecnicatura Universitaria en Programación
# ============================================


def mostrar_menu() -> None:
    """
    Muestra el menú principal en pantalla.

    Esta función no recibe parámetros y no retorna valores.
    Su única responsabilidad es mostrar las opciones disponibles.
    """
    print("\n===== MENÚ PRINCIPAL =====")
    print("1. Cargar/Actualizar datos del país")
    print("2. Mostrar resumen")
    print("3. Analizar situación demográfica")
    print("4. Simular crecimiento poblacional")
    print("0. Salir")
    print("==========================")


def leer_opcion_menu() -> str:
    """
    Lee la opción seleccionada por el usuario.

    Returns:
        str: La opción ingresada por el usuario.
    """
    return input("Ingrese una opción: ")


def cargar_datos_pais() -> tuple:
    """
    Solicita los datos del país al usuario con validación y manejo de excepciones.

    Implementa validación con bucles while combinados con try/except para
    manejar errores de conversión de tipos en población y superficie.

    Returns:
        tuple: (nombre, poblacion, superficie, continente)
    """
    print("\n--- CARGA DE DATOS DEL PAÍS ---")

    # Nombre del país (string, no requiere validación numérica)
    nombre = input("Ingrese el nombre del país: ")

    # Población con validación y manejo de excepciones
    # Debe ser un entero positivo
    poblacion = input("Ingrese la población (número entero positivo): ")
    while True:
        try:
            poblacion = int(poblacion)
            if poblacion <= 0:
                print("Error: La población debe ser un número positivo mayor a cero.")
                poblacion = input("Ingrese la población (número entero positivo): ")
            else:
                break
        except ValueError:
            print("Error: Debe ingresar un número entero válido.")
            poblacion = input("Ingrese la población (número entero positivo): ")

    # Superficie con validación y manejo de excepciones
    # Debe ser un número positivo (puede ser decimal)
    superficie = input("Ingrese la superficie en km² (número positivo): ")
    while True:
        try:
            superficie = float(superficie)
            if superficie <= 0:
                print("Error: La superficie debe ser un número positivo mayor a cero.")
                superficie = input("Ingrese la superficie en km² (número positivo): ")
            else:
                break
        except ValueError:
            print("Error: Debe ingresar un número válido.")
            superficie = input("Ingrese la superficie en km² (número positivo): ")

    # Continente (string, no requiere validación numérica)
    continente = input("Ingrese el continente: ")

    print("\n¡Datos cargados correctamente!")

    return (nombre, poblacion, superficie, continente)


def mostrar_resumen(nombre, poblacion, superficie, continente) -> None:
    """
    Muestra el resumen del país y calcula la densidad poblacional.

    Args:
        nombre: Nombre del país
        poblacion: Cantidad de habitantes (entero)
        superficie: Extensión territorial en km² (float)
        continente: Continente al que pertenece el país
    """
    # Verificación de datos cargados
    if nombre is None:
        print("\nNo hay datos cargados. Por favor, use la opción 1 primero.")
        return

    # Cálculo de la densidad poblacional
    densidad = poblacion / superficie

    print("\n--- RESUMEN DEL PAÍS ---")
    print(f"País:       {nombre}")
    print(f"Población:  {poblacion:,} habitantes")
    print(f"Superficie: {superficie:,.2f} km²")
    print(f"Continente: {continente}")
    print(f"Densidad:   {densidad:.2f} hab/km²")
    print("------------------------")


def analizar_demografia(poblacion, superficie, continente) -> None:
    """
    Realiza el análisis demográfico utilizando todas las estructuras condicionales.

    Esta función demuestra el uso de:
    - if simple
    - if-else
    - if-elif-else
    - Condicionales anidadas

    Args:
        poblacion: Cantidad de habitantes (entero)
        superficie: Extensión territorial en km² (float)
        continente: Continente al que pertenece el país
    """
    # Verificación de datos cargados
    if poblacion is None:
        print("\nNo hay datos cargados. Por favor, use la opción 1 primero.")
        return

    print("\n--- ANÁLISIS DEMOGRÁFICO ---")

    # =============================================
    # IF SIMPLE: Verificar si tiene más de 10 millones
    # =============================================
    if poblacion > 10000000:
        print("→ El país tiene más de 10 millones de habitantes.")

    # =============================================
    # IF-ELSE: Clasificar superficie como grande o pequeña
    # =============================================
    if superficie > 1000000:
        print("→ País de superficie GRANDE (más de 1 millón de km²).")
    else:
        print("→ País de superficie PEQUEÑA (1 millón de km² o menos).")

    # =============================================
    # IF-ELIF-ELSE: Clasificación por nivel de población
    # =============================================
    if poblacion > 50000000:
        print("→ Clasificación poblacional: MUY POBLADO (más de 50 millones).")
    elif poblacion >= 10000000:
        print("→ Clasificación poblacional: POBLACIÓN MEDIA (entre 10 y 50 millones).")
    else:
        print("→ Clasificación poblacional: POCA POBLACIÓN (menos de 10 millones).")

    # =============================================
    # CONDICIONALES ANIDADAS: Análisis regional para América
    # =============================================
    if continente.lower() == "américa":
        if poblacion > 30000000:
            print("→ Es un país GRANDE dentro de América (más de 30 millones).")
        else:
            print("→ Es un país MEDIANO o PEQUEÑO dentro de América.")
    else:
        print(f"→ País ubicado en {continente} (análisis regional no disponible).")

    print("----------------------------")


def simular_crecimiento(poblacion) -> None:
    """
    Simula el crecimiento poblacional a lo largo de varios años.

    Solicita al usuario la cantidad de años y la tasa de crecimiento,
    utilizando manejo de excepciones para validar las entradas.
    La simulación se realiza con un bucle for.

    Args:
        poblacion: Población inicial para la simulación (entero)
    """
    # Verificación de datos cargados
    if poblacion is None:
        print("\nNo hay datos cargados. Por favor, use la opción 1 primero.")
        return

    print("\n--- SIMULACIÓN DE CRECIMIENTO POBLACIONAL ---")

    # Solicitar cantidad de años con validación y excepciones
    anios = input("Ingrese la cantidad de años a simular (entero positivo): ")
    while True:
        try:
            anios = int(anios)
            if anios <= 0:
                print("Error: La cantidad de años debe ser un número positivo.")
                anios = input("Ingrese la cantidad de años a simular (entero positivo): ")
            else:
                break
        except ValueError:
            print("Error: Debe ingresar un número entero válido.")
            anios = input("Ingrese la cantidad de años a simular (entero positivo): ")

    # Solicitar tasa de crecimiento con validación y excepciones
    tasa = input("Ingrese la tasa de crecimiento anual en % (puede ser decimal): ")
    while True:
        try:
            tasa = float(tasa)
            break
        except ValueError:
            print("Error: Debe ingresar un número válido.")
            tasa = input("Ingrese la tasa de crecimiento anual en % (puede ser decimal): ")

    # Mostrar parámetros de la simulación
    print(f"\nPoblación inicial: {poblacion:,} habitantes")
    print(f"Tasa de crecimiento anual: {tasa}%")
    print(f"Años a simular: {anios}")
    print("\n--- Proyección año a año ---")

    # Variable auxiliar para no modificar la población original
    poblacion_proyectada = poblacion

    # Simulación con bucle for
    for anio in range(1, anios + 1):
        poblacion_proyectada = poblacion_proyectada * (1 + tasa / 100)
        print(f"Año {anio}: {poblacion_proyectada:,.0f} habitantes")

    # Mostrar resumen de la simulación
    crecimiento_total = poblacion_proyectada - poblacion
    porcentaje_crecimiento = (crecimiento_total / poblacion) * 100

    print("\n--- Resumen de la simulación ---")
    print(f"Población inicial:  {poblacion:,} habitantes")
    print(f"Población final:    {poblacion_proyectada:,.0f} habitantes")
    print(f"Crecimiento total:  {crecimiento_total:,.0f} habitantes")
    print(f"Crecimiento (%):    {porcentaje_crecimiento:.2f}%")
    print("--------------------------------")


def main() -> None:
    """
    Función principal que orquesta el flujo del programa.

    Inicializa las variables, muestra el menú y procesa las opciones
    del usuario utilizando match-case. El programa se ejecuta en un
    bucle while True hasta que el usuario seleccione la opción de salir.
    """
    # Inicialización de variables como None (sin datos cargados)
    nombre_pais = None
    poblacion = None
    superficie = None
    continente = None

    # Mensaje de bienvenida
    print("=" * 50)
    print("   SISTEMA DE ANÁLISIS DEMOGRÁFICO DE PAÍSES")
    print("   Documento 2 - Versión con Funciones")
    print("=" * 50)

    # Bucle principal del programa
    while True:
        # Mostrar menú y leer opción usando las funciones correspondientes
        mostrar_menu()
        opcion = leer_opcion_menu()

        # Procesamiento de opciones con match-case (OBLIGATORIO)
        match opcion:
            case "1":
                # Cargar/Actualizar datos del país
                nombre_pais, poblacion, superficie, continente = cargar_datos_pais()

            case "2":
                # Mostrar resumen del país
                mostrar_resumen(nombre_pais, poblacion, superficie, continente)

            case "3":
                # Analizar situación demográfica
                analizar_demografia(poblacion, superficie, continente)

            case "4":
                # Simular crecimiento poblacional
                simular_crecimiento(poblacion)

            case "0":
                # Salir del programa
                print("\n¡Gracias por usar el Sistema de Análisis Demográfico!")
                print("Hasta luego.")
                break

            case _:
                # Opción inválida
                print("\nOpción inválida. Por favor, ingrese una opción del 0 al 4.")


# ============================================
# PUNTO DE ENTRADA DEL PROGRAMA
# ============================================
if __name__ == "__main__":
    main()