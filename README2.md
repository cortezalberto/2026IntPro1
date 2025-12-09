# Trabajo Práctico Integrador - Documento 2

## Refactorización con Funciones y Manejo de Excepciones

---

## Enunciado del Ejercicio

En el marco de la asignatura Programación 1, se propone la segunda instancia evaluativa del Trabajo Práctico Integrador. Este ejercicio tiene como finalidad que el estudiante demuestre el dominio de la **modularización mediante funciones** y el **manejo de excepciones** para construir programas más robustos y mejor organizados.

El estudiante deberá **refactorizar el programa desarrollado en el Documento 1**, aplicando ahora una arquitectura basada en funciones donde cada función tiene una responsabilidad clara y bien definida. El comportamiento visible del programa para el usuario final debe ser equivalente al del Documento 1: menú interactivo, carga/actualización de datos, resumen, análisis demográfico y simulación de crecimiento.

La aplicación ahora incorporará **manejo de excepciones** (`try/except`) para controlar errores en el ingreso de datos y en la ejecución del programa, haciendo el sistema más robusto ante entradas inválidas del usuario. Ya no bastará con validar mediante bucles `while`; ahora se debe capturar y manejar elegantemente los errores de conversión de tipos.

El programa debe organizarse en **funciones modulares** que se comunican mediante parámetros y valores de retorno. La función `main()` orquestará todo el flujo del programa, manteniendo el uso obligatorio de `match-case` para el menú principal.

Es fundamental destacar que en esta segunda instancia evaluativa **se habilita el uso de funciones** (`def`), pero se mantienen las restricciones sobre listas, diccionarios y archivos externos. El foco está en la calidad del diseño, la modularización y la robustez del código.

El trabajo deberá entregarse acompañado de un informe escrito donde el estudiante explique las funciones creadas, justifique por qué la versión con funciones es mejor que la del Documento 1, y documente el uso de excepciones con ejemplos explicados.

---

## Historias de Usuario

Las siguientes historias de usuario definen los requisitos funcionales del sistema desde la perspectiva del usuario final, actualizados para reflejar los nuevos requisitos de modularización y manejo de excepciones.

---

### HU-001: Navegación mediante Menú Principal (Actualizada)

**Como** usuario del sistema de análisis demográfico
**Quiero** visualizar un menú con opciones claramente numeradas
**Para** poder seleccionar la funcionalidad que deseo utilizar en cada momento

#### Descripción Detallada

El sistema debe presentar un menú principal interactivo implementado a través de funciones dedicadas. La visualización del menú debe estar encapsulada en una función `mostrar_menu()` y la lectura de opciones en `leer_opcion_menu()`.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-001.1 | El menú se muestra mediante la función `mostrar_menu()` | La función existe y es llamada desde `main()` |
| CA-001.2 | La lectura de opción se realiza mediante `leer_opcion_menu()` | La función existe y retorna la opción seleccionada |
| CA-001.3 | La selección de opciones se implementa con `match-case` dentro de `main()` | El código utiliza `match-case` en la función principal |
| CA-001.4 | Las opciones inválidas muestran un mensaje de error apropiado | Implementado con `case _:` |
| CA-001.5 | La opción "0" finaliza correctamente el programa | El programa termina de forma controlada con `break` |

#### Prioridad
**Alta** - Funcionalidad estructural del sistema

---

### HU-002: Carga de Datos del País con Excepciones

**Como** usuario del sistema
**Quiero** poder ingresar los datos básicos de un país con manejo robusto de errores
**Para** que el sistema no falle cuando ingreso datos incorrectos

#### Descripción Detallada

El usuario debe poder ingresar la información demográfica básica de un país a través de la función `cargar_datos_pais()`. Esta función debe implementar validación con bucles `while` combinados con `try/except` para manejar errores de conversión de tipos.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-002.1 | La carga de datos se realiza mediante `cargar_datos_pais()` | La función existe y retorna una tupla con los datos |
| CA-002.2 | Los errores de conversión (`ValueError`) son capturados | `try/except ValueError` implementado |
| CA-002.3 | Si el usuario ingresa "abc" como población, se muestra error y se vuelve a pedir | No se produce crash, mensaje amigable |
| CA-002.4 | La población debe ser positiva (> 0) | Validación con bucle `while` + excepciones |
| CA-002.5 | La superficie debe ser positiva (> 0) | Validación con bucle `while` + excepciones |
| CA-002.6 | La función retorna `(nombre, poblacion, superficie, continente)` | Tupla de 4 elementos |

#### Ejemplo de Validación con Excepciones

```python
while True:
    try:
        poblacion = int(input("Ingrese población (entero positivo): "))
        if poblacion <= 0:
            print("La población debe ser positiva.")
        else:
            break
    except ValueError:
        print("Error: debe ingresar un número entero.")
```

#### Datos de Prueba

| Escenario | Entrada | Resultado Esperado |
|-----------|---------|-------------------|
| Carga válida | Argentina, 45000000, 2780000, América | Datos retornados como tupla |
| Texto en población | "abc" | Error capturado: "debe ingresar un número entero" |
| Población negativa | -5000000 | Error: "La población debe ser positiva" |
| Float en población | 45000000.5 | Error capturado: "debe ingresar un número entero" |

#### Prioridad
**Alta** - Funcionalidad base con manejo de excepciones

---

### HU-003: Visualización del Resumen mediante Función

**Como** usuario del sistema
**Quiero** ver un resumen completo de los datos del país
**Para** obtener una visión general de la información demográfica

#### Descripción Detallada

El sistema debe mostrar el resumen a través de la función `mostrar_resumen(nombre, poblacion, superficie, continente)`. Esta función recibe los datos como parámetros, calcula la densidad y muestra la información formateada.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-003.1 | El resumen se muestra mediante `mostrar_resumen()` | La función existe y recibe 4 parámetros |
| CA-003.2 | La función calcula y muestra la densidad poblacional | Densidad = población / superficie |
| CA-003.3 | Si los datos son `None`, se muestra mensaje informativo | Verificación de datos cargados |
| CA-003.4 | La función no retorna valor (solo imprime) | Retorno `None` implícito |

#### Prioridad
**Alta** - Funcionalidad esencial de consulta

---

### HU-004: Análisis Demográfico mediante Función

**Como** usuario del sistema
**Quiero** obtener un análisis demográfico completo del país
**Para** conocer las características poblacionales según diferentes criterios

#### Descripción Detallada

El análisis demográfico se realiza mediante la función `analizar_demografia(poblacion, superficie, continente)`. Esta función debe mantener toda la lógica de condicionales del Documento 1 (if simple, if-else, if-elif-else, anidadas).

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-004.1 | El análisis se realiza mediante `analizar_demografia()` | La función existe y recibe 3 parámetros |
| CA-004.2 | Incluye `if` simple (población > 10M) | Condicional simple implementada |
| CA-004.3 | Incluye `if-else` (superficie grande/pequeña) | Condicional alternativa implementada |
| CA-004.4 | Incluye `if-elif-else` (clasificación poblacional) | Condicional múltiple implementada |
| CA-004.5 | Incluye condicionales anidadas (análisis regional) | Condicionales anidadas implementadas |

#### Prioridad
**Alta** - Requerido para demostrar dominio de condicionales

---

### HU-005: Simulación de Crecimiento mediante Función

**Como** usuario del sistema
**Quiero** simular el crecimiento poblacional del país
**Para** proyectar la evolución demográfica según una tasa de crecimiento

#### Descripción Detallada

La simulación se realiza mediante la función `simular_crecimiento(poblacion)`. Esta función solicita años y tasa al usuario (con manejo de excepciones), y ejecuta la simulación con un bucle `for`.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-005.1 | La simulación se realiza mediante `simular_crecimiento()` | La función existe y recibe la población |
| CA-005.2 | Los años se solicitan con validación y excepciones | `try/except` para entrada de años |
| CA-005.3 | La tasa se solicita con validación y excepciones | `try/except` para entrada de tasa |
| CA-005.4 | El crecimiento se simula con bucle `for` | Uso de `for` con `range()` |

#### Prioridad
**Alta** - Requerido para demostrar manejo de excepciones

---

### HU-006: Verificación de Datos No Cargados

**Como** usuario del sistema
**Quiero** recibir un aviso cuando intento operar sin datos cargados
**Para** saber que debo cargar información primero

#### Descripción Detallada

El sistema debe verificar si hay datos cargados antes de ejecutar las opciones 2, 3 y 4. La verificación se realiza mediante condicionales simples que comprueban si las variables son `None`.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-006.1 | Se verifica si los datos son `None` antes de opciones 2, 3, 4 | Verificación implementada |
| CA-006.2 | Se muestra mensaje informativo si no hay datos | Mensaje claro al usuario |

#### Ejemplo de Verificación

```python
# En cada función que requiere datos:
def mostrar_resumen(nombre, poblacion, superficie, continente) -> None:
    if nombre is None:
        print("No hay datos cargados. Use la opción 1.")
        return
    # ... resto del código
```

#### Prioridad
**Media** - Control de flujo y experiencia de usuario

---

## Resumen de Historias de Usuario

| ID | Historia | Prioridad | Conceptos Evaluados |
|----|----------|-----------|---------------------|
| HU-001 | Navegación mediante Menú (funciones) | Alta | Funciones, `match-case` en `main()` |
| HU-002 | Carga de Datos con Excepciones | Alta | `try/except`, `ValueError`, validación |
| HU-003 | Visualización del Resumen (función) | Alta | Parámetros, paso de datos |
| HU-004 | Análisis Demográfico (función) | Alta | Condicionales, encapsulamiento |
| HU-005 | Simulación de Crecimiento (función) | Alta | Bucle `for`, excepciones |
| HU-006 | Verificación de Datos No Cargados | Media | Condicionales, verificación con `None` |

---

## Información Importante

> **Este trabajo es de carácter OBLIGATORIO y debe ser DEFENDIDO ORALMENTE ante el docente.**
>
> La defensa oral es un requisito indispensable para la aprobación. Durante la misma, el estudiante deberá demostrar comprensión total del código, explicar las funciones creadas, justificar las decisiones de diseño y responder preguntas sobre modularización y excepciones.

---

## Índice

1. [Descripción General](#1-descripción-general)
2. [Objetivos de Aprendizaje](#2-objetivos-de-aprendizaje)
3. [Contenidos Evaluados](#3-contenidos-evaluados)
4. [Especificación Técnica del Programa](#4-especificación-técnica-del-programa)
5. [Requisitos de Funciones](#5-requisitos-de-funciones)
6. [Requisitos de Excepciones](#6-requisitos-de-excepciones)
7. [Restricciones y Limitaciones](#7-restricciones-y-limitaciones)
8. [Entregables](#8-entregables)
9. [Criterios de Evaluación](#9-criterios-de-evaluación)
10. [Rúbrica de Corrección](#10-rúbrica-de-corrección)
11. [Defensa Oral](#11-defensa-oral)
12. [Ejemplos de Código](#12-ejemplos-de-código)

---

## 1. Descripción General

Esta segunda instancia evaluativa del Trabajo Práctico Integrador tiene como objetivo verificar que el estudiante domina la **modularización con funciones** y el **manejo de excepciones** en Python.

El programa a desarrollar es una **refactorización del Documento 1**, manteniendo la misma funcionalidad visible para el usuario pero con una arquitectura interna basada en funciones y código robusto ante errores.

### Características del Sistema

- **Refactorización** del Documento 1 (no código nuevo desde cero)
- **Modularización** mediante funciones con responsabilidades claras
- **Manejo de excepciones** para robustez del código
- **Mismo comportamiento** visible para el usuario final
- Mantiene **un país por vez** (sin listas ni diccionarios)

> **Nota:** Este documento constituye la evolución del Documento 1 hacia código de mayor calidad.

---

## 2. Objetivos de Aprendizaje

Al completar este trabajo, el estudiante habrá demostrado solvencia en:

| Competencia | Descripción |
|-------------|-------------|
| **Modularización** | Dividir un programa en funciones coherentes con responsabilidades bien definidas |
| **Parámetros y Retornos** | Utilizar parámetros y valores de retorno correctamente |
| **Función main()** | Implementar un flujo principal de ejecución organizado |
| **Excepciones** | Utilizar `try/except` para manejar errores de conversión y entradas inválidas |
| **Refactorización** | Mantener y mejorar la lógica existente con mejor arquitectura |

---

## 3. Contenidos Evaluados

### 3.1 Funciones

```
- Definición de funciones con `def`
- Parámetros posicionales
- Valores de retorno (return)
- Retorno de múltiples valores (tuplas)
- Documentación con docstrings
- Función main() como punto de entrada
- Patrón if __name__ == "__main__"
```

### 3.2 Manejo de Excepciones

```
- Estructura try/except
- Captura de ValueError
- Mensajes de error amigables
- Excepciones en bucles de validación
```

### 3.3 Estructuras del Documento 1 (Se Mantienen)

| Estructura | Uso en Documento 2 |
|------------|-------------------|
| `match-case` | **OBLIGATORIO** dentro de `main()` |
| Condicionales | Encapsuladas en `analizar_demografia()` |
| `while` | Validación con excepciones |
| `for` | Simulación en `simular_crecimiento()` |

---

## 4. Especificación Técnica del Programa

### 4.1 Archivo de Salida

| Requisito | Descripción |
|-----------|-------------|
| **Nombre sugerido** | `gestor_pais_funciones.py` |
| **Versión Python** | 3.10+ (requerido para `match-case`) |

### 4.2 Estructura del Programa

```
┌─────────────────────────────────────────────────────────────────┐
│                    ESTRUCTURA DEL PROGRAMA                       │
├─────────────────────────────────────────────────────────────────┤
│  def mostrar_menu() -> None                                      │
│  def leer_opcion_menu() -> str                                   │
│  def cargar_datos_pais() -> tuple                                │
│  def mostrar_resumen(nombre, poblacion, superficie, continente)  │
│  def analizar_demografia(poblacion, superficie, continente)      │
│  def simular_crecimiento(poblacion) -> None                      │
├─────────────────────────────────────────────────────────────────┤
│  def main() -> None                                              │
│      - Inicializa variables como None                            │
│      - while True:                                               │
│          - mostrar_menu()                                        │
│          - opcion = leer_opcion_menu()                           │
│          - match opcion:                                         │
│              case "1": cargar_datos_pais()                       │
│              case "2": mostrar_resumen()                         │
│              case "3": analizar_demografia()                     │
│              case "4": simular_crecimiento()                     │
│              case "0": break                                     │
│              case _: mensaje error                               │
├─────────────────────────────────────────────────────────────────┤
│  if __name__ == "__main__":                                      │
│      main()                                                      │
└─────────────────────────────────────────────────────────────────┘
```

---

## 5. Requisitos de Funciones

### 5.1 Funciones Obligatorias

| Función | Retorno | Descripción |
|---------|---------|-------------|
| `mostrar_menu()` | `None` | Muestra el menú principal en pantalla |
| `leer_opcion_menu()` | `str` | Lee la opción del usuario y la devuelve |
| `cargar_datos_pais()` | `tuple` | Solicita datos con validación y excepciones, retorna tupla |
| `mostrar_resumen(...)` | `None` | Calcula densidad y muestra información |
| `analizar_demografia(...)` | `None` | Reproduce lógica de condicionales del Doc. 1 |
| `simular_crecimiento(...)` | `None` | Pide años/tasa, simula con `for` |
| `main()` | `None` | Orquesta todo el programa |

### 5.2 Requisitos de cada Función

#### `mostrar_menu() -> None`
```python
def mostrar_menu() -> None:
    """Muestra el menú principal en pantalla."""
    print("===== MENÚ PRINCIPAL =====")
    print("1. Cargar/Actualizar datos del país")
    print("2. Mostrar resumen")
    print("3. Analizar situación demográfica")
    print("4. Simular crecimiento poblacional")
    print("0. Salir")
    print("==========================")
```

#### `leer_opcion_menu() -> str`
```python
def leer_opcion_menu() -> str:
    """Lee la opción del usuario y la retorna."""
    return input("Ingrese una opción: ")
```

#### `cargar_datos_pais() -> tuple`
```python
def cargar_datos_pais() -> tuple:
    """
    Solicita los datos del país al usuario con validación.

    Returns:
        tuple: (nombre, poblacion, superficie, continente)
    """
    # Implementación con try/except
    ...
    return (nombre, poblacion, superficie, continente)
```

#### `mostrar_resumen(nombre, poblacion, superficie, continente) -> None`
```python
def mostrar_resumen(nombre, poblacion, superficie, continente) -> None:
    """
    Muestra el resumen del país y calcula la densidad poblacional.

    Args:
        nombre: Nombre del país
        poblacion: Cantidad de habitantes
        superficie: Extensión en km²
        continente: Continente al que pertenece
    """
    ...
```

#### `analizar_demografia(poblacion, superficie, continente) -> None`
```python
def analizar_demografia(poblacion, superficie, continente) -> None:
    """
    Realiza el análisis demográfico con todas las condicionales.

    Incluye: if simple, if-else, if-elif-else, condicionales anidadas.
    """
    ...
```

#### `simular_crecimiento(poblacion) -> None`
```python
def simular_crecimiento(poblacion) -> None:
    """
    Simula el crecimiento poblacional a lo largo de varios años.

    Args:
        poblacion: Población inicial para la simulación
    """
    # Solicitar años y tasa con try/except
    # Bucle for para simulación
    ...
```

---

## 6. Requisitos de Excepciones

### 6.1 Puntos Obligatorios de Manejo de Excepciones

| Ubicación | Excepción | Propósito |
|-----------|-----------|-----------|
| Lectura de población | `ValueError` | Capturar cuando se ingresa texto en lugar de número |
| Lectura de superficie | `ValueError` | Capturar conversión fallida a `float` |
| Lectura de años | `ValueError` | Capturar entrada no numérica |
| Lectura de tasa | `ValueError` | Capturar entrada no numérica |

### 6.2 Patrón de Validación con Excepciones

```python
while True:
    try:
        valor = int(input("Ingrese un número: "))
        if valor <= 0:
            print("El valor debe ser positivo.")
        else:
            break
    except ValueError:
        print("Error: debe ingresar un número entero válido.")
```

### 6.3 Excepción General en main() (Recomendado)

```python
try:
    main()
except Exception as e:
    print("Ocurrió un error inesperado:", e)
```

---

## 7. Restricciones y Limitaciones

### Elementos NO PERMITIDOS en este Documento 2:

| Elemento | Razón |
|----------|-------|
| **Listas** | Se evaluará en TPI final |
| **Diccionarios** | Se evaluará en TPI final |
| **Archivos CSV o de texto** | Se evaluará en TPI final |
| **Librerías externas** | Excepto `math` si fuera necesario |

### Elementos PERMITIDOS:

```
✓ Funciones propias (def) - OBLIGATORIO
✓ try/except para manejo de excepciones - OBLIGATORIO
✓ Variables simples (str, int, float, bool)
✓ Tuplas para retorno múltiple
✓ Estructuras secuenciales
✓ Condicionales (if, if-else, if-elif-else, anidadas, match-case)
✓ Repetitivas (while, for)
✓ Operadores aritméticos, relacionales y lógicos
✓ Funciones incorporadas (input, print, int, float, str, range)
✓ Formateo de strings (f-strings)
✓ Docstrings para documentación
✓ Type hints (opcional pero recomendado)
```

---

## 8. Entregables

### 8.1 Archivo de Código Fuente

| Requisito | Descripción |
|-----------|-------------|
| **Formato** | Archivo `.py` |
| **Nombre sugerido** | `gestor_pais_funciones.py` |
| **Codificación** | UTF-8 |
| **Ejecución** | Debe ejecutarse sin errores |

### 8.2 Informe Escrito

**Extensión:** 2-3 páginas

**Contenido obligatorio:**

#### A. Explicación de Funciones Creadas

Para cada función, documentar:

| Aspecto | Descripción |
|---------|-------------|
| **Nombre** | Nombre de la función |
| **Propósito** | Qué hace la función |
| **Parámetros** | Qué recibe y de qué tipo |
| **Valor de retorno** | Qué devuelve |

#### B. Justificación de la Refactorización

- ¿Por qué la versión con funciones es mejor que la del Documento 1?
- ¿Qué ventajas aporta la modularización?
- ¿Cómo mejora la mantenibilidad del código?

#### C. Ejemplos de Uso de try/except

Copiar y explicar al menos 2 ejemplos de código donde se use `try/except`:
- Dónde se ubica en el código
- Qué error captura
- Qué mensaje muestra al usuario

#### D. Capturas de Pantalla

| Captura | Descripción |
|---------|-------------|
| **Menú funcionando** | Muestra del menú principal |
| **Manejo de errores** | Ingresando "abc" donde se espera número |
| **Ejecución completa** | Todas las opciones del menú funcionando |

---

## 9. Criterios de Evaluación

### Tabla de Ponderación

| Criterio | Peso | Descripción |
|----------|------|-------------|
| **Modularización** | 30% | Uso adecuado de funciones, cohesión y bajo acoplamiento |
| **Manejo de excepciones** | 20% | Uso de `try/except` en entradas y puntos críticos |
| **Parámetros y retornos** | 15% | Correcto paso de datos entre funciones |
| **Conservación de la lógica del Doc. 1** | 15% | El programa mantiene o mejora la funcionalidad anterior |
| **Uso de match-case en el menú** | 10% | Integración correcta dentro de la estructura con funciones |
| **Documentación y estilo** | 10% | Docstrings, comentarios, legibilidad |
| **TOTAL** | **100%** | |

---

## 10. Rúbrica de Corrección

### 10.1 Modularización (30%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 30 | Todas las funciones con responsabilidad única, alta cohesión, bajo acoplamiento |
| **Muy Bueno** | 24-29 | Funciones bien definidas con mínimas mejoras posibles |
| **Bueno** | 18-23 | Mayoría de funciones correctas, alguna mezcla de responsabilidades |
| **Regular** | 10-17 | Funciones presentes pero mal organizadas |
| **Insuficiente** | 0-9 | Sin modularización o código monolítico |

### 10.2 Manejo de Excepciones (20%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 20 | `try/except` en todas las entradas numéricas, mensajes claros |
| **Muy Bueno** | 16-19 | Excepciones en la mayoría de puntos críticos |
| **Bueno** | 12-15 | Excepciones básicas implementadas |
| **Regular** | 6-11 | Algunas excepciones, faltan casos importantes |
| **Insuficiente** | 0-5 | Sin manejo de excepciones o incorrecto |

### 10.3 Parámetros y Retornos (15%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 15 | Paso de datos correcto, retornos apropiados, sin variables globales |
| **Muy Bueno** | 12-14 | Parámetros y retornos correctos con mínimos desvíos |
| **Bueno** | 9-11 | Mayoría de funciones con parámetros correctos |
| **Regular** | 5-8 | Uso parcial de parámetros, algunas variables globales |
| **Insuficiente** | 0-4 | Dependencia excesiva de variables globales |

### 10.4 Conservación de Lógica (15%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 15 | Toda la funcionalidad del Doc. 1 presente y mejorada |
| **Muy Bueno** | 12-14 | Funcionalidad completa con mínimas diferencias |
| **Bueno** | 9-11 | Mayoría de funcionalidades presentes |
| **Regular** | 5-8 | Faltan algunas funcionalidades |
| **Insuficiente** | 0-4 | Funcionalidad muy incompleta |

### 10.5 Uso de Match-Case (10%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 10 | `match-case` correcto dentro de `main()`, todos los casos |
| **Muy Bueno** | 8-9 | Match-case correcto con mínimos desvíos |
| **Bueno** | 6-7 | Match-case funcional |
| **Regular** | 3-5 | Match-case con errores |
| **Insuficiente** | 0-2 | No usa match-case o está fuera de main() |

### 10.6 Documentación y Estilo (10%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 10 | Docstrings en todas las funciones, código legible, bien comentado |
| **Muy Bueno** | 8-9 | Buena documentación con pequeñas omisiones |
| **Bueno** | 6-7 | Documentación básica presente |
| **Regular** | 3-5 | Poca documentación |
| **Insuficiente** | 0-2 | Sin documentación |

---

## 11. Defensa Oral

### Importancia

> **La defensa oral es OBLIGATORIA e INDISPENSABLE para la aprobación del trabajo.**

### Aspectos Evaluados en la Defensa

| Aspecto | Descripción |
|---------|-------------|
| **Comprensión de funciones** | Explicar qué hace cada función, sus parámetros y retornos |
| **Manejo de excepciones** | Explicar dónde y por qué usa `try/except` |
| **Decisiones de diseño** | Justificar la modularización elegida |
| **Comparación con Doc. 1** | Explicar las mejoras respecto a la versión anterior |
| **Modificaciones en vivo** | Realizar cambios solicitados por el docente |

### Preguntas Frecuentes en la Defensa

1. ¿Qué es una función y cuáles creaste en tu programa?
2. ¿Por qué separaste el código en funciones?
3. ¿Qué parámetros recibe `cargar_datos_pais()` y qué retorna?
4. ¿Qué es una excepción y cómo las manejaste?
5. ¿Qué pasa si el usuario ingresa "abc" como población?
6. ¿Cuál es la diferencia entre `ValueError` y otras excepciones?
7. ¿Por qué `main()` es importante?
8. ¿Qué hace `if __name__ == "__main__"`?
9. ¿Cómo mejoró el código respecto al Documento 1?
10. ¿Qué pasaría si quito el `try/except`? (modificación en vivo)

### Consejos para la Defensa

```
✓ Entender el propósito de cada función
✓ Saber explicar el flujo de datos entre funciones
✓ Conocer qué errores captura cada try/except
✓ Poder justificar las decisiones de diseño
✓ Ser capaz de modificar el código en vivo
✓ Comparar con la versión del Documento 1
```

---

## 12. Ejemplos de Código

### Estructura General del Programa

```python
# ============================================
# TRABAJO PRÁCTICO INTEGRADOR - DOCUMENTO 2
# Refactorización con Funciones y Excepciones
# ============================================


def mostrar_menu() -> None:
    """Muestra el menú principal en pantalla."""
    print("\n===== MENÚ PRINCIPAL =====")
    print("1. Cargar/Actualizar datos del país")
    print("2. Mostrar resumen")
    print("3. Analizar situación demográfica")
    print("4. Simular crecimiento poblacional")
    print("0. Salir")
    print("==========================")


def leer_opcion_menu() -> str:
    """Lee y retorna la opción seleccionada por el usuario."""
    return input("Ingrese una opción: ")


def cargar_datos_pais() -> tuple:
    """
    Solicita los datos del país al usuario con validación.

    Returns:
        tuple: (nombre, poblacion, superficie, continente)
    """
    print("\n--- CARGA DE DATOS ---")

    nombre = input("Ingrese el nombre del país: ")

    # Población con validación y excepciones
    while True:
        try:
            poblacion = int(input("Ingrese la población: "))
            if poblacion <= 0:
                print("Error: La población debe ser positiva.")
            else:
                break
        except ValueError:
            print("Error: Debe ingresar un número entero.")

    # Superficie con validación y excepciones
    while True:
        try:
            superficie = float(input("Ingrese la superficie en km²: "))
            if superficie <= 0:
                print("Error: La superficie debe ser positiva.")
            else:
                break
        except ValueError:
            print("Error: Debe ingresar un número válido.")

    continente = input("Ingrese el continente: ")

    print("✓ Datos cargados correctamente.")
    return (nombre, poblacion, superficie, continente)


def mostrar_resumen(nombre, poblacion, superficie, continente) -> None:
    """Muestra el resumen del país y calcula la densidad."""
    if nombre is None:
        print("No hay datos cargados. Use la opción 1.")
        return

    densidad = poblacion / superficie

    print("\n--- RESUMEN DEL PAÍS ---")
    print(f"País:       {nombre}")
    print(f"Población:  {poblacion:,} habitantes")
    print(f"Superficie: {superficie:,.2f} km²")
    print(f"Continente: {continente}")
    print(f"Densidad:   {densidad:.2f} hab/km²")


def analizar_demografia(poblacion, superficie, continente) -> None:
    """Realiza el análisis demográfico con todas las condicionales."""
    if poblacion is None:
        print("No hay datos cargados. Use la opción 1.")
        return

    print("\n--- ANÁLISIS DEMOGRÁFICO ---")

    # IF Simple
    if poblacion > 10000000:
        print("→ El país tiene más de 10 millones de habitantes.")

    # IF-ELSE
    if superficie > 1000000:
        print("→ País de superficie grande.")
    else:
        print("→ País de superficie pequeña.")

    # IF-ELIF-ELSE
    if poblacion > 50000000:
        print("→ Clasificación: MUY POBLADO")
    elif poblacion >= 10000000:
        print("→ Clasificación: POBLACIÓN MEDIA")
    else:
        print("→ Clasificación: POCA POBLACIÓN")

    # Condicionales anidadas
    if continente.lower() == "américa":
        if poblacion > 30000000:
            print("→ País grande dentro de América.")
        else:
            print("→ País mediano o pequeño dentro de América.")
    else:
        print("→ Análisis no regionalizado.")


def simular_crecimiento(poblacion) -> None:
    """Simula el crecimiento poblacional a lo largo de varios años."""
    if poblacion is None:
        print("No hay datos cargados. Use la opción 1.")
        return

    print("\n--- SIMULACIÓN DE CRECIMIENTO ---")

    # Años con validación y excepciones
    while True:
        try:
            anios = int(input("Cantidad de años a simular: "))
            if anios <= 0:
                print("Error: Debe ser un número positivo.")
            else:
                break
        except ValueError:
            print("Error: Debe ingresar un número entero.")

    # Tasa con validación y excepciones
    while True:
        try:
            tasa = float(input("Tasa de crecimiento anual (%): "))
            break
        except ValueError:
            print("Error: Debe ingresar un número válido.")

    # Simulación con for
    poblacion_proyectada = poblacion
    print(f"\nPoblación inicial: {poblacion:,}")
    print(f"Tasa de crecimiento: {tasa}%\n")

    for anio in range(1, anios + 1):
        poblacion_proyectada = poblacion_proyectada * (1 + tasa / 100)
        print(f"Año {anio}: {poblacion_proyectada:,.0f} habitantes")

    crecimiento = poblacion_proyectada - poblacion
    print(f"\nCrecimiento total: {crecimiento:,.0f} habitantes")


def main() -> None:
    """Función principal que orquesta el programa."""
    nombre_pais = None
    poblacion = None
    superficie = None
    continente = None

    print("=" * 50)
    print("  SISTEMA DE ANÁLISIS DEMOGRÁFICO DE PAÍSES")
    print("  Documento 2 - Versión con Funciones")
    print("=" * 50)

    while True:
        mostrar_menu()
        opcion = leer_opcion_menu()

        match opcion:
            case "1":
                nombre_pais, poblacion, superficie, continente = cargar_datos_pais()
            case "2":
                mostrar_resumen(nombre_pais, poblacion, superficie, continente)
            case "3":
                analizar_demografia(poblacion, superficie, continente)
            case "4":
                simular_crecimiento(poblacion)
            case "0":
                print("\n¡Gracias por usar el sistema! Hasta luego.")
                break
            case _:
                print("Opción inválida. Intente nuevamente.")


# --- Punto de entrada ---
if __name__ == "__main__":
    main()
```

---

## Información de Contacto

Para consultas sobre este trabajo práctico, comunicarse con el docente a cargo durante los horarios de clase o por los canales oficiales de la cátedra.

---

**Cátedra de Programación 1 - Año 2026**

*Documento generado para uso académico - Segunda Iteración*