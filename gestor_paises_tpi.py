# ============================================
# TRABAJO PRÁCTICO INTEGRADOR FINAL
# Sistema de Gestión de Datos de Países
# Usando Listas Paralelas y Diccionarios
# ============================================
# Asignatura: Programación 1
# Tecnicatura Universitaria en Programación
# ============================================


# ============================================
# LISTAS PARALELAS GLOBALES
# El índice i representa el mismo país en TODAS las listas
# IMPORTANTE: Siempre mantener sincronizadas
# ============================================
nombres = []       # Lista de strings con nombres de países
poblaciones = []   # Lista de enteros con población
superficies = []   # Lista de enteros con superficie en km²
continentes = []   # Lista de strings con continente


def mostrar_menu() -> None:
    """
    Muestra el menú principal en pantalla.

    Esta función no recibe parámetros y no retorna valores.
    Su única responsabilidad es mostrar las opciones disponibles.
    """
    print("\n===== MENÚ PRINCIPAL =====")
    print("1. Cargar datos desde CSV")
    print("2. Agregar un país")
    print("3. Mostrar todos los países")
    print("4. Buscar país por nombre")
    print("5. Filtrar países")
    print("6. Ordenar países")
    print("7. Mostrar estadísticas")
    print("0. Salir")
    print("==========================")


def leer_opcion() -> str:
    """
    Lee la opción seleccionada por el usuario.

    Returns:
        str: La opción ingresada por el usuario.
    """
    return input("Ingrese una opción: ")


def cargar_csv(ruta_archivo: str) -> int:
    """
    Lee un archivo CSV y carga los datos en las listas paralelas.

    Implementa manejo de excepciones para archivos inexistentes
    y datos con formato inválido.

    Args:
        ruta_archivo: Ruta al archivo CSV a leer

    Returns:
        int: Cantidad de países cargados exitosamente
    """
    global nombres, poblaciones, superficies, continentes

    # Reiniciar TODAS las listas paralelas
    nombres = []
    poblaciones = []
    superficies = []
    continentes = []

    try:
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            # Saltar la línea de encabezado
            archivo.readline()

            numero_linea = 1
            for linea in archivo:
                numero_linea = numero_linea + 1
                try:
                    # Eliminar espacios y saltos de línea, luego separar por coma
                    campos = linea.strip().split(",")

                    # Agregar a CADA lista paralela (CRÍTICO: mantener sincronización)
                    nombres.append(campos[0])
                    poblaciones.append(int(campos[1]))
                    superficies.append(int(campos[2]))
                    continentes.append(campos[3])

                except (ValueError, IndexError):
                    print(f"Advertencia: Error en línea {numero_linea}, omitida.")

        print(f"\nSe cargaron {len(nombres)} países correctamente.")
        return len(nombres)

    except FileNotFoundError:
        print(f"\nError: No se encontró el archivo '{ruta_archivo}'")
        return 0


def agregar_pais() -> None:
    """
    Solicita datos al usuario y agrega un nuevo país a las listas paralelas.

    Implementa validación con try/except para los campos numéricos.
    CRÍTICO: Agrega el dato a TODAS las listas paralelas para mantener sincronización.
    """
    print("\n--- AGREGAR PAÍS ---")

    # Nombre del país (string, no requiere validación numérica)
    nombre = input("Nombre del país: ")

    # Población con validación y manejo de excepciones
    poblacion = input("Población (número entero positivo): ")
    while True:
        try:
            poblacion = int(poblacion)
            if poblacion <= 0:
                print("Error: La población debe ser un número positivo mayor a cero.")
                poblacion = input("Población (número entero positivo): ")
            else:
                break
        except ValueError:
            print("Error: Debe ingresar un número entero válido.")
            poblacion = input("Población (número entero positivo): ")

    # Superficie con validación y manejo de excepciones
    superficie = input("Superficie en km² (número entero positivo): ")
    while True:
        try:
            superficie = int(superficie)
            if superficie <= 0:
                print("Error: La superficie debe ser un número positivo mayor a cero.")
                superficie = input("Superficie en km² (número entero positivo): ")
            else:
                break
        except ValueError:
            print("Error: Debe ingresar un número entero válido.")
            superficie = input("Superficie en km² (número entero positivo): ")

    # Continente (string, no requiere validación numérica)
    continente = input("Continente: ")

    # CRÍTICO: Agregar a TODAS las listas paralelas
    nombres.append(nombre)
    poblaciones.append(poblacion)
    superficies.append(superficie)
    continentes.append(continente)

    print(f"\nPaís '{nombre}' agregado correctamente.")


def mostrar_todos_los_paises() -> None:
    """
    Muestra todos los países recorriendo las listas paralelas con índice.

    Usa un bucle for con range para acceder a cada posición de las listas.
    """
    if len(nombres) == 0:
        print("\nNo hay países cargados.")
        return

    print("\n--- LISTA DE PAÍSES ---")
    print(f"Total: {len(nombres)} países\n")

    # Recorrer usando índice (IMPORTANTE para listas paralelas)
    for i in range(len(nombres)):
        densidad = poblaciones[i] / superficies[i]
        print(f"{i + 1}. {nombres[i]}")
        print(f"   Población:  {poblaciones[i]:,} habitantes")
        print(f"   Superficie: {superficies[i]:,} km²")
        print(f"   Continente: {continentes[i]}")
        print(f"   Densidad:   {densidad:.2f} hab/km²")
        print()


def buscar_pais(texto: str) -> None:
    """
    Busca y muestra países cuyo nombre contenga el texto especificado.

    La búsqueda es case-insensitive (ignora mayúsculas/minúsculas).

    Args:
        texto: Texto a buscar en los nombres de países
    """
    texto_lower = texto.lower()
    encontrados = 0

    print(f"\n--- Resultados para '{texto}' ---")

    for i in range(len(nombres)):
        if texto_lower in nombres[i].lower():
            print(f"- {nombres[i]}: {poblaciones[i]:,} hab., {superficies[i]:,} km², {continentes[i]}")
            encontrados = encontrados + 1

    if encontrados == 0:
        print("No se encontraron países.")
    else:
        print(f"\nTotal encontrados: {encontrados}")


def filtrar_por_continente(continente_buscar: str) -> None:
    """
    Filtra y muestra países por continente.

    Args:
        continente_buscar: Nombre del continente a filtrar
    """
    continente_lower = continente_buscar.lower()
    encontrados = 0

    print(f"\n--- Países de {continente_buscar} ---")

    for i in range(len(nombres)):
        if continentes[i].lower() == continente_lower:
            print(f"- {nombres[i]}: {poblaciones[i]:,} hab., {superficies[i]:,} km²")
            encontrados = encontrados + 1

    if encontrados == 0:
        print("No se encontraron países en ese continente.")
    else:
        print(f"\nTotal: {encontrados} país(es)")


def filtrar_por_poblacion(minimo: int, maximo: int) -> None:
    """
    Filtra y muestra países por rango de población.

    Args:
        minimo: Población mínima del rango
        maximo: Población máxima del rango
    """
    encontrados = 0

    print(f"\n--- Países con población entre {minimo:,} y {maximo:,} ---")

    for i in range(len(nombres)):
        if minimo <= poblaciones[i] <= maximo:
            print(f"- {nombres[i]}: {poblaciones[i]:,} habitantes")
            encontrados = encontrados + 1

    if encontrados == 0:
        print("No se encontraron países en ese rango.")
    else:
        print(f"\nTotal: {encontrados} país(es)")


def filtrar_por_superficie(minimo: int, maximo: int) -> None:
    """
    Filtra y muestra países por rango de superficie.

    Args:
        minimo: Superficie mínima del rango (km²)
        maximo: Superficie máxima del rango (km²)
    """
    encontrados = 0

    print(f"\n--- Países con superficie entre {minimo:,} y {maximo:,} km² ---")

    for i in range(len(nombres)):
        if minimo <= superficies[i] <= maximo:
            print(f"- {nombres[i]}: {superficies[i]:,} km²")
            encontrados = encontrados + 1

    if encontrados == 0:
        print("No se encontraron países en ese rango.")
    else:
        print(f"\nTotal: {encontrados} país(es)")


def ordenar_por_nombre(ascendente: bool = True) -> None:
    """
    Ordena las listas paralelas por nombre usando algoritmo burbuja.

    CRÍTICO: Al intercambiar, se debe intercambiar en TODAS las listas
    para mantener la sincronización de datos.

    Args:
        ascendente: True para orden A-Z, False para Z-A
    """
    n = len(nombres)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            # Comparar según el orden deseado
            if ascendente:
                debe_intercambiar = nombres[j].lower() > nombres[j + 1].lower()
            else:
                debe_intercambiar = nombres[j].lower() < nombres[j + 1].lower()

            # CRÍTICO: Intercambiar en TODAS las listas paralelas
            if debe_intercambiar:
                # Intercambiar nombres
                aux = nombres[j]
                nombres[j] = nombres[j + 1]
                nombres[j + 1] = aux

                # Intercambiar poblaciones
                aux = poblaciones[j]
                poblaciones[j] = poblaciones[j + 1]
                poblaciones[j + 1] = aux

                # Intercambiar superficies
                aux = superficies[j]
                superficies[j] = superficies[j + 1]
                superficies[j + 1] = aux

                # Intercambiar continentes
                aux = continentes[j]
                continentes[j] = continentes[j + 1]
                continentes[j + 1] = aux


def ordenar_por_poblacion(ascendente: bool = True) -> None:
    """
    Ordena las listas paralelas por población usando algoritmo burbuja.

    CRÍTICO: Al intercambiar, se debe intercambiar en TODAS las listas
    para mantener la sincronización de datos.

    Args:
        ascendente: True para menor a mayor, False para mayor a menor
    """
    n = len(nombres)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            # Comparar según el orden deseado
            if ascendente:
                debe_intercambiar = poblaciones[j] > poblaciones[j + 1]
            else:
                debe_intercambiar = poblaciones[j] < poblaciones[j + 1]

            # CRÍTICO: Intercambiar en TODAS las listas paralelas
            if debe_intercambiar:
                # Intercambiar nombres
                aux = nombres[j]
                nombres[j] = nombres[j + 1]
                nombres[j + 1] = aux

                # Intercambiar poblaciones
                aux = poblaciones[j]
                poblaciones[j] = poblaciones[j + 1]
                poblaciones[j + 1] = aux

                # Intercambiar superficies
                aux = superficies[j]
                superficies[j] = superficies[j + 1]
                superficies[j + 1] = aux

                # Intercambiar continentes
                aux = continentes[j]
                continentes[j] = continentes[j + 1]
                continentes[j + 1] = aux


def ordenar_por_superficie(ascendente: bool = True) -> None:
    """
    Ordena las listas paralelas por superficie usando algoritmo burbuja.

    CRÍTICO: Al intercambiar, se debe intercambiar en TODAS las listas
    para mantener la sincronización de datos.

    Args:
        ascendente: True para menor a mayor, False para mayor a menor
    """
    n = len(nombres)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            # Comparar según el orden deseado
            if ascendente:
                debe_intercambiar = superficies[j] > superficies[j + 1]
            else:
                debe_intercambiar = superficies[j] < superficies[j + 1]

            # CRÍTICO: Intercambiar en TODAS las listas paralelas
            if debe_intercambiar:
                # Intercambiar nombres
                aux = nombres[j]
                nombres[j] = nombres[j + 1]
                nombres[j + 1] = aux

                # Intercambiar poblaciones
                aux = poblaciones[j]
                poblaciones[j] = poblaciones[j + 1]
                poblaciones[j + 1] = aux

                # Intercambiar superficies
                aux = superficies[j]
                superficies[j] = superficies[j + 1]
                superficies[j + 1] = aux

                # Intercambiar continentes
                aux = continentes[j]
                continentes[j] = continentes[j + 1]
                continentes[j + 1] = aux


def obtener_indice_mayor_poblacion() -> int:
    """
    Busca el índice del país con mayor población recorriendo la lista.

    Returns:
        int: Índice del país con mayor población, o -1 si no hay datos
    """
    if len(nombres) == 0:
        return -1

    indice_mayor = 0

    for i in range(len(poblaciones)):
        if poblaciones[i] > poblaciones[indice_mayor]:
            indice_mayor = i

    return indice_mayor


def obtener_indice_menor_poblacion() -> int:
    """
    Busca el índice del país con menor población recorriendo la lista.

    Returns:
        int: Índice del país con menor población, o -1 si no hay datos
    """
    if len(nombres) == 0:
        return -1

    indice_menor = 0

    for i in range(len(poblaciones)):
        if poblaciones[i] < poblaciones[indice_menor]:
            indice_menor = i

    return indice_menor


def obtener_indice_mayor_superficie() -> int:
    """
    Busca el índice del país con mayor superficie recorriendo la lista.

    Returns:
        int: Índice del país con mayor superficie, o -1 si no hay datos
    """
    if len(nombres) == 0:
        return -1

    indice_mayor = 0

    for i in range(len(superficies)):
        if superficies[i] > superficies[indice_mayor]:
            indice_mayor = i

    return indice_mayor


def obtener_indice_menor_superficie() -> int:
    """
    Busca el índice del país con menor superficie recorriendo la lista.

    Returns:
        int: Índice del país con menor superficie, o -1 si no hay datos
    """
    if len(nombres) == 0:
        return -1

    indice_menor = 0

    for i in range(len(superficies)):
        if superficies[i] < superficies[indice_menor]:
            indice_menor = i

    return indice_menor


def calcular_promedio_poblacion() -> float:
    """
    Calcula el promedio de población de todos los países.

    Returns:
        float: Promedio de población, o 0.0 si no hay países
    """
    if len(poblaciones) == 0:
        return 0.0

    suma = 0
    for i in range(len(poblaciones)):
        suma = suma + poblaciones[i]

    return suma / len(poblaciones)


def calcular_promedio_superficie() -> float:
    """
    Calcula el promedio de superficie de todos los países.

    Returns:
        float: Promedio de superficie, o 0.0 si no hay países
    """
    if len(superficies) == 0:
        return 0.0

    suma = 0
    for i in range(len(superficies)):
        suma = suma + superficies[i]

    return suma / len(superficies)


def contar_paises_por_continente() -> dict:
    """
    Cuenta la cantidad de países por continente usando un diccionario acumulador.

    El diccionario actúa como "acumulador" donde:
    - La clave es el nombre del continente
    - El valor es el contador de países

    Returns:
        dict: Diccionario con formato {continente: cantidad}
    """
    conteo = {}  # Diccionario vacío

    for i in range(len(continentes)):
        continente = continentes[i]

        # Verificar si el continente ya está en el diccionario
        if continente in conteo:
            # Si existe, incrementar el contador
            conteo[continente] = conteo[continente] + 1
        else:
            # Si no existe, inicializar en 1
            conteo[continente] = 1

    return conteo


def mostrar_pais_por_indice(indice: int) -> None:
    """
    Muestra la información de un país dado su índice en las listas paralelas.

    Args:
        indice: Índice del país en las listas
    """
    if indice < 0 or indice >= len(nombres):
        print("Índice inválido.")
        return

    densidad = poblaciones[indice] / superficies[indice]
    print(f"  - {nombres[indice]}: {poblaciones[indice]:,} hab., {superficies[indice]:,} km², {continentes[indice]} (Densidad: {densidad:.2f} hab/km²)")


def mostrar_estadisticas() -> None:
    """
    Calcula y muestra estadísticas completas de los países cargados.

    Usa:
    - Búsqueda lineal para máximos y mínimos (retorna índice)
    - Diccionario acumulador para conteo por continente
    - Suma con for para promedios
    """
    if len(nombres) == 0:
        print("\nNo hay datos para mostrar estadísticas.")
        print("Por favor, cargue datos usando la opción 1 o 2.")
        return

    print("\n" + "=" * 50)
    print("           ESTADÍSTICAS GENERALES")
    print("=" * 50)

    print(f"\nTotal de países cargados: {len(nombres)}")

    # Mayor y menor población (usando índices)
    indice_max_pob = obtener_indice_mayor_poblacion()
    indice_min_pob = obtener_indice_menor_poblacion()

    print("\n--- POBLACIÓN ---")
    print(f"País con MAYOR población: {nombres[indice_max_pob]} ({poblaciones[indice_max_pob]:,} habitantes)")
    print(f"País con MENOR población: {nombres[indice_min_pob]} ({poblaciones[indice_min_pob]:,} habitantes)")

    # Mayor y menor superficie (usando índices)
    indice_max_sup = obtener_indice_mayor_superficie()
    indice_min_sup = obtener_indice_menor_superficie()

    print("\n--- SUPERFICIE ---")
    print(f"País con MAYOR superficie: {nombres[indice_max_sup]} ({superficies[indice_max_sup]:,} km²)")
    print(f"País con MENOR superficie: {nombres[indice_min_sup]} ({superficies[indice_min_sup]:,} km²)")

    # Promedios
    promedio_pob = calcular_promedio_poblacion()
    promedio_sup = calcular_promedio_superficie()

    print("\n--- PROMEDIOS ---")
    print(f"Promedio de población: {promedio_pob:,.0f} habitantes")
    print(f"Promedio de superficie: {promedio_sup:,.0f} km²")

    # Países por continente (usando diccionario acumulador)
    conteo = contar_paises_por_continente()

    print("\n--- PAÍSES POR CONTINENTE ---")
    for continente in conteo:
        cantidad = conteo[continente]
        print(f"  {continente}: {cantidad} país(es)")

    print("\n" + "=" * 50)


def menu_filtros() -> None:
    """
    Muestra el submenú de filtros y procesa la selección del usuario.
    """
    print("\n--- FILTRAR PAÍSES ---")
    print("A. Por continente")
    print("B. Por rango de población")
    print("C. Por rango de superficie")
    print("0. Volver al menú principal")

    opcion_filtro = input("Seleccione una opción: ").upper()

    if opcion_filtro == "A":
        continente = input("Ingrese el continente: ")
        filtrar_por_continente(continente)

    elif opcion_filtro == "B":
        # Solicitar rango de población con validación
        minimo = input("Población mínima: ")
        while True:
            try:
                minimo = int(minimo)
                break
            except ValueError:
                print("Error: Debe ingresar un número entero.")
                minimo = input("Población mínima: ")

        maximo = input("Población máxima: ")
        while True:
            try:
                maximo = int(maximo)
                break
            except ValueError:
                print("Error: Debe ingresar un número entero.")
                maximo = input("Población máxima: ")

        filtrar_por_poblacion(minimo, maximo)

    elif opcion_filtro == "C":
        # Solicitar rango de superficie con validación
        minimo = input("Superficie mínima (km²): ")
        while True:
            try:
                minimo = int(minimo)
                break
            except ValueError:
                print("Error: Debe ingresar un número entero.")
                minimo = input("Superficie mínima (km²): ")

        maximo = input("Superficie máxima (km²): ")
        while True:
            try:
                maximo = int(maximo)
                break
            except ValueError:
                print("Error: Debe ingresar un número entero.")
                maximo = input("Superficie máxima (km²): ")

        filtrar_por_superficie(minimo, maximo)

    elif opcion_filtro == "0":
        return

    else:
        print("Opción inválida.")


def menu_ordenamiento() -> None:
    """
    Muestra el submenú de ordenamiento y procesa la selección del usuario.
    """
    print("\n--- ORDENAR PAÍSES ---")
    print("1. Por nombre")
    print("2. Por población")
    print("3. Por superficie")
    print("0. Volver al menú principal")

    criterio = input("Seleccione criterio de ordenamiento: ")

    if criterio == "0":
        return

    if criterio not in ["1", "2", "3"]:
        print("Opción inválida.")
        return

    # Solicitar orden
    orden = input("¿Orden ascendente (A) o descendente (D)? ").upper()
    ascendente = (orden == "A")

    # Aplicar ordenamiento según criterio
    if criterio == "1":
        ordenar_por_nombre(ascendente)
        tipo_orden = "A-Z" if ascendente else "Z-A"
        print(f"\n--- Lista ordenada por NOMBRE ({tipo_orden}) ---")
    elif criterio == "2":
        ordenar_por_poblacion(ascendente)
        tipo_orden = "menor a mayor" if ascendente else "mayor a menor"
        print(f"\n--- Lista ordenada por POBLACIÓN ({tipo_orden}) ---")
    elif criterio == "3":
        ordenar_por_superficie(ascendente)
        tipo_orden = "menor a mayor" if ascendente else "mayor a menor"
        print(f"\n--- Lista ordenada por SUPERFICIE ({tipo_orden}) ---")

    # Mostrar lista ordenada
    mostrar_todos_los_paises()


def main() -> None:
    """
    Función principal que orquesta el flujo del programa.

    Inicializa el sistema, muestra el menú y procesa las opciones
    del usuario utilizando match-case. El programa se ejecuta en un
    bucle while True hasta que el usuario seleccione la opción de salir.
    """
    # Mensaje de bienvenida
    print("=" * 60)
    print("       SISTEMA DE GESTIÓN DE DATOS DE PAÍSES")
    print("       Trabajo Práctico Integrador Final")
    print("       Usando Listas Paralelas y Diccionarios")
    print("       Programación 1 - 2026")
    print("=" * 60)

    # Bucle principal del programa
    while True:
        # Mostrar menú y leer opción
        mostrar_menu()
        opcion = leer_opcion()

        # Procesamiento de opciones con match-case (OBLIGATORIO)
        match opcion:
            case "1":
                # Cargar datos desde archivo CSV
                print("\n--- CARGAR DATOS DESDE CSV ---")
                ruta = input("Ingrese la ruta del archivo CSV: ")
                cargar_csv(ruta)

            case "2":
                # Agregar un país manualmente
                agregar_pais()

            case "3":
                # Mostrar todos los países
                mostrar_todos_los_paises()

            case "4":
                # Buscar país por nombre
                if len(nombres) == 0:
                    print("\nNo hay países cargados.")
                    print("Por favor, use la opción 1 o 2 primero.")
                else:
                    print("\n--- BUSCAR PAÍS ---")
                    texto = input("Ingrese el texto a buscar: ")
                    buscar_pais(texto)

            case "5":
                # Filtrar países
                if len(nombres) == 0:
                    print("\nNo hay países cargados.")
                    print("Por favor, use la opción 1 o 2 primero.")
                else:
                    menu_filtros()

            case "6":
                # Ordenar países
                if len(nombres) == 0:
                    print("\nNo hay países cargados.")
                    print("Por favor, use la opción 1 o 2 primero.")
                else:
                    menu_ordenamiento()

            case "7":
                # Mostrar estadísticas
                mostrar_estadisticas()

            case "0":
                # Salir del programa
                print("\n" + "=" * 60)
                print("  ¡Gracias por usar el Sistema de Gestión de Países!")
                print("  Hasta luego.")
                print("=" * 60)
                break

            case _:
                # Opción inválida
                print("\nOpción inválida. Por favor, ingrese una opción del 0 al 7.")


# ============================================
# PUNTO DE ENTRADA DEL PROGRAMA
# ============================================
if __name__ == "__main__":
    main()