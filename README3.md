# Trabajo Práctico Integrador - Documento 3 (Final)

## Sistema de Gestión de Datos de Países en Python

### Listas – Listas Paralelas – Diccionarios – Archivos CSV – Filtros – Ordenamientos – Estadísticas

---

## Enunciado del Ejercicio

En el marco de la asignatura Programación 1, se propone el **Trabajo Práctico Integrador Final**. Este ejercicio tiene como finalidad que el estudiante demuestre la integración de **todos los contenidos desarrollados en la materia**: variables, secuenciales, condicionales, estructuras repetitivas, menú interactivo, funciones y modularización, manejo de excepciones, **listas, listas paralelas sincronizadas y diccionarios**, lectura desde archivo CSV, búsquedas, filtros, ordenamientos y cálculo de estadísticas.

El estudiante deberá construir un **sistema completo de gestión de datos de países**, capaz de leer información desde un archivo CSV y almacenarla utilizando **tres enfoques diferentes de estructuras de datos**:

1. **Listas simples**: Una lista por cada atributo del país
2. **Listas paralelas sincronizadas**: Múltiples listas relacionadas por índice común
3. **Diccionario acumulador**: Para conteos y estadísticas agrupadas

El programa debe demostrar el dominio de estas estructuras mediante operaciones de alta, búsqueda, filtrado, ordenamiento y estadísticas. El estudiante debe comprender cuándo y por qué usar cada tipo de estructura.

El menú principal del programa debe implementarse obligatoriamente utilizando la estructura `match-case`, y todas las operaciones deben manejar adecuadamente los casos donde no haya datos cargados o se produzcan errores en las entradas del usuario.

El trabajo deberá entregarse acompañado de un informe escrito, un repositorio GitHub con el código y archivo CSV, y un video tutorial explicativo del sistema.

---

## Estructuras de Datos del Trabajo

### Concepto 1: Listas Simples

Una **lista** es una estructura de datos que permite almacenar múltiples elementos de forma ordenada y accesible por índice.

```python
# Lista de nombres de países
nombres = ["Argentina", "Brasil", "Chile"]

# Acceso por índice
print(nombres[0])  # Argentina
print(nombres[1])  # Brasil

# Agregar elemento
nombres.append("México")

# Recorrer con for
for nombre in nombres:
    print(nombre)

# Cantidad de elementos
cantidad = len(nombres)
```

### Concepto 2: Listas Paralelas Sincronizadas

Las **listas paralelas** son múltiples listas donde los elementos en la misma posición (índice) corresponden al mismo registro. Se mantienen "sincronizadas" porque el índice `i` en todas las listas representa la misma entidad.

```python
# Listas paralelas para países
nombres = ["Argentina", "Brasil", "Chile"]
poblaciones = [45376763, 212559417, 19116201]
superficies = [2780400, 8515767, 756102]
continentes = ["América", "América", "América"]

# El índice 0 corresponde a Argentina en TODAS las listas
# El índice 1 corresponde a Brasil en TODAS las listas
# El índice 2 corresponde a Chile en TODAS las listas

# Mostrar datos de Argentina (índice 0)
print(f"País: {nombres[0]}")
print(f"Población: {poblaciones[0]}")
print(f"Superficie: {superficies[0]}")
print(f"Continente: {continentes[0]}")

# Agregar un nuevo país (DEBE agregarse a TODAS las listas)
nombres.append("México")
poblaciones.append(128932753)
superficies.append(1964375)
continentes.append("América")

# Recorrer con índice
for i in range(len(nombres)):
    print(f"{nombres[i]}: {poblaciones[i]} habitantes")
```

**Importancia de la sincronización:**
- Si se agrega un elemento a una lista, DEBE agregarse a todas
- Si se elimina un elemento, DEBE eliminarse de todas en el mismo índice
- Si se intercambian elementos (ordenamiento), DEBE intercambiarse en todas las listas

### Concepto 3: Diccionarios

Un **diccionario** es una estructura de datos que almacena pares clave-valor. En este trabajo se usa principalmente como **acumulador** para conteos y estadísticas.

```python
# Diccionario para contar países por continente
conteo_continentes = {}

# Agregar o incrementar conteo
continente = "América"
if continente in conteo_continentes:
    conteo_continentes[continente] = conteo_continentes[continente] + 1
else:
    conteo_continentes[continente] = 1

# Resultado: {"América": 1}

# Recorrer diccionario
for clave in conteo_continentes:
    valor = conteo_continentes[clave]
    print(f"{clave}: {valor} países")
```

---

## Historias de Usuario

Las siguientes historias de usuario definen los requisitos funcionales del sistema desde la perspectiva del usuario final. Cada historia especifica los criterios de aceptación que deben cumplirse para considerar la funcionalidad como completada.

---

### HU-001: Navegación mediante Menú Principal

**Como** usuario del sistema de gestión de países
**Quiero** visualizar un menú con opciones claramente numeradas
**Para** poder seleccionar la funcionalidad que deseo utilizar en cada momento

#### Descripción Detallada

El sistema debe presentar un menú principal interactivo implementado a través de funciones dedicadas. El menú debe mostrar todas las opciones disponibles y procesar la selección del usuario mediante `match-case`.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-001.1 | El menú muestra todas las opciones disponibles (1-7) y la opción de salir (0) | El usuario puede ver claramente todas las opciones |
| CA-001.2 | El menú se repite automáticamente después de ejecutar cualquier opción | Tras completar una operación, el menú vuelve a mostrarse |
| CA-001.3 | La selección de opciones se implementa con `match-case` | El código utiliza `match-case` en `main()` |
| CA-001.4 | Las opciones inválidas muestran un mensaje de error apropiado | Implementado con `case _:` |
| CA-001.5 | La opción "0" finaliza correctamente el programa | El programa termina con mensaje de despedida |

#### Estructura del Menú

```
===== MENÚ PRINCIPAL =====
1. Cargar datos desde CSV
2. Agregar un país
3. Mostrar todos los países
4. Buscar país por nombre
5. Filtrar países
6. Ordenar países
7. Mostrar estadísticas
0. Salir
==========================
```

#### Prioridad
**Alta** - Funcionalidad estructural del sistema

---

### HU-002: Carga de Datos desde Archivo CSV

**Como** usuario del sistema
**Quiero** poder cargar datos de países desde un archivo CSV
**Para** trabajar con información estructurada de múltiples países

#### Descripción Detallada

El sistema debe leer un archivo CSV con formato específico y almacenar cada campo en su **lista paralela correspondiente**. Debe manejar errores de archivo inexistente, formato incorrecto y datos inválidos.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-002.1 | Se lee el archivo CSV usando `with open(...)` | Uso correcto de context manager |
| CA-002.2 | Cada campo se almacena en su lista correspondiente | nombres, poblaciones, superficies, continentes |
| CA-002.3 | Los campos numéricos se convierten a enteros | `int()` aplicado a población y superficie |
| CA-002.4 | Se captura `FileNotFoundError` si el archivo no existe | Mensaje amigable al usuario |
| CA-002.5 | Se captura `ValueError` si hay datos inválidos | Mensaje indicando la fila problemática |
| CA-002.6 | Se captura `IndexError` si faltan campos | Mensaje indicando la fila problemática |
| CA-002.7 | Se informa la cantidad de países cargados | Mensaje: "Se cargaron X países correctamente" |

#### Formato del Archivo CSV

```csv
nombre,poblacion,superficie,continente
Argentina,45376763,2780400,América
Japón,125800000,377975,Asia
Alemania,83200000,357386,Europa
```

#### Ejemplo de Implementación

```python
# Listas paralelas globales
nombres = []
poblaciones = []
superficies = []
continentes = []

def cargar_csv(ruta_archivo):
    """Carga datos desde CSV a las listas paralelas."""
    global nombres, poblaciones, superficies, continentes

    # Reiniciar todas las listas
    nombres = []
    poblaciones = []
    superficies = []
    continentes = []

    try:
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            # Saltar encabezado
            archivo.readline()

            numero_linea = 1
            for linea in archivo:
                numero_linea = numero_linea + 1
                try:
                    campos = linea.strip().split(",")

                    # Agregar a CADA lista paralela
                    nombres.append(campos[0])
                    poblaciones.append(int(campos[1]))
                    superficies.append(int(campos[2]))
                    continentes.append(campos[3])

                except (ValueError, IndexError):
                    print(f"Advertencia: Error en línea {numero_linea}, omitida.")

        print(f"Se cargaron {len(nombres)} países correctamente.")
        return len(nombres)

    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{ruta_archivo}'")
        return 0
```

#### Prioridad
**Alta** - Funcionalidad base para todas las demás operaciones

---

### HU-003: Agregar un País Manualmente

**Como** usuario del sistema
**Quiero** poder agregar un nuevo país ingresando los datos manualmente
**Para** completar la información del sistema con países adicionales

#### Descripción Detallada

El usuario debe poder ingresar todos los datos de un país (nombre, población, superficie, continente), con validación de datos numéricos mediante excepciones. El nuevo país se agrega a **todas las listas paralelas**.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-003.1 | Se solicita nombre, población, superficie y continente | Prompts claros para cada campo |
| CA-003.2 | Población y superficie se validan como enteros positivos | `try/except ValueError` + validación > 0 |
| CA-003.3 | Se agrega el dato a CADA lista paralela | `nombres.append()`, `poblaciones.append()`, etc. |
| CA-003.4 | Se confirma la operación al usuario | "País agregado correctamente" |

#### Ejemplo de Implementación

```python
def agregar_pais():
    """Solicita datos y agrega un país a las listas paralelas."""
    print("\n--- AGREGAR PAÍS ---")

    nombre = input("Nombre del país: ")

    # Validar población
    while True:
        try:
            poblacion = int(input("Población: "))
            if poblacion <= 0:
                print("Error: La población debe ser positiva.")
            else:
                break
        except ValueError:
            print("Error: Debe ingresar un número entero.")

    # Validar superficie
    while True:
        try:
            superficie = int(input("Superficie (km²): "))
            if superficie <= 0:
                print("Error: La superficie debe ser positiva.")
            else:
                break
        except ValueError:
            print("Error: Debe ingresar un número entero.")

    continente = input("Continente: ")

    # Agregar a TODAS las listas paralelas (CRÍTICO)
    nombres.append(nombre)
    poblaciones.append(poblacion)
    superficies.append(superficie)
    continentes.append(continente)

    print(f"País '{nombre}' agregado correctamente.")
```

#### Prioridad
**Alta** - Permite agregar datos sin archivo CSV

---

### HU-004: Mostrar Todos los Países

**Como** usuario del sistema
**Quiero** ver la lista completa de países cargados
**Para** verificar qué información está disponible en el sistema

#### Descripción Detallada

El sistema debe mostrar todos los países almacenados, recorriendo las listas paralelas con un índice común.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-004.1 | Se muestran todos los países con su información | Nombre, población, superficie, continente |
| CA-004.2 | Se usa un bucle for con range para recorrer por índice | `for i in range(len(nombres)):` |
| CA-004.3 | Se muestra mensaje si no hay países cargados | "No hay países cargados" |

#### Ejemplo de Implementación

```python
def mostrar_todos_los_paises():
    """Muestra todos los países recorriendo las listas paralelas."""
    if len(nombres) == 0:
        print("No hay países cargados.")
        return

    print("\n--- LISTA DE PAÍSES ---")
    print(f"Total: {len(nombres)} países\n")

    # Recorrer usando índice (IMPORTANTE para listas paralelas)
    for i in range(len(nombres)):
        print(f"{i + 1}. {nombres[i]}")
        print(f"   Población: {poblaciones[i]:,} habitantes")
        print(f"   Superficie: {superficies[i]:,} km²")
        print(f"   Continente: {continentes[i]}")
        print()
```

#### Prioridad
**Alta** - Funcionalidad esencial de consulta

---

### HU-005: Buscar País por Nombre

**Como** usuario del sistema
**Quiero** poder buscar países por su nombre
**Para** encontrar información específica rápidamente

#### Descripción Detallada

El sistema debe permitir búsquedas flexibles: coincidencia parcial e ignorando mayúsculas/minúsculas. Debe devolver todos los países cuyo nombre contenga el texto buscado.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-005.1 | Se permite coincidencia parcial | "arg" encuentra "Argentina" |
| CA-005.2 | Se ignoran mayúsculas/minúsculas | Uso de `.lower()` |
| CA-005.3 | Se muestran todos los países que coinciden | Lista de resultados |
| CA-005.4 | Se muestra mensaje si no hay coincidencias | "No se encontraron países" |

#### Ejemplo de Implementación

```python
def buscar_pais(texto):
    """Busca países cuyo nombre contenga el texto."""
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
```

#### Prioridad
**Alta** - Funcionalidad esencial de consulta

---

### HU-006: Filtrar Países por Criterios

**Como** usuario del sistema
**Quiero** poder filtrar países según diferentes criterios
**Para** obtener subconjuntos específicos de información

#### Descripción Detallada

El sistema debe ofrecer tres tipos de filtros: por continente, por rango de población, y por rango de superficie. El usuario elige el tipo de filtro y proporciona los parámetros.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-006.1 | Filtro por continente disponible | Mostrar solo países de un continente |
| CA-006.2 | Filtro por rango de población disponible | Entre mínimo y máximo |
| CA-006.3 | Filtro por rango de superficie disponible | Entre mínimo y máximo |
| CA-006.4 | Se muestra mensaje si no hay coincidencias | "No se encontraron países" |

#### Ejemplo de Implementación

```python
def filtrar_por_continente(continente_buscar):
    """Filtra países por continente."""
    continente_lower = continente_buscar.lower()
    encontrados = 0

    print(f"\n--- Países de {continente_buscar} ---")

    for i in range(len(nombres)):
        if continentes[i].lower() == continente_lower:
            print(f"- {nombres[i]}: {poblaciones[i]:,} hab.")
            encontrados = encontrados + 1

    if encontrados == 0:
        print("No se encontraron países.")

def filtrar_por_poblacion(minimo, maximo):
    """Filtra países por rango de población."""
    encontrados = 0

    print(f"\n--- Países con población entre {minimo:,} y {maximo:,} ---")

    for i in range(len(nombres)):
        if minimo <= poblaciones[i] <= maximo:
            print(f"- {nombres[i]}: {poblaciones[i]:,} hab.")
            encontrados = encontrados + 1

    if encontrados == 0:
        print("No se encontraron países en ese rango.")
```

#### Prioridad
**Alta** - Funcionalidad de análisis de datos

---

### HU-007: Ordenar Países (Algoritmo Burbuja)

**Como** usuario del sistema
**Quiero** poder ordenar la lista de países por diferentes criterios
**Para** visualizar la información de manera organizada

#### Descripción Detallada

El sistema debe permitir ordenar por nombre, población o superficie, tanto en orden ascendente como descendente. **CRÍTICO:** Al usar listas paralelas, cuando se intercambian elementos durante el ordenamiento, **DEBE intercambiarse en TODAS las listas** para mantener la sincronización.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-007.1 | Ordenamiento por nombre disponible | Alfabético A-Z o Z-A |
| CA-007.2 | Ordenamiento por población disponible | Menor a mayor o mayor a menor |
| CA-007.3 | Ordenamiento por superficie disponible | Menor a mayor o mayor a menor |
| CA-007.4 | Se usa algoritmo burbuja con bucles `for` | Dos bucles anidados |
| CA-007.5 | Al intercambiar, se intercambia en TODAS las listas | Mantener sincronización |

#### Ejemplo de Implementación (CRÍTICO)

```python
def ordenar_por_poblacion(ascendente=True):
    """
    Ordena las listas paralelas por población usando burbuja.

    IMPORTANTE: Al intercambiar, se debe intercambiar en TODAS las listas
    para mantener la sincronización.
    """
    n = len(nombres)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            # Determinar si debe intercambiar
            if ascendente:
                debe_intercambiar = poblaciones[j] > poblaciones[j + 1]
            else:
                debe_intercambiar = poblaciones[j] < poblaciones[j + 1]

            if debe_intercambiar:
                # CRÍTICO: Intercambiar en TODAS las listas paralelas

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


def ordenar_por_nombre(ascendente=True):
    """Ordena las listas paralelas por nombre usando burbuja."""
    n = len(nombres)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if ascendente:
                debe_intercambiar = nombres[j].lower() > nombres[j + 1].lower()
            else:
                debe_intercambiar = nombres[j].lower() < nombres[j + 1].lower()

            if debe_intercambiar:
                # Intercambiar en TODAS las listas
                aux = nombres[j]
                nombres[j] = nombres[j + 1]
                nombres[j + 1] = aux

                aux = poblaciones[j]
                poblaciones[j] = poblaciones[j + 1]
                poblaciones[j + 1] = aux

                aux = superficies[j]
                superficies[j] = superficies[j + 1]
                superficies[j + 1] = aux

                aux = continentes[j]
                continentes[j] = continentes[j + 1]
                continentes[j + 1] = aux
```

#### Por Qué es Crítico el Intercambio en Todas las Listas

```
ANTES del intercambio (datos sincronizados):
  Índice 0: Argentina - 45376763 - 2780400 - América
  Índice 1: Brasil    - 212559417 - 8515767 - América

Si solo intercambiamos poblaciones (INCORRECTO):
  Índice 0: Argentina - 212559417 - 2780400 - América  ← ERROR: Argentina NO tiene 212M
  Índice 1: Brasil    - 45376763  - 8515767 - América  ← ERROR: Brasil NO tiene 45M

Si intercambiamos en TODAS las listas (CORRECTO):
  Índice 0: Brasil    - 212559417 - 8515767 - América  ← CORRECTO
  Índice 1: Argentina - 45376763  - 2780400 - América  ← CORRECTO
```

#### Prioridad
**Alta** - Funcionalidad de análisis de datos

---

### HU-008: Mostrar Estadísticas con Diccionario Acumulador

**Como** usuario del sistema
**Quiero** ver estadísticas generales de los países cargados
**Para** obtener una visión general de los datos

#### Descripción Detallada

El sistema debe calcular y mostrar: país con mayor y menor población, promedios de población y superficie, y **cantidad de países por continente usando un diccionario acumulador**.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-008.1 | Muestra país con mayor población | Búsqueda lineal con `for` |
| CA-008.2 | Muestra país con menor población | Búsqueda lineal con `for` |
| CA-008.3 | Calcula promedio de población | Suma con `for` / cantidad |
| CA-008.4 | Calcula promedio de superficie | Suma con `for` / cantidad |
| CA-008.5 | Cuenta países por continente usando diccionario | Diccionario acumulador |
| CA-008.6 | Maneja caso sin datos cargados | Mensaje apropiado |

#### Ejemplo de Implementación - Búsqueda de Máximo

```python
def obtener_pais_mayor_poblacion():
    """Encuentra el país con mayor población."""
    if len(nombres) == 0:
        return None

    indice_mayor = 0

    for i in range(len(nombres)):
        if poblaciones[i] > poblaciones[indice_mayor]:
            indice_mayor = i

    # Retornar el índice para acceder a todas las listas
    return indice_mayor
```

#### Ejemplo de Implementación - Diccionario Acumulador

```python
def contar_paises_por_continente():
    """
    Cuenta la cantidad de países por continente usando un diccionario.

    El diccionario actúa como "acumulador" donde:
    - La clave es el nombre del continente
    - El valor es el contador de países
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


def mostrar_estadisticas():
    """Muestra todas las estadísticas."""
    if len(nombres) == 0:
        print("No hay datos para mostrar estadísticas.")
        return

    print("\n===== ESTADÍSTICAS =====")
    print(f"Total de países: {len(nombres)}")

    # Mayor y menor población
    indice_mayor = obtener_pais_mayor_poblacion()
    indice_menor = obtener_pais_menor_poblacion()

    print(f"\nPaís con mayor población: {nombres[indice_mayor]} ({poblaciones[indice_mayor]:,} hab.)")
    print(f"País con menor población: {nombres[indice_menor]} ({poblaciones[indice_menor]:,} hab.)")

    # Promedios
    suma_poblacion = 0
    suma_superficie = 0
    for i in range(len(nombres)):
        suma_poblacion = suma_poblacion + poblaciones[i]
        suma_superficie = suma_superficie + superficies[i]

    promedio_pob = suma_poblacion / len(nombres)
    promedio_sup = suma_superficie / len(nombres)

    print(f"\nPromedio de población: {promedio_pob:,.0f} habitantes")
    print(f"Promedio de superficie: {promedio_sup:,.0f} km²")

    # Países por continente (usando diccionario)
    conteo = contar_paises_por_continente()

    print("\nPaíses por continente:")
    for continente in conteo:
        cantidad = conteo[continente]
        print(f"  - {continente}: {cantidad}")

    print("========================")
```

#### Prioridad
**Alta** - Funcionalidad de análisis y reportes

---

### HU-009: Validación de Datos No Cargados

**Como** usuario del sistema
**Quiero** recibir un aviso cuando intento operar sin datos cargados
**Para** saber que debo cargar información primero

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-009.1 | Todas las operaciones verifican si hay datos | `if len(nombres) == 0:` |
| CA-009.2 | Se muestra mensaje informativo | "No hay países cargados. Use la opción 1." |
| CA-009.3 | El programa continúa su ejecución normal | Se vuelve a mostrar el menú |

#### Prioridad
**Media** - Control de flujo y experiencia de usuario

---

## Resumen de Historias de Usuario

| ID | Historia | Prioridad | Conceptos Evaluados |
|----|----------|-----------|---------------------|
| HU-001 | Navegación mediante Menú Principal | Alta | `match-case`, funciones, bucle principal |
| HU-002 | Carga de Datos desde CSV | Alta | Archivos, listas paralelas, excepciones |
| HU-003 | Agregar un País | Alta | Listas paralelas, `append()`, validación |
| HU-004 | Mostrar Todos los Países | Alta | Recorrido con índice, `range()` |
| HU-005 | Buscar País por Nombre | Alta | Búsqueda parcial, strings |
| HU-006 | Filtrar Países | Alta | Filtros con condicionales |
| HU-007 | Ordenar Países | Alta | Burbuja, intercambio sincronizado |
| HU-008 | Mostrar Estadísticas | Alta | Diccionario acumulador, promedios |
| HU-009 | Validación de Datos | Media | Condicionales, control de flujo |

---

## Información Importante

> **Este trabajo es de carácter OBLIGATORIO y debe ser DEFENDIDO ORALMENTE ante el docente.**
>
> La defensa oral es un requisito indispensable para la aprobación. Durante la misma, el estudiante deberá demostrar comprensión total del código, explicar las estructuras de datos utilizadas (listas, listas paralelas, diccionarios), las funciones creadas, el manejo de archivos y excepciones, y responder preguntas sobre las decisiones de diseño.

---

## Índice

1. [Descripción General](#1-descripción-general)
2. [Objetivos de Aprendizaje](#2-objetivos-de-aprendizaje)
3. [Contenidos Evaluados](#3-contenidos-evaluados)
4. [Especificación Técnica del Programa](#4-especificación-técnica-del-programa)
5. [Requisitos de Funciones](#5-requisitos-de-funciones)
6. [Estructura de Datos](#6-estructura-de-datos)
7. [Restricciones y Limitaciones](#7-restricciones-y-limitaciones)
8. [Entregables](#8-entregables)
9. [Criterios de Evaluación](#9-criterios-de-evaluación)
10. [Rúbrica de Corrección](#10-rúbrica-de-corrección)
11. [Defensa Oral](#11-defensa-oral)
12. [Ejemplos de Código Completo](#12-ejemplos-de-código-completo)

---

## 1. Descripción General

Este Trabajo Práctico Integrador Final tiene como objetivo verificar que el estudiante domina **todos los contenidos de Programación 1**: desde variables simples hasta estructuras de datos complejas, pasando por funciones, excepciones y manejo de archivos.

El programa a desarrollar es un **sistema completo de gestión de datos de países** que:

- Lee información desde un **archivo CSV**
- Almacena los datos en **listas paralelas sincronizadas**
- Usa **diccionarios como acumuladores** para estadísticas
- Permite operaciones de **alta, búsqueda, filtrado y ordenamiento**
- Genera **estadísticas** a partir del dataset

### Características del Sistema

- Trabaja con **múltiples países** (listas paralelas)
- Lee datos desde **archivo CSV externo**
- Implementa **menú interactivo robusto** con `match-case`
- **Modularización completa** mediante funciones
- **Manejo exhaustivo de excepciones**

> **Nota:** Este documento constituye la integración final de los Documentos 1 y 2, incorporando listas paralelas, diccionarios y archivos CSV.

---

## 2. Objetivos de Aprendizaje

Al completar este trabajo, el estudiante habrá demostrado solvencia en:

| Competencia | Descripción |
|-------------|-------------|
| **Listas** | Crear, modificar, recorrer listas con `append()`, `len()`, índices |
| **Listas Paralelas** | Gestionar múltiples listas sincronizadas por índice común |
| **Diccionarios** | Usar diccionarios como acumuladores para conteos |
| **Archivos CSV** | Leer y procesar información desde archivos de texto |
| **Funciones** | Modularizar código con funciones bien definidas |
| **Excepciones** | Manejar errores de forma robusta y amigable |
| **Algoritmos** | Implementar búsquedas, filtros y ordenamiento burbuja |

---

## 3. Contenidos Evaluados

### 3.1 Listas

```
- Creación de listas vacías: lista = []
- Agregar elementos: lista.append(elemento)
- Acceso por índice: lista[i]
- Recorrido con for e índice: for i in range(len(lista)):
- Cantidad de elementos: len(lista)
- Intercambio de elementos (para ordenamiento)
```

### 3.2 Listas Paralelas Sincronizadas

```
- Concepto: múltiples listas donde el índice i representa la misma entidad
- Sincronización en append(): agregar a TODAS las listas
- Sincronización en intercambio: intercambiar en TODAS las listas
- Recorrido unificado: usar el mismo índice para todas
```

### 3.3 Diccionarios

```
- Creación: diccionario = {}
- Agregar/modificar: diccionario[clave] = valor
- Verificar existencia: if clave in diccionario:
- Recorrido: for clave in diccionario:
- Uso como acumulador: incrementar valores
```

### 3.4 Archivos CSV

```
- Apertura con with open(..., encoding="utf-8")
- Lectura línea por línea con for
- Saltar encabezado con readline()
- Separar campos con split(",")
- Limpiar espacios con strip()
- Conversión de tipos (int)
```

### 3.5 Algoritmo de Ordenamiento Burbuja

```
- Dos bucles for anidados
- Comparación de elementos adyacentes
- Intercambio con variable auxiliar
- CRÍTICO: intercambiar en TODAS las listas paralelas
```

### 3.6 Estructuras del Documento 1 y 2 (Se Mantienen)

| Estructura | Uso en Documento 3 |
|------------|-------------------|
| `match-case` | **OBLIGATORIO** dentro de `main()` |
| Condicionales | En validaciones y filtros |
| `while` | Validación con excepciones |
| `for` | Recorrido de listas, ordenamientos |
| `try/except` | Manejo de errores de archivo y conversión |
| Funciones | **OBLIGATORIO** para toda la lógica |

---

## 4. Especificación Técnica del Programa

### 4.1 Archivo de Salida

| Requisito | Descripción |
|-----------|-------------|
| **Nombre sugerido** | `gestor_paises_tpi.py` |
| **Versión Python** | 3.10+ (requerido para `match-case`) |
| **Codificación** | UTF-8 |

### 4.2 Variables Globales (Listas Paralelas)

```python
# ============================================
# LISTAS PARALELAS GLOBALES
# Todas las listas deben mantenerse sincronizadas:
# El índice i representa el mismo país en TODAS las listas
# ============================================

nombres = []      # Lista de strings con nombres de países
poblaciones = []  # Lista de enteros con población
superficies = []  # Lista de enteros con superficie en km²
continentes = []  # Lista de strings con continente
```

### 4.3 Estructura del Programa

```
┌─────────────────────────────────────────────────────────────────────┐
│                    ESTRUCTURA DEL PROGRAMA                           │
├─────────────────────────────────────────────────────────────────────┤
│  # Variables globales (listas paralelas)                             │
│  nombres = []                                                        │
│  poblaciones = []                                                    │
│  superficies = []                                                    │
│  continentes = []                                                    │
├─────────────────────────────────────────────────────────────────────┤
│  def cargar_csv(ruta_archivo) -> int                                │
│  def agregar_pais() -> None                                         │
│  def mostrar_todos_los_paises() -> None                             │
│  def buscar_pais(texto) -> None                                     │
│  def filtrar_por_continente(continente) -> None                     │
│  def filtrar_por_poblacion(minimo, maximo) -> None                  │
│  def filtrar_por_superficie(minimo, maximo) -> None                 │
│  def ordenar_por_nombre(ascendente) -> None                         │
│  def ordenar_por_poblacion(ascendente) -> None                      │
│  def ordenar_por_superficie(ascendente) -> None                     │
│  def obtener_indice_mayor_poblacion() -> int                        │
│  def obtener_indice_menor_poblacion() -> int                        │
│  def contar_paises_por_continente() -> dict                         │
│  def mostrar_estadisticas() -> None                                 │
│  def mostrar_menu() -> None                                         │
│  def leer_opcion() -> str                                           │
├─────────────────────────────────────────────────────────────────────┤
│  def main() -> None                                                  │
│      while True:                                                     │
│          mostrar_menu()                                              │
│          opcion = leer_opcion()                                      │
│          match opcion:                                               │
│              case "1": cargar_csv()                                  │
│              case "2": agregar_pais()                                │
│              case "3": mostrar_todos_los_paises()                    │
│              case "4": buscar_pais()                                 │
│              case "5": filtrar_paises()                              │
│              case "6": ordenar_paises()                              │
│              case "7": mostrar_estadisticas()                        │
│              case "0": break                                         │
│              case _: mensaje error                                   │
├─────────────────────────────────────────────────────────────────────┤
│  if __name__ == "__main__":                                          │
│      main()                                                          │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 5. Requisitos de Funciones

### 5.1 Funciones Obligatorias

| Función | Retorno | Descripción |
|---------|---------|-------------|
| `cargar_csv(ruta)` | `int` | Lee CSV y retorna cantidad de países cargados |
| `agregar_pais()` | `None` | Solicita datos y agrega a las listas paralelas |
| `mostrar_todos_los_paises()` | `None` | Muestra todos los países |
| `buscar_pais(texto)` | `None` | Busca y muestra países que coinciden |
| `filtrar_por_continente(cont)` | `None` | Filtra y muestra por continente |
| `filtrar_por_poblacion(min, max)` | `None` | Filtra y muestra por rango de población |
| `ordenar_por_poblacion(asc)` | `None` | Ordena las listas paralelas por población |
| `ordenar_por_nombre(asc)` | `None` | Ordena las listas paralelas por nombre |
| `contar_paises_por_continente()` | `dict` | Retorna diccionario con conteo |
| `mostrar_estadisticas()` | `None` | Muestra estadísticas completas |
| `mostrar_menu()` | `None` | Muestra el menú principal |
| `leer_opcion()` | `str` | Lee la opción del usuario |
| `main()` | `None` | Orquesta todo el programa |

### 5.2 Funciones Auxiliares Sugeridas

| Función | Propósito |
|---------|-----------|
| `obtener_indice_mayor_poblacion()` | Retorna índice del país con mayor población |
| `obtener_indice_menor_poblacion()` | Retorna índice del país con menor población |
| `mostrar_pais_por_indice(i)` | Muestra información del país en índice i |
| `validar_entero_positivo(mensaje)` | Solicita y valida un entero > 0 |

---

## 6. Estructura de Datos

### 6.1 Listas Paralelas (Estructura Principal)

```python
# Las cuatro listas representan la misma colección de países
# El índice i en cualquier lista corresponde al mismo país

nombres = ["Argentina", "Brasil", "Japón"]
poblaciones = [45376763, 212559417, 125800000]
superficies = [2780400, 8515767, 377975]
continentes = ["América", "América", "Asia"]

# Índice 0: Argentina - 45376763 - 2780400 - América
# Índice 1: Brasil - 212559417 - 8515767 - América
# Índice 2: Japón - 125800000 - 377975 - Asia
```

### 6.2 Diccionario Acumulador (Para Estadísticas)

```python
# Diccionario para contar países por continente
conteo = {
    "América": 2,
    "Asia": 1
}
```

### 6.3 Archivo CSV de Entrada

```csv
nombre,poblacion,superficie,continente
Argentina,45376763,2780400,América
Brasil,212559417,8515767,América
Chile,19116201,756102,América
Japón,125800000,377975,Asia
Alemania,83200000,357386,Europa
```

---

## 7. Restricciones y Limitaciones

### Elementos NO PERMITIDOS:

| Elemento | Razón |
|----------|-------|
| **Programación Orientada a Objetos** | No se utilizan clases |
| **Librerías externas** | Solo librería estándar |
| **Módulos separados** | Todo en un único archivo .py |
| **Funciones lambda** | No se utilizan expresiones lambda |
| **List comprehension** | Usar bucles for tradicionales |
| **sorted() con key** | Usar algoritmo burbuja propio |
| **max() / min() con key** | Usar búsqueda lineal con for |

### Elementos PERMITIDOS y OBLIGATORIOS:

```
✓ Listas - OBLIGATORIO
✓ Listas paralelas sincronizadas - OBLIGATORIO
✓ Diccionarios (como acumuladores) - OBLIGATORIO
✓ Lectura de archivos CSV - OBLIGATORIO
✓ Funciones propias (def) - OBLIGATORIO
✓ try/except para manejo de excepciones - OBLIGATORIO
✓ match-case para el menú - OBLIGATORIO
✓ Algoritmo burbuja con bucles for - OBLIGATORIO
✓ Variables simples (str, int, float, bool)
✓ Tuplas para retornos múltiples (opcional)
✓ Estructuras secuenciales
✓ Condicionales (if, if-else, if-elif-else, anidadas)
✓ Repetitivas (while, for)
✓ Operadores aritméticos, relacionales y lógicos
✓ Funciones incorporadas (input, print, int, float, str, range, len)
✓ Formateo de strings (f-strings)
✓ Docstrings para documentación
✓ Type hints (opcional pero recomendado)
```

---

## 8. Entregables

### 8.1 Carpeta Digital

| Elemento | Descripción |
|----------|-------------|
| **Código Python** | Archivo `gestor_paises_tpi.py` funcional |
| **Archivo CSV** | Dataset de países utilizado para pruebas |
| **Informe teórico** | 4-6 páginas con contenido obligatorio |

### 8.2 Informe Teórico (4-6 páginas)

**Contenido obligatorio:**

#### A. Introducción al Problema
- Descripción del sistema desarrollado
- Objetivos del proyecto

#### B. Explicación de Estructuras de Datos
- **Qué es una lista** y cómo la usé
- **Qué son las listas paralelas** y por qué las elegí
- **Qué es un diccionario** y cómo lo usé como acumulador
- **Por qué elegí listas paralelas** en lugar de otra estructura

#### C. Explicación de Funciones
- Para cada función: nombre, propósito, parámetros, retorno
- Justificación de la modularización

#### D. Explicación de Excepciones
- Dónde se usan y qué errores capturan
- Por qué mejoran la robustez del programa

#### E. Explicación del Ordenamiento
- Cómo funciona el algoritmo burbuja
- **Por qué es crítico intercambiar en TODAS las listas paralelas**

#### F. Diagrama de Flujo del Sistema
- Flujo general del menú
- Flujo de al menos una funcionalidad compleja

#### G. Capturas de Pantalla

| Captura | Descripción |
|---------|-------------|
| Carga desde CSV | Mostrando lectura exitosa |
| Alta de país | Mostrando validación |
| Búsqueda | Mostrando resultados |
| Filtros | Mostrando cada tipo de filtro |
| Ordenamiento | Mostrando lista ordenada |
| Estadísticas | Mostrando todos los cálculos |

### 8.3 Repositorio GitHub

| Elemento | Descripción |
|----------|-------------|
| **Código completo** | Archivo .py |
| **Archivo CSV** | Dataset de prueba |
| **README** | Descripción, instrucciones, ejemplos |

### 8.4 Video Tutorial (10-15 minutos)

| Sección | Contenido |
|---------|-----------|
| **Introducción** | Explicación del problema y objetivos |
| **Estructura** | Recorrido del código y funciones |
| **Demostración** | Ejecución de todas las opciones del menú |
| **Conclusiones** | Aprendizajes y reflexiones |

---

## 9. Criterios de Evaluación

### Tabla de Ponderación

| Criterio | Peso | Descripción |
|----------|------|-------------|
| **Correcta carga y manejo del CSV** | 10% | Lectura de archivo, conversión de datos, manejo de errores |
| **Uso de listas paralelas** | 20% | Estructura correcta, sincronización, operaciones |
| **Uso de diccionarios** | 10% | Diccionario acumulador para estadísticas |
| **Modularización con funciones** | 15% | Funciones bien definidas, responsabilidades claras |
| **Manejo de excepciones** | 10% | `try/except` en puntos críticos, mensajes claros |
| **Filtros y búsquedas** | 10% | Implementación correcta con bucles `for` |
| **Ordenamiento con intercambio sincronizado** | 10% | Burbuja correcto, intercambio en TODAS las listas |
| **Estadísticas** | 5% | Cálculos correctos, presentación adecuada |
| **Calidad del código** | 5% | Legibilidad, docstrings, estilo |
| **Documentación escrita** | 5% | Informe completo y claro |
| **TOTAL** | **100%** | |

---

## 10. Rúbrica de Corrección

### 10.1 Carga y Manejo del CSV (10%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 10 | Lectura correcta, manejo de errores completo, datos convertidos |
| **Muy Bueno** | 8-9 | Lectura correcta con manejo básico de errores |
| **Bueno** | 6-7 | Lectura funcional con problemas menores |
| **Regular** | 3-5 | Lectura parcial o errores no manejados |
| **Insuficiente** | 0-2 | No lee CSV o errores graves |

### 10.2 Uso de Listas Paralelas (20%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 20 | Listas paralelas correctas, sincronización perfecta en todas las operaciones |
| **Muy Bueno** | 16-19 | Buen uso con mínimos problemas de sincronización |
| **Bueno** | 12-15 | Uso adecuado pero con algunos problemas |
| **Regular** | 6-11 | Problemas de sincronización evidentes |
| **Insuficiente** | 0-5 | No usa listas paralelas o están desincronizadas |

### 10.3 Uso de Diccionarios (10%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 10 | Diccionario acumulador correcto para conteo por continente |
| **Muy Bueno** | 8-9 | Diccionario correcto con mínimos ajustes |
| **Bueno** | 6-7 | Uso funcional pero mejorable |
| **Regular** | 3-5 | Uso parcial o incorrecto |
| **Insuficiente** | 0-2 | No usa diccionarios |

### 10.4 Modularización con Funciones (15%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 15 | Todas las funciones con responsabilidad única, bien documentadas |
| **Muy Bueno** | 12-14 | Funciones correctas con mínimos ajustes |
| **Bueno** | 9-11 | Mayoría de funciones correctas |
| **Regular** | 5-8 | Funciones presentes pero mal organizadas |
| **Insuficiente** | 0-4 | Sin modularización adecuada |

### 10.5 Manejo de Excepciones (10%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 10 | `try/except` en todos los puntos críticos |
| **Muy Bueno** | 8-9 | Excepciones en mayoría de casos |
| **Bueno** | 6-7 | Excepciones básicas implementadas |
| **Regular** | 3-5 | Algunas excepciones faltantes |
| **Insuficiente** | 0-2 | Sin manejo de excepciones |

### 10.6 Filtros y Búsquedas (10%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 10 | Todos los filtros implementados correctamente |
| **Muy Bueno** | 8-9 | Filtros correctos con mínimos ajustes |
| **Bueno** | 6-7 | Mayoría implementados |
| **Regular** | 3-5 | Implementación parcial |
| **Insuficiente** | 0-2 | Faltan o incorrectos |

### 10.7 Ordenamiento con Intercambio Sincronizado (10%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 10 | Burbuja correcto, intercambio en TODAS las listas |
| **Muy Bueno** | 8-9 | Ordenamiento correcto con intercambio casi completo |
| **Bueno** | 6-7 | Ordenamiento funcional pero con problemas de sincronización |
| **Regular** | 3-5 | Ordenamiento parcial o sin sincronización |
| **Insuficiente** | 0-2 | Ordenamiento incorrecto o ausente |

### 10.8 Estadísticas (5%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 5 | Todas las estadísticas correctas y bien presentadas |
| **Muy Bueno** | 4 | Estadísticas correctas con presentación adecuada |
| **Bueno** | 3 | Mayoría de estadísticas correctas |
| **Regular** | 2 | Estadísticas parciales |
| **Insuficiente** | 0-1 | Sin estadísticas o incorrectas |

### 10.9 Calidad del Código (5%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 5 | Código limpio, docstrings, estilo consistente |
| **Muy Bueno** | 4 | Buen código con pequeñas mejoras posibles |
| **Bueno** | 3 | Código legible pero mejorable |
| **Regular** | 2 | Problemas de legibilidad |
| **Insuficiente** | 0-1 | Código desordenado |

### 10.10 Documentación Escrita (5%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 5 | Informe completo, claro, bien estructurado |
| **Muy Bueno** | 4 | Informe completo con pequeñas omisiones |
| **Bueno** | 3 | Informe adecuado |
| **Regular** | 2 | Informe incompleto |
| **Insuficiente** | 0-1 | Sin informe o muy incompleto |

---

## 11. Defensa Oral

### Importancia

> **La defensa oral es OBLIGATORIA e INDISPENSABLE para la aprobación del trabajo.**

### Aspectos Evaluados en la Defensa

| Aspecto | Descripción |
|---------|-------------|
| **Comprensión de listas** | Explicar qué es una lista, cómo funciona, operaciones básicas |
| **Comprensión de listas paralelas** | Explicar qué son, por qué se sincronizan, cómo se mantienen |
| **Comprensión de diccionarios** | Explicar qué es, cómo se usa como acumulador |
| **Manejo de archivos** | Explicar lectura de CSV y manejo de errores |
| **Comprensión de funciones** | Explicar cada función, parámetros y retornos |
| **Algoritmo de ordenamiento** | Explicar burbuja paso a paso, por qué intercambiar en todas las listas |
| **Decisiones de diseño** | Justificar la arquitectura elegida |
| **Modificaciones en vivo** | Realizar cambios solicitados por el docente |

### Preguntas Frecuentes en la Defensa

1. ¿Qué es una lista? ¿Cómo se agrega un elemento?
2. ¿Qué son las listas paralelas? ¿Por qué se llaman "sincronizadas"?
3. ¿Qué pasa si agrego un país solo a la lista de nombres pero no a las demás?
4. ¿Qué es un diccionario? ¿Cómo lo usaste como acumulador?
5. ¿Cómo se lee un archivo CSV línea por línea?
6. ¿Por qué usaste `strip()` y `split(",")` al leer el CSV?
7. ¿Qué excepciones manejaste y por qué?
8. ¿Cómo funciona el algoritmo de ordenamiento burbuja?
9. **¿Por qué es CRÍTICO intercambiar en TODAS las listas al ordenar?**
10. ¿Qué pasaría si solo intercambiaras en la lista de poblaciones al ordenar por población?
11. ¿Cómo contaste los países por continente usando diccionario?
12. Modificá el código para agregar un filtro por densidad poblacional (en vivo)

### Consejos para la Defensa

```
✓ Entender qué son listas, listas paralelas y diccionarios
✓ Saber explicar por qué las listas paralelas deben estar sincronizadas
✓ Poder explicar el algoritmo burbuja paso a paso
✓ Entender por qué el intercambio debe hacerse en TODAS las listas
✓ Saber explicar el diccionario acumulador
✓ Conocer cómo funciona la lectura de archivos CSV
✓ Entender qué errores captura cada try/except
✓ Ser capaz de modificar el código en vivo
✓ Practicar la explicación del flujo completo del programa
```

---

## 12. Ejemplos de Código Completo

### Estructura General del Programa

```python
# ============================================
# TRABAJO PRÁCTICO INTEGRADOR FINAL
# Sistema de Gestión de Datos de Países
# Usando Listas Paralelas y Diccionarios
# ============================================

# ============================================
# LISTAS PARALELAS GLOBALES
# El índice i representa el mismo país en TODAS las listas
# ============================================
nombres = []
poblaciones = []
superficies = []
continentes = []


def cargar_csv(ruta_archivo: str) -> int:
    """
    Lee un archivo CSV y carga los datos en las listas paralelas.

    Args:
        ruta_archivo: Ruta al archivo CSV

    Returns:
        int: Cantidad de países cargados
    """
    global nombres, poblaciones, superficies, continentes

    # Reiniciar TODAS las listas
    nombres = []
    poblaciones = []
    superficies = []
    continentes = []

    try:
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            # Saltar encabezado
            archivo.readline()

            numero_linea = 1
            for linea in archivo:
                numero_linea = numero_linea + 1
                try:
                    campos = linea.strip().split(",")

                    # Agregar a CADA lista paralela
                    nombres.append(campos[0])
                    poblaciones.append(int(campos[1]))
                    superficies.append(int(campos[2]))
                    continentes.append(campos[3])

                except (ValueError, IndexError):
                    print(f"Advertencia: Error en línea {numero_linea}, omitida.")

        print(f"Se cargaron {len(nombres)} países correctamente.")
        return len(nombres)

    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{ruta_archivo}'")
        return 0


def agregar_pais() -> None:
    """Solicita datos al usuario y agrega un país a las listas paralelas."""
    print("\n--- AGREGAR PAÍS ---")

    nombre = input("Nombre del país: ")

    # Validar población
    while True:
        try:
            poblacion = int(input("Población: "))
            if poblacion <= 0:
                print("Error: La población debe ser positiva.")
            else:
                break
        except ValueError:
            print("Error: Debe ingresar un número entero.")

    # Validar superficie
    while True:
        try:
            superficie = int(input("Superficie (km²): "))
            if superficie <= 0:
                print("Error: La superficie debe ser positiva.")
            else:
                break
        except ValueError:
            print("Error: Debe ingresar un número entero.")

    continente = input("Continente: ")

    # CRÍTICO: Agregar a TODAS las listas paralelas
    nombres.append(nombre)
    poblaciones.append(poblacion)
    superficies.append(superficie)
    continentes.append(continente)

    print(f"País '{nombre}' agregado correctamente.")


def mostrar_todos_los_paises() -> None:
    """Muestra todos los países recorriendo las listas paralelas."""
    if len(nombres) == 0:
        print("No hay países cargados.")
        return

    print("\n--- LISTA DE PAÍSES ---")
    print(f"Total: {len(nombres)} países\n")

    # Recorrer usando índice común
    for i in range(len(nombres)):
        print(f"{i + 1}. {nombres[i]}")
        print(f"   Población: {poblaciones[i]:,} habitantes")
        print(f"   Superficie: {superficies[i]:,} km²")
        print(f"   Continente: {continentes[i]}")
        print()


def buscar_pais(texto: str) -> None:
    """Busca países cuyo nombre contenga el texto (case-insensitive)."""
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
    """Filtra y muestra países por continente."""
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
        print(f"\nTotal: {encontrados} países")


def filtrar_por_poblacion(minimo: int, maximo: int) -> None:
    """Filtra y muestra países por rango de población."""
    encontrados = 0

    print(f"\n--- Países con población entre {minimo:,} y {maximo:,} ---")

    for i in range(len(nombres)):
        if minimo <= poblaciones[i] <= maximo:
            print(f"- {nombres[i]}: {poblaciones[i]:,} habitantes")
            encontrados = encontrados + 1

    if encontrados == 0:
        print("No se encontraron países en ese rango.")
    else:
        print(f"\nTotal: {encontrados} países")


def ordenar_por_poblacion(ascendente: bool = True) -> None:
    """
    Ordena las listas paralelas por población usando algoritmo burbuja.

    CRÍTICO: Al intercambiar, se debe intercambiar en TODAS las listas
    para mantener la sincronización.

    Args:
        ascendente: True para menor a mayor, False para mayor a menor
    """
    n = len(nombres)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            # Determinar si debe intercambiar
            if ascendente:
                debe_intercambiar = poblaciones[j] > poblaciones[j + 1]
            else:
                debe_intercambiar = poblaciones[j] < poblaciones[j + 1]

            if debe_intercambiar:
                # CRÍTICO: Intercambiar en TODAS las listas paralelas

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


def ordenar_por_nombre(ascendente: bool = True) -> None:
    """Ordena las listas paralelas por nombre usando algoritmo burbuja."""
    n = len(nombres)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if ascendente:
                debe_intercambiar = nombres[j].lower() > nombres[j + 1].lower()
            else:
                debe_intercambiar = nombres[j].lower() < nombres[j + 1].lower()

            if debe_intercambiar:
                # Intercambiar en TODAS las listas
                aux = nombres[j]
                nombres[j] = nombres[j + 1]
                nombres[j + 1] = aux

                aux = poblaciones[j]
                poblaciones[j] = poblaciones[j + 1]
                poblaciones[j + 1] = aux

                aux = superficies[j]
                superficies[j] = superficies[j + 1]
                superficies[j + 1] = aux

                aux = continentes[j]
                continentes[j] = continentes[j + 1]
                continentes[j + 1] = aux


def obtener_indice_mayor_poblacion() -> int:
    """
    Encuentra el índice del país con mayor población.

    Returns:
        int: Índice del país con mayor población, o -1 si no hay datos
    """
    if len(nombres) == 0:
        return -1

    indice_mayor = 0

    for i in range(len(nombres)):
        if poblaciones[i] > poblaciones[indice_mayor]:
            indice_mayor = i

    return indice_mayor


def obtener_indice_menor_poblacion() -> int:
    """
    Encuentra el índice del país con menor población.

    Returns:
        int: Índice del país con menor población, o -1 si no hay datos
    """
    if len(nombres) == 0:
        return -1

    indice_menor = 0

    for i in range(len(nombres)):
        if poblaciones[i] < poblaciones[indice_menor]:
            indice_menor = i

    return indice_menor


def contar_paises_por_continente() -> dict:
    """
    Cuenta la cantidad de países por continente usando un diccionario acumulador.

    Returns:
        dict: Diccionario {continente: cantidad}
    """
    conteo = {}

    for i in range(len(continentes)):
        continente = continentes[i]

        if continente in conteo:
            conteo[continente] = conteo[continente] + 1
        else:
            conteo[continente] = 1

    return conteo


def mostrar_estadisticas() -> None:
    """Calcula y muestra estadísticas de los países cargados."""
    if len(nombres) == 0:
        print("No hay datos para mostrar estadísticas.")
        return

    print("\n===== ESTADÍSTICAS =====")
    print(f"Total de países: {len(nombres)}")

    # Mayor y menor población
    indice_mayor = obtener_indice_mayor_poblacion()
    indice_menor = obtener_indice_menor_poblacion()

    print(f"\nPaís con mayor población: {nombres[indice_mayor]} ({poblaciones[indice_mayor]:,} hab.)")
    print(f"País con menor población: {nombres[indice_menor]} ({poblaciones[indice_menor]:,} hab.)")

    # Promedios
    suma_poblacion = 0
    suma_superficie = 0
    for i in range(len(nombres)):
        suma_poblacion = suma_poblacion + poblaciones[i]
        suma_superficie = suma_superficie + superficies[i]

    promedio_pob = suma_poblacion / len(nombres)
    promedio_sup = suma_superficie / len(nombres)

    print(f"\nPromedio de población: {promedio_pob:,.0f} habitantes")
    print(f"Promedio de superficie: {promedio_sup:,.0f} km²")

    # Países por continente (usando diccionario acumulador)
    conteo = contar_paises_por_continente()

    print("\nPaíses por continente:")
    for continente in conteo:
        cantidad = conteo[continente]
        print(f"  - {continente}: {cantidad}")

    print("========================")


def mostrar_menu() -> None:
    """Muestra el menú principal."""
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
    """Lee la opción seleccionada por el usuario."""
    return input("Ingrese una opción: ")


def main() -> None:
    """Función principal que orquesta el programa."""
    print("=" * 50)
    print("  SISTEMA DE GESTIÓN DE DATOS DE PAÍSES")
    print("  Trabajo Práctico Integrador Final")
    print("  Usando Listas Paralelas y Diccionarios")
    print("=" * 50)

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        match opcion:
            case "1":
                ruta = input("Ingrese la ruta del archivo CSV: ")
                cargar_csv(ruta)

            case "2":
                agregar_pais()

            case "3":
                mostrar_todos_los_paises()

            case "4":
                if len(nombres) == 0:
                    print("No hay países cargados.")
                else:
                    texto = input("Texto a buscar: ")
                    buscar_pais(texto)

            case "5":
                if len(nombres) == 0:
                    print("No hay países cargados.")
                else:
                    print("\n--- FILTRAR PAÍSES ---")
                    print("A. Por continente")
                    print("B. Por rango de población")
                    print("C. Por rango de superficie")
                    filtro = input("Seleccione opción: ").upper()

                    if filtro == "A":
                        continente = input("Ingrese el continente: ")
                        filtrar_por_continente(continente)
                    elif filtro == "B":
                        try:
                            minimo = int(input("Población mínima: "))
                            maximo = int(input("Población máxima: "))
                            filtrar_por_poblacion(minimo, maximo)
                        except ValueError:
                            print("Error: Debe ingresar números válidos.")
                    elif filtro == "C":
                        try:
                            minimo = int(input("Superficie mínima: "))
                            maximo = int(input("Superficie máxima: "))
                            # Implementar filtrar_por_superficie similar
                            print("Filtro por superficie implementar...")
                        except ValueError:
                            print("Error: Debe ingresar números válidos.")
                    else:
                        print("Opción inválida.")

            case "6":
                if len(nombres) == 0:
                    print("No hay países cargados.")
                else:
                    print("\n--- ORDENAR PAÍSES ---")
                    print("1. Por nombre")
                    print("2. Por población")
                    print("3. Por superficie")
                    criterio = input("Seleccione criterio: ")
                    orden = input("¿Ascendente (A) o Descendente (D)? ").upper()
                    ascendente = (orden == "A")

                    if criterio == "1":
                        ordenar_por_nombre(ascendente)
                    elif criterio == "2":
                        ordenar_por_poblacion(ascendente)
                    elif criterio == "3":
                        # Implementar ordenar_por_superficie similar
                        print("Ordenar por superficie implementar...")
                    else:
                        print("Criterio inválido.")

                    print("\nLista ordenada:")
                    mostrar_todos_los_paises()

            case "7":
                mostrar_estadisticas()

            case "0":
                print("\n¡Gracias por usar el sistema! Hasta luego.")
                break

            case _:
                print("Opción inválida. Intente nuevamente.")


# --- Punto de entrada ---
if __name__ == "__main__":
    main()
```

### Ejemplo de Archivo CSV

```csv
nombre,poblacion,superficie,continente
Argentina,45376763,2780400,América
Brasil,212559417,8515767,América
Chile,19116201,756102,América
Colombia,50882891,1141748,América
México,128932753,1964375,América
Perú,32971854,1285216,América
Japón,125800000,377975,Asia
China,1402112000,9596961,Asia
India,1380004385,3287263,Asia
Alemania,83200000,357386,Europa
Francia,67390000,643801,Europa
España,47351567,505990,Europa
Italia,60317116,301340,Europa
Australia,25687041,7692024,Oceanía
Egipto,102334404,1002450,África
```

---

## Conceptos Clave para la Defensa

### ¿Por qué Listas Paralelas?

Las listas paralelas permiten almacenar múltiples atributos de una entidad (país) manteniendo la relación entre ellos mediante el índice. Son una alternativa a usar diccionarios o clases cuando se quiere mantener el código simple y demostrar comprensión del concepto de sincronización.

### ¿Por qué es Crítico el Intercambio Sincronizado?

Si al ordenar solo se intercambian los elementos de una lista (ej: poblaciones), los datos quedan **desincronizados** y el índice ya no representa la misma entidad en todas las listas. Esto genera **datos corruptos**.

### ¿Por qué Diccionario como Acumulador?

El diccionario permite agrupar y contar elementos por categoría de forma eficiente. Es la estructura ideal para responder preguntas como "¿cuántos países hay por continente?".

---

## Información de Contacto

Para consultas sobre este trabajo práctico, comunicarse con el docente a cargo durante los horarios de clase o por los canales oficiales de la cátedra.

---

**Cátedra de Programación 1 - Año 2026**

*Documento generado para uso académico - Trabajo Práctico Integrador Final*