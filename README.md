# Trabajo Práctico Integrador - Documento 1

## Fundamentos de Programación en Python

---

## Enunciado del Ejercicio

En el marco de la asignatura Programación 1, se propone el desarrollo de un sistema interactivo de análisis demográfico de países como primera instancia evaluativa del Trabajo Práctico Integrador. Este ejercicio tiene como finalidad que el estudiante demuestre el dominio de los conceptos fundamentales de la programación estructurada utilizando el lenguaje Python.

El estudiante deberá construir un programa de consola que permita al usuario gestionar información básica de un país: su nombre, cantidad de habitantes, extensión territorial en kilómetros cuadrados y el continente al que pertenece. El sistema funcionará de manera interactiva mediante un menú de opciones que se presentará repetidamente hasta que el usuario decida finalizar la ejecución.

La aplicación contemplará cuatro funcionalidades principales. En primer lugar, la carga y actualización de los datos del país, donde el programa solicitará al usuario que ingrese cada uno de los valores requeridos y los almacenará en variables para su posterior procesamiento. Esta funcionalidad deberá implementar validaciones que garanticen la coherencia de los datos ingresados, rechazando valores negativos o nulos para campos numéricos mediante el uso de estructuras repetitivas de control.

La segunda funcionalidad consistirá en mostrar un resumen completo de la información cargada, incluyendo el cálculo de la densidad poblacional del país, la cual se obtiene dividiendo la población total entre la superficie territorial. Esta sección pondrá en práctica el uso de estructuras secuenciales y el formateo adecuado de la salida de datos.

Como tercera funcionalidad, el programa deberá realizar un análisis demográfico exhaustivo que evalúe diferentes características del país según umbrales predefinidos. Este análisis constituye el núcleo central de la evaluación de estructuras condicionales, ya que el estudiante deberá demostrar el dominio de todas sus variantes: condicionales simples para evaluar condiciones únicas, condicionales con alternativa para bifurcaciones binarias, condicionales múltiples para clasificaciones con varios rangos, y condicionales anidadas para análisis que dependan de múltiples criterios combinados.

Finalmente, la cuarta funcionalidad implementará una simulación de crecimiento poblacional proyectado, donde el usuario indicará la cantidad de años a simular y la tasa de crecimiento anual esperada. El programa calculará y mostrará la evolución de la población año tras año, aplicando el crecimiento de manera acumulativa. Esta sección requerirá el uso obligatorio de estructuras repetitivas de iteración definida.

El menú principal del programa deberá implementarse obligatoriamente utilizando la estructura de selección múltiple `match-case`, introducida en Python 3.10, la cual representa la forma moderna y elegante de manejar la selección entre múltiples opciones mutuamente excluyentes. Este menú estará contenido dentro de un bucle de repetición condicional que permitirá al usuario realizar múltiples operaciones antes de finalizar el programa.

Es fundamental destacar que en esta primera instancia evaluativa existen restricciones explícitas sobre las herramientas de programación permitidas. El estudiante no podrá utilizar estructuras de datos compuestas como listas o diccionarios, tampoco podrá definir funciones propias mediante la palabra reservada `def`, ni trabajar con archivos externos de ningún tipo. Estas restricciones buscan garantizar que el estudiante demuestre dominio sobre los fundamentos básicos antes de avanzar hacia conceptos más complejos que serán evaluados en instancias posteriores.

El trabajo deberá entregarse acompañado de un informe escrito donde el estudiante explique con sus propias palabras los conceptos teóricos aplicados, documente las decisiones de diseño tomadas y presente evidencia del correcto funcionamiento del programa mediante capturas de pantalla representativas de cada funcionalidad.

---

## Historias de Usuario

Las siguientes historias de usuario definen los requisitos funcionales del sistema desde la perspectiva del usuario final. Cada historia sigue el formato estándar de la metodología ágil y especifica los criterios de aceptación que deben cumplirse para considerar la funcionalidad como completada.

---

### HU-001: Navegación mediante Menú Principal

**Como** usuario del sistema de análisis demográfico
**Quiero** visualizar un menú con opciones claramente numeradas
**Para** poder seleccionar la funcionalidad que deseo utilizar en cada momento

#### Descripción Detallada

El sistema debe presentar un menú principal interactivo que permita al usuario navegar entre las diferentes funcionalidades disponibles. El menú debe mostrarse de forma repetida después de cada operación, permitiendo al usuario realizar múltiples consultas y operaciones sin necesidad de reiniciar el programa.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-001.1 | El menú muestra todas las opciones disponibles (1-4) y la opción de salir (0) | El usuario puede ver claramente todas las opciones al iniciar el programa |
| CA-001.2 | El menú se repite automáticamente después de ejecutar cualquier opción | Tras completar una operación, el menú vuelve a mostrarse sin intervención |
| CA-001.3 | La selección de opciones se implementa con la estructura `match-case` | El código fuente utiliza `match-case` para el control de flujo del menú |
| CA-001.4 | Las opciones inválidas muestran un mensaje de error apropiado | Al ingresar una opción no válida, se informa al usuario y se vuelve a mostrar el menú |
| CA-001.5 | La opción "0" finaliza correctamente el programa con un mensaje de despedida | El programa termina su ejecución de forma controlada |

#### Prioridad
**Alta** - Funcionalidad estructural del sistema

#### Estimación de Complejidad
Media - Requiere implementación de bucle `while` y estructura `match-case`

---

### HU-002: Carga de Datos del País

**Como** usuario del sistema
**Quiero** poder ingresar los datos básicos de un país (nombre, población, superficie y continente)
**Para** almacenarlos en el sistema y poder analizarlos posteriormente

#### Descripción Detallada

El usuario debe poder ingresar la información demográfica básica de un país. El sistema solicitará cada dato de forma secuencial y los almacenará en variables para su posterior procesamiento. Los datos numéricos deben ser validados para garantizar que sean valores positivos y coherentes.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-002.1 | El sistema solicita el nombre del país | Se muestra un prompt claro pidiendo el nombre |
| CA-002.2 | El sistema solicita la población como número entero | Se muestra un prompt pidiendo la población |
| CA-002.3 | El sistema solicita la superficie en km² | Se muestra un prompt pidiendo la superficie |
| CA-002.4 | El sistema solicita el continente | Se muestra un prompt pidiendo el continente |
| CA-002.5 | La población ingresada debe ser un valor positivo (> 0) | Valores ≤ 0 son rechazados con mensaje de error |
| CA-002.6 | La superficie ingresada debe ser un valor positivo (> 0) | Valores ≤ 0 son rechazados con mensaje de error |
| CA-002.7 | La validación de datos se realiza mediante bucle `while` | El código utiliza `while` para repetir la solicitud hasta obtener un valor válido |
| CA-002.8 | Los datos pueden ser actualizados ejecutando nuevamente la opción | Una segunda ejecución sobrescribe los datos anteriores |
| CA-002.9 | Se muestra confirmación al usuario tras la carga exitosa | Un mensaje indica que los datos fueron cargados correctamente |

#### Datos de Prueba

| Escenario | Entrada | Resultado Esperado |
|-----------|---------|-------------------|
| Carga válida | Argentina, 45000000, 2780000, América | Datos almacenados correctamente |
| Población negativa | -5000000 | Error: "Debe ingresar un número positivo" |
| Población cero | 0 | Error: "Debe ingresar un número positivo" |
| Superficie negativa | -1000 | Error: "Debe ingresar un número positivo" |

#### Prioridad
**Alta** - Funcionalidad base requerida para las demás operaciones

#### Estimación de Complejidad
Media - Requiere entrada de datos, validación con `while` y almacenamiento en variables

---

### HU-003: Visualización del Resumen del País

**Como** usuario del sistema
**Quiero** ver un resumen completo de los datos del país cargado, incluyendo la densidad poblacional calculada
**Para** obtener una visión general de la información demográfica disponible

#### Descripción Detallada

El sistema debe mostrar de forma clara y formateada todos los datos del país actualmente cargado, junto con el cálculo automático de la densidad poblacional. Si no hay datos cargados, debe informar al usuario de esta situación.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-003.1 | Se muestra el nombre del país | El nombre aparece claramente identificado |
| CA-003.2 | Se muestra la población con formato numérico legible | La población se muestra con separadores de miles |
| CA-003.3 | Se muestra la superficie con su unidad (km²) | La superficie incluye la unidad de medida |
| CA-003.4 | Se muestra el continente | El continente aparece claramente identificado |
| CA-003.5 | Se calcula y muestra la densidad poblacional | Densidad = población / superficie, expresada en hab/km² |
| CA-003.6 | La densidad se muestra con 2 decimales | Formato: XX.XX hab/km² |
| CA-003.7 | Si no hay datos cargados, se muestra mensaje informativo | "No hay datos cargados. Use la opción 1 para ingresarlos." |

#### Fórmula de Cálculo

```
Densidad Poblacional (hab/km²) = Población Total / Superficie (km²)
```

#### Ejemplo de Salida Esperada

```
═══════════════════════════════════════
         RESUMEN DEL PAÍS
═══════════════════════════════════════
País:        Argentina
Población:   45,000,000 habitantes
Superficie:  2,780,000 km²
Continente:  América
─────────────────────────────────────────
Densidad:    16.19 hab/km²
═══════════════════════════════════════
```

#### Prioridad
**Alta** - Funcionalidad esencial de consulta

#### Estimación de Complejidad
Baja - Estructuras secuenciales y formateo de salida

---

### HU-004: Análisis Demográfico con Condicional Simple

**Como** usuario del sistema
**Quiero** saber si el país tiene más o menos de 10 millones de habitantes
**Para** obtener una primera clasificación rápida de su tamaño poblacional

#### Descripción Detallada

El sistema debe evaluar la población del país y emitir un mensaje indicando si supera o no el umbral de 10 millones de habitantes. Esta funcionalidad debe implementarse utilizando una estructura condicional simple (`if`).

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-004.1 | Se evalúa si la población es mayor a 10,000,000 | La condición compara correctamente contra el umbral |
| CA-004.2 | Si población > 10M, se muestra mensaje afirmativo | "El país tiene más de 10 millones de habitantes" |
| CA-004.3 | La implementación usa estructura `if` simple | El código utiliza `if` sin `else` |

#### Datos de Prueba

| Población | Resultado Esperado |
|-----------|-------------------|
| 45,000,000 | "El país tiene más de 10 millones de habitantes" |
| 5,000,000 | (Sin mensaje o mensaje alternativo) |
| 10,000,001 | "El país tiene más de 10 millones de habitantes" |

#### Prioridad
**Alta** - Requerido para demostrar dominio de `if` simple

#### Estimación de Complejidad
Baja - Una única estructura condicional

---

### HU-005: Análisis de Superficie con Condicional Alternativa

**Como** usuario del sistema
**Quiero** saber si el país tiene una superficie grande o pequeña
**Para** clasificar el territorio según su extensión

#### Descripción Detallada

El sistema debe clasificar la superficie del país como "grande" si supera 1,000,000 km², o como "pequeña" en caso contrario. Esta funcionalidad debe implementarse utilizando una estructura condicional con alternativa (`if-else`).

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-005.1 | Se evalúa si la superficie es mayor a 1,000,000 km² | La condición compara correctamente contra el umbral |
| CA-005.2 | Si superficie > 1M km², se clasifica como "grande" | "País de superficie grande" |
| CA-005.3 | Si superficie ≤ 1M km², se clasifica como "pequeña" | "País de superficie pequeña" |
| CA-005.4 | La implementación usa estructura `if-else` | El código utiliza `if` con bloque `else` |

#### Datos de Prueba

| Superficie (km²) | Resultado Esperado |
|------------------|-------------------|
| 2,780,000 | "País de superficie grande" |
| 500,000 | "País de superficie pequeña" |
| 1,000,000 | "País de superficie pequeña" |
| 1,000,001 | "País de superficie grande" |

#### Prioridad
**Alta** - Requerido para demostrar dominio de `if-else`

#### Estimación de Complejidad
Baja - Estructura condicional binaria

---

### HU-006: Clasificación Poblacional con Condicional Múltiple

**Como** usuario del sistema
**Quiero** obtener una clasificación del país según rangos de población
**Para** categorizar el país como muy poblado, de población media o de poca población

#### Descripción Detallada

El sistema debe clasificar el país en una de tres categorías según su población total, utilizando una estructura condicional múltiple (`if-elif-else`).

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-006.1 | Si población > 50,000,000 → "Muy poblado" | Clasificación correcta para países grandes |
| CA-006.2 | Si 10,000,000 ≤ población ≤ 50,000,000 → "Población media" | Clasificación correcta para países medianos |
| CA-006.3 | Si población < 10,000,000 → "Poca población" | Clasificación correcta para países pequeños |
| CA-006.4 | La implementación usa estructura `if-elif-else` | El código utiliza la estructura completa de tres vías |

#### Rangos de Clasificación

| Rango de Población | Clasificación |
|-------------------|---------------|
| > 50,000,000 | Muy poblado |
| 10,000,000 - 50,000,000 | Población media |
| < 10,000,000 | Poca población |

#### Datos de Prueba

| Población | Clasificación Esperada |
|-----------|----------------------|
| 80,000,000 | Muy poblado |
| 50,000,001 | Muy poblado |
| 50,000,000 | Población media |
| 25,000,000 | Población media |
| 10,000,000 | Población media |
| 9,999,999 | Poca población |
| 1,000,000 | Poca población |

#### Prioridad
**Alta** - Requerido para demostrar dominio de `if-elif-else`

#### Estimación de Complejidad
Media - Múltiples condiciones con rangos

---

### HU-007: Análisis Regional con Condicionales Anidadas

**Como** usuario del sistema
**Quiero** obtener un análisis específico si el país pertenece a América
**Para** recibir información contextualizada según la región geográfica

#### Descripción Detallada

El sistema debe realizar un análisis diferenciado según el continente del país. Si el país pertenece a América, se realizará un análisis adicional basado en su población. Para otros continentes, se indicará que el análisis no está regionalizado. Esta funcionalidad requiere el uso de condicionales anidadas.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-007.1 | Se evalúa primero si el continente es "América" | La condición externa verifica el continente |
| CA-007.2 | Si es América Y población > 30M → "País grande dentro de América" | Condición anidada para países americanos grandes |
| CA-007.3 | Si es América Y población ≤ 30M → "País mediano o pequeño dentro de América" | Condición anidada para países americanos menores |
| CA-007.4 | Si NO es América → "Análisis no regionalizado" | Mensaje para otros continentes |
| CA-007.5 | La implementación usa condicionales anidadas | El código tiene un `if` dentro de otro `if` |

#### Diagrama de Flujo Lógico

```
┌─────────────────────────────────┐
│ ¿Continente es "América"?       │
└────────────┬────────────────────┘
             │
      ┌──────┴──────┐
      │ SÍ          │ NO
      ▼             ▼
┌─────────────┐   ┌─────────────────────┐
│ ¿Población  │   │ "Análisis no        │
│ > 30M?      │   │  regionalizado"     │
└──────┬──────┘   └─────────────────────┘
       │
 ┌─────┴─────┐
 │ SÍ        │ NO
 ▼           ▼
┌─────────┐ ┌─────────────────────┐
│ "País   │ │ "País mediano o     │
│ grande  │ │  pequeño dentro     │
│ dentro  │ │  de América"        │
│ de      │ └─────────────────────┘
│ América"│
└─────────┘
```

#### Datos de Prueba

| Continente | Población | Resultado Esperado |
|------------|-----------|-------------------|
| América | 45,000,000 | "País grande dentro de América" |
| América | 30,000,001 | "País grande dentro de América" |
| América | 30,000,000 | "País mediano o pequeño dentro de América" |
| América | 5,000,000 | "País mediano o pequeño dentro de América" |
| Europa | 80,000,000 | "Análisis no regionalizado" |
| Asia | 10,000,000 | "Análisis no regionalizado" |

#### Prioridad
**Alta** - Requerido para demostrar dominio de condicionales anidadas

#### Estimación de Complejidad
Media - Estructuras condicionales en dos niveles

---

### HU-008: Simulación de Crecimiento Poblacional

**Como** usuario del sistema
**Quiero** simular el crecimiento poblacional del país a lo largo de varios años
**Para** proyectar la evolución demográfica según una tasa de crecimiento definida

#### Descripción Detallada

El sistema debe permitir al usuario especificar un número de años y una tasa de crecimiento anual, y luego mostrar la proyección de la población año por año. El crecimiento se aplica de forma acumulativa (interés compuesto). Esta funcionalidad debe implementarse utilizando un bucle `for`.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-008.1 | El sistema solicita la cantidad de años a simular | Prompt claro para ingresar años |
| CA-008.2 | El sistema solicita la tasa de crecimiento anual (%) | Prompt claro para ingresar tasa |
| CA-008.3 | La simulación muestra la población proyectada para cada año | Se lista año por año |
| CA-008.4 | El crecimiento se aplica de forma acumulativa | Cada año parte del valor del año anterior |
| CA-008.5 | La implementación usa un bucle `for` | El código utiliza `for` con `range()` |
| CA-008.6 | Los valores se muestran con formato numérico legible | Separadores de miles en la población |

#### Fórmula de Crecimiento

```
Población(año n) = Población(año n-1) × (1 + tasa/100)
```

O de forma directa:
```
Población(año n) = Población_inicial × (1 + tasa/100)^n
```

#### Ejemplo de Ejecución

**Entrada:**
- Población inicial: 45,000,000
- Años a simular: 5
- Tasa de crecimiento: 2%

**Salida Esperada:**
```
Simulación de Crecimiento Poblacional
────────────────────────────────────
País: Argentina
Población inicial: 45,000,000
Tasa de crecimiento anual: 2.0%
────────────────────────────────────

Año 1:  45,900,000 habitantes
Año 2:  46,818,000 habitantes
Año 3:  47,754,360 habitantes
Año 4:  48,709,447 habitantes
Año 5:  49,683,636 habitantes

────────────────────────────────────
Crecimiento total: 4,683,636 habitantes (10.41%)
```

#### Datos de Prueba

| Población Inicial | Tasa | Años | Población Final |
|------------------|------|------|-----------------|
| 10,000,000 | 1% | 3 | 10,303,010 |
| 50,000,000 | 2.5% | 5 | 56,570,419 |
| 1,000,000 | 0% | 10 | 1,000,000 |

#### Prioridad
**Alta** - Requerido para demostrar dominio de bucle `for`

#### Estimación de Complejidad
Media - Bucle con cálculo acumulativo y formateo

---

### HU-009: Salida Controlada del Sistema

**Como** usuario del sistema
**Quiero** poder finalizar el programa de forma ordenada
**Para** cerrar la aplicación cuando haya terminado de utilizarla

#### Descripción Detallada

El usuario debe poder seleccionar una opción del menú que finalice la ejecución del programa de manera controlada, mostrando un mensaje de despedida apropiado.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-009.1 | La opción "0" está disponible en el menú | El menú muestra "0. Salir" |
| CA-009.2 | Al seleccionar "0", el programa termina | El bucle principal finaliza |
| CA-009.3 | Se muestra un mensaje de despedida | "Gracias por usar el sistema. ¡Hasta luego!" |
| CA-009.4 | La salida se implementa con `break` dentro del `match-case` | El código usa `break` para salir del bucle `while` |

#### Prioridad
**Media** - Funcionalidad de cierre del programa

#### Estimación de Complejidad
Baja - Uso de `break` en el caso correspondiente

---

### HU-010: Manejo de Opciones Inválidas

**Como** usuario del sistema
**Quiero** recibir un mensaje claro cuando ingreso una opción no válida
**Para** saber que debo intentar nuevamente con una opción correcta

#### Descripción Detallada

Cuando el usuario ingresa una opción que no corresponde a ninguna de las funcionalidades del menú, el sistema debe informar del error y volver a mostrar el menú sin interrumpir la ejecución.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-010.1 | Las opciones fuera del rango 0-4 son rechazadas | Cualquier otro valor genera mensaje de error |
| CA-010.2 | Se muestra mensaje de error claro | "Opción inválida. Intente nuevamente." |
| CA-010.3 | El menú se vuelve a mostrar tras el error | El programa no termina, continúa el bucle |
| CA-010.4 | Se implementa con el caso por defecto `case _:` | El código usa el patrón comodín de `match-case` |

#### Datos de Prueba

| Entrada | Resultado Esperado |
|---------|-------------------|
| "5" | "Opción inválida. Intente nuevamente." |
| "a" | "Opción inválida. Intente nuevamente." |
| "-1" | "Opción inválida. Intente nuevamente." |
| "" | "Opción inválida. Intente nuevamente." |
| "10" | "Opción inválida. Intente nuevamente." |

#### Prioridad
**Media** - Mejora la experiencia de usuario

#### Estimación de Complejidad
Baja - Caso por defecto en `match-case`

---

### HU-011: Validación de Datos No Cargados

**Como** usuario del sistema
**Quiero** recibir un aviso cuando intento realizar operaciones sin haber cargado datos
**Para** saber que debo cargar información antes de continuar

#### Descripción Detallada

Si el usuario intenta acceder a las opciones de resumen, análisis o simulación sin haber cargado previamente los datos del país, el sistema debe informar de esta situación y sugerir utilizar la opción de carga.

#### Criterios de Aceptación

| ID | Criterio | Verificación |
|----|----------|--------------|
| CA-011.1 | Se verifica si hay datos cargados antes de mostrar resumen | Opción 2 valida existencia de datos |
| CA-011.2 | Se verifica si hay datos cargados antes del análisis | Opción 3 valida existencia de datos |
| CA-011.3 | Se verifica si hay datos cargados antes de la simulación | Opción 4 valida existencia de datos |
| CA-011.4 | Se muestra mensaje informativo apropiado | "No hay datos cargados. Use la opción 1 para ingresarlos." |
| CA-011.5 | El programa continúa su ejecución normal tras el aviso | Se vuelve a mostrar el menú |

#### Prioridad
**Media** - Control de flujo y experiencia de usuario

#### Estimación de Complejidad
Baja - Verificación condicional al inicio de cada opción

---

## Resumen de Historias de Usuario

| ID | Historia | Prioridad | Estructuras Evaluadas |
|----|----------|-----------|----------------------|
| HU-001 | Navegación mediante Menú Principal | Alta | `while`, `match-case` |
| HU-002 | Carga de Datos del País | Alta | Secuenciales, `while` |
| HU-003 | Visualización del Resumen | Alta | Secuenciales |
| HU-004 | Análisis con Condicional Simple | Alta | `if` simple |
| HU-005 | Análisis de Superficie | Alta | `if-else` |
| HU-006 | Clasificación Poblacional | Alta | `if-elif-else` |
| HU-007 | Análisis Regional | Alta | Condicionales anidadas |
| HU-008 | Simulación de Crecimiento | Alta | `for` |
| HU-009 | Salida Controlada | Media | `break` |
| HU-010 | Manejo de Opciones Inválidas | Media | `case _:` |
| HU-011 | Validación de Datos No Cargados | Media | Condicionales |

---

## Información Importante

> **Este trabajo es de carácter OBLIGATORIO y debe ser DEFENDIDO ORALMENTE ante el docente.**
>
> La defensa oral es un requisito indispensable para la aprobación. Durante la misma, el estudiante deberá demostrar comprensión total del código presentado, explicar las decisiones de diseño tomadas y responder preguntas sobre los conceptos aplicados.

---

## Índice

1. [Descripción General](#1-descripción-general)
2. [Objetivos de Aprendizaje](#2-objetivos-de-aprendizaje)
3. [Contenidos Evaluados](#3-contenidos-evaluados)
4. [Especificación Técnica del Programa](#4-especificación-técnica-del-programa)
5. [Requisitos Detallados por Opción](#5-requisitos-detallados-por-opción)
6. [Restricciones y Limitaciones](#6-restricciones-y-limitaciones)
7. [Entregables](#7-entregables)
8. [Criterios de Evaluación](#8-criterios-de-evaluación)
9. [Rúbrica de Corrección](#9-rúbrica-de-corrección)
10. [Defensa Oral](#10-defensa-oral)
11. [Ejemplos de Código](#11-ejemplos-de-código)

---

## 1. Descripción General

Esta primera instancia evaluativa del Trabajo Práctico Integrador tiene como objetivo verificar que el estudiante domina los **fundamentos esenciales de la programación estructurada en Python**.

El programa a desarrollar permite **cargar, analizar y simular datos demográficos de un país** utilizando únicamente variables simples, estructuras de control y un menú interactivo basado en condicionales y repetitivas.

### Características del Sistema

- Trabaja con **un país por vez**
- **No almacena colecciones múltiples** (sin listas ni diccionarios)
- Los datos pueden **sobrescribirse** cuando el usuario vuelva a cargarlos
- Implementa un **menú interactivo repetitivo**

> **Nota:** Este documento constituye la base conceptual sobre la cual se desarrollarán evaluaciones posteriores (Documento 2 y TPI final).

---

## 2. Objetivos de Aprendizaje

Al completar este trabajo, el estudiante habrá demostrado solvencia en:

| Competencia | Descripción |
|-------------|-------------|
| **Variables** | Declaración y uso correcto de variables con nombres significativos y tipos adecuados |
| **Secuenciales** | Construcción de estructuras secuenciales para procesamiento de datos |
| **Condicionales** | Aplicación de TODAS las formas de condicionales, incluyendo `match-case` |
| **Repetitivas** | Uso correcto de estructuras `while` y `for` |
| **Menú Interactivo** | Implementación de un menú repetitivo y funcional con validación de entradas |

---

## 3. Contenidos Evaluados

### 3.1 Variables

```
- Tipos de datos: string, int, float
- Nombres significativos (snake_case)
- Asignación y reasignación de valores
- Conversión de tipos (casting)
```

### 3.2 Estructuras Secuenciales

```
- Entrada de datos (input)
- Procesamiento (cálculos, operaciones)
- Salida de datos (print)
- Orden lógico de instrucciones
```

### 3.3 Estructuras Condicionales

| Tipo | Uso Requerido |
|------|---------------|
| `if` simple | Evaluación de una condición única |
| `if-else` | Bifurcación en dos caminos |
| `if-elif-else` | Múltiples condiciones excluyentes |
| Condicionales anidadas | Condiciones dentro de otras condiciones |
| `match-case` | **OBLIGATORIO** para el menú principal |

### 3.4 Estructuras Repetitivas

| Estructura | Aplicación |
|------------|------------|
| `while` | Menú principal, validación de entradas |
| `for` | Simulación de crecimiento poblacional |

---

## 4. Especificación Técnica del Programa

### 4.1 Variables Obligatorias

El programa **DEBE** incluir, como mínimo, las siguientes variables:

| Variable | Tipo | Descripción | Validación |
|----------|------|-------------|------------|
| `nombre_pais` | `str` | Nombre del país | No vacío |
| `poblacion` | `int` | Cantidad de habitantes | > 0 |
| `superficie` | `float` | Extensión en km² | > 0 |
| `continente` | `str` | Continente al que pertenece | No vacío |
| `tasa_crecimiento` | `float` | Tasa de crecimiento anual (%) | >= 0 |

### 4.2 Estructura del Menú Principal

```
===== MENÚ PRINCIPAL =====
1. Cargar/Actualizar datos del país
2. Mostrar resumen
3. Analizar situación demográfica
4. Simular crecimiento poblacional
0. Salir
==========================
Ingrese una opción:
```

### 4.3 Arquitectura del Programa

```
┌─────────────────────────────────────────────────────────┐
│                    INICIO DEL PROGRAMA                  │
├─────────────────────────────────────────────────────────┤
│  Inicialización de variables                            │
├─────────────────────────────────────────────────────────┤
│  ┌───────────────────────────────────────────────────┐  │
│  │              BUCLE WHILE PRINCIPAL                │  │
│  │  ┌─────────────────────────────────────────────┐  │  │
│  │  │           Mostrar Menú                      │  │  │
│  │  │           Leer opción                       │  │  │
│  │  │  ┌───────────────────────────────────────┐  │  │  │
│  │  │  │         MATCH-CASE                    │  │  │  │
│  │  │  │  case "1": Cargar datos               │  │  │  │
│  │  │  │  case "2": Mostrar resumen            │  │  │  │
│  │  │  │  case "3": Análisis demográfico       │  │  │  │
│  │  │  │  case "4": Simulación crecimiento     │  │  │  │
│  │  │  │  case "0": Salir (break)              │  │  │  │
│  │  │  │  case _: Opción inválida              │  │  │  │
│  │  │  └───────────────────────────────────────┘  │  │  │
│  │  └─────────────────────────────────────────────┘  │  │
│  └───────────────────────────────────────────────────┘  │
├─────────────────────────────────────────────────────────┤
│                    FIN DEL PROGRAMA                     │
└─────────────────────────────────────────────────────────┘
```

---

## 5. Requisitos Detallados por Opción

### 5.1 Opción 1: Cargar/Actualizar Datos del País

**Estructuras requeridas:** Secuenciales + Repetitivas (`while`)

#### Funcionamiento:

1. Solicitar al usuario:
   - Nombre del país
   - Población
   - Superficie
   - Continente

2. **Validar** que población y superficie sean valores **positivos** usando `while`

3. Almacenar los datos en las variables correspondientes

#### Validación Obligatoria:

```python
# Ejemplo de validación con while
poblacion = int(input("Ingrese población: "))
while poblacion <= 0:
    print("Error. Debe ingresar un número positivo.")
    poblacion = int(input("Ingrese población: "))
```

#### Criterios de Validación:

| Campo | Condición | Mensaje de Error |
|-------|-----------|------------------|
| `poblacion` | `> 0` | "Error. Debe ingresar un número positivo." |
| `superficie` | `> 0` | "Error. Debe ingresar un número positivo." |

---

### 5.2 Opción 2: Mostrar Resumen

**Estructuras requeridas:** Secuenciales

#### Cálculos:

```
Densidad Poblacional = población / superficie
```

#### Formato de Salida:

```
País: Argentina
Población: 45,000,000
Superficie: 2,780,000 km²
Continente: América
Densidad: 16.18 hab/km²
```

#### Manejo de Datos No Cargados:

Si no se han cargado datos previamente, mostrar:

```
"No hay datos cargados. Use la opción 1 para ingresarlos."
```

---

### 5.3 Opción 3: Análisis Demográfico

**Estructuras requeridas:** TODAS las formas de condicionales

> **IMPORTANTE:** Esta opción debe demostrar el dominio de CADA tipo de condicional. Es el componente más importante de la evaluación (25% del total).

#### 3.1 IF Simple (obligatorio)

**Propósito:** Informar si la población es mayor o menor a 10 millones.

```python
if poblacion > 10000000:
    print("El país tiene más de 10 millones de habitantes")
```

#### 3.2 IF-ELSE (obligatorio)

**Propósito:** Determinar si la superficie es grande (> 1M km²) o pequeña.

```python
if superficie > 1000000:
    print("País de superficie grande")
else:
    print("País de superficie pequeña")
```

#### 3.3 IF-ELIF-ELSE (obligatorio)

**Propósito:** Clasificar el país por su población.

| Condición | Clasificación |
|-----------|---------------|
| `poblacion > 50,000,000` | "Muy poblado" |
| `10,000,000 <= poblacion <= 50,000,000` | "Población media" |
| `poblacion < 10,000,000` | "Poca población" |

```python
if poblacion > 50000000:
    print("Muy poblado")
elif poblacion >= 10000000:
    print("Población media")
else:
    print("Poca población")
```

#### 3.4 Condicionales Anidadas (obligatorio)

**Propósito:** Análisis regionalizado por continente.

```
Si el continente es "América":
    Si la población > 30M:
        → "País grande dentro de América"
    Sino:
        → "País mediano o pequeño dentro de América"
Sino (otro continente):
    → "Análisis no regionalizado"
```

```python
if continente == "América":
    if poblacion > 30000000:
        print("País grande dentro de América")
    else:
        print("País mediano o pequeño dentro de América")
else:
    print("Análisis no regionalizado")
```

---

### 5.4 Opción 4: Simulación de Crecimiento Poblacional

**Estructuras requeridas:** Repetitivas (`for`) + Secuenciales

#### Funcionamiento:

1. Solicitar:
   - Número de años a simular
   - Tasa de crecimiento anual (%)

2. Utilizar un bucle `for` para proyectar la población año por año

3. El crecimiento se aplica **acumulativamente**

#### Fórmula de Crecimiento:

```
nueva_poblacion = poblacion_actual * (1 + tasa/100)
```

#### Ejemplo de Salida:

```
Simulación de crecimiento poblacional
Población inicial: 45,000,000
Tasa de crecimiento: 2%

Año 1: 45,900,000
Año 2: 46,818,000
Año 3: 47,754,360
```

#### Estructura del Bucle:

```python
for anio in range(1, cantidad_anios + 1):
    poblacion_proyectada = poblacion_proyectada * (1 + tasa/100)
    print(f"Año {anio}: {poblacion_proyectada:,.0f}")
```

---

### 5.5 Opción 0: Salir

**Funcionamiento:**

1. Finalizar el bucle `while` del menú
2. Mostrar mensaje de despedida

```python
case "0":
    print("Gracias por usar el sistema. ¡Hasta luego!")
    break
```

---

## 6. Restricciones y Limitaciones

### Elementos NO PERMITIDOS en este Documento 1:

| Elemento | Razón |
|----------|-------|
| **Listas** | Se evaluará en Documento 2 |
| **Diccionarios** | Se evaluará en Documento 2 |
| **Funciones propias (`def`)** | Se evaluará en Documento 2 |
| **Archivos CSV o de texto** | Se evaluará en TPI final |
| **Librerías externas** | Excepto `math` para cálculos simples si fuera necesario |

### Elementos PERMITIDOS:

```
✓ Variables simples (str, int, float, bool)
✓ Estructuras secuenciales
✓ Condicionales (if, if-else, if-elif-else, anidadas, match-case)
✓ Repetitivas (while, for)
✓ Operadores aritméticos, relacionales y lógicos
✓ Funciones incorporadas (input, print, int, float, str, range)
✓ Formateo de strings (f-strings)
✓ Librería math (opcional, solo si es necesaria)
```

---

## 7. Entregables

### 7.1 Archivo de Código Fuente

| Requisito | Descripción |
|-----------|-------------|
| **Formato** | Archivo `.py` |
| **Nombre** | `integrador_doc1_apellido_nombre.py` |
| **Codificación** | UTF-8 |
| **Ejecución** | Debe ejecutarse sin errores |

### 7.2 Informe Escrito

**Extensión:** 1-2 páginas

**Contenido obligatorio:**

#### A. Explicación de Conceptos (en palabras propias del estudiante)

| Concepto | Descripción Requerida |
|----------|----------------------|
| **Variable** | Qué es, para qué sirve, tipos utilizados |
| **Secuencial** | Qué es una estructura secuencial, ejemplos del programa |
| **Condicionales** | Explicar cada tipo usado, incluyendo `match-case` |
| **Repetitivas** | Diferencia entre `while` y `for`, cuándo usar cada una |

#### B. Documentación del Programa

- Captura o esquema del menú
- Explicación del cálculo de densidad poblacional
- Justificación de decisiones de diseño

#### C. Capturas de Pantalla

| Captura | Descripción |
|---------|-------------|
| **Carga de datos** | Mostrando entrada de datos y validación |
| **Análisis demográfico** | Mostrando todos los tipos de condicionales |
| **Simulación de crecimiento** | Mostrando el bucle for en acción |
| **Manejo de errores** | Mostrando validación de entradas inválidas |

---

## 8. Criterios de Evaluación

### Tabla de Ponderación

| Criterio | Peso | Descripción |
|----------|------|-------------|
| **Uso de variables** | 10% | Nombres significativos, tipos correctos, inicialización adecuada |
| **Secuencias y cálculos** | 15% | Orden lógico, cálculos correctos, formateo de salida |
| **Condicionales clásicas** | 25% | Uso de if, if-else, if-elif-else, anidadas |
| **Uso de match-case** | 10% | Implementación correcta en el menú principal |
| **Repetitivas (while, for)** | 20% | Uso correcto, condiciones de salida, contadores |
| **Menú funcional y validado** | 15% | Repetición, opciones completas, manejo de errores |
| **Claridad, prolijidad y estilo** | 5% | Indentación, comentarios, legibilidad |
| **TOTAL** | **100%** | |

---

## 9. Rúbrica de Corrección

### 9.1 Uso de Variables (10%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 10 | Todas las variables con nombres significativos en snake_case, tipos correctos, inicialización adecuada |
| **Muy Bueno** | 8-9 | Variables correctas con mínimos desvíos en nomenclatura |
| **Bueno** | 6-7 | Mayoría de variables correctas, algunos nombres poco descriptivos |
| **Regular** | 4-5 | Variables funcionales pero con problemas de nomenclatura o tipos |
| **Insuficiente** | 0-3 | Variables incorrectas, nombres sin significado, tipos inadecuados |

### 9.2 Secuencias y Cálculos (15%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 15 | Secuencias lógicas perfectas, cálculos correctos, formateo profesional |
| **Muy Bueno** | 12-14 | Secuencias correctas con formateo adecuado |
| **Bueno** | 9-11 | Cálculos correctos, formateo básico |
| **Regular** | 5-8 | Algunos errores en cálculos o secuencias |
| **Insuficiente** | 0-4 | Errores graves en cálculos o secuencias ilógicas |

### 9.3 Condicionales Clásicas (25%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 25 | Todos los tipos de condicionales implementados correctamente (if, if-else, if-elif-else, anidadas) |
| **Muy Bueno** | 20-24 | Todos los tipos presentes con mínimos errores |
| **Bueno** | 15-19 | Mayoría de tipos implementados correctamente |
| **Regular** | 8-14 | Faltan tipos de condicionales o hay errores lógicos |
| **Insuficiente** | 0-7 | Condicionales incorrectas o faltantes |

### 9.4 Uso de Match-Case (10%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 10 | Match-case implementado correctamente en el menú con todos los cases y case default |
| **Muy Bueno** | 8-9 | Match-case correcto con mínimos desvíos |
| **Bueno** | 6-7 | Match-case funcional pero incompleto |
| **Regular** | 3-5 | Match-case con errores significativos |
| **Insuficiente** | 0-2 | No usa match-case o está completamente incorrecto |

### 9.5 Repetitivas (20%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 20 | While para menú y validaciones, for para simulación, condiciones correctas |
| **Muy Bueno** | 16-19 | Ambas estructuras correctas con mínimos errores |
| **Bueno** | 12-15 | Estructuras funcionales pero con problemas menores |
| **Regular** | 6-11 | Falta alguna estructura o hay errores lógicos |
| **Insuficiente** | 0-5 | Repetitivas incorrectas o ausentes |

### 9.6 Menú Funcional y Validado (15%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 15 | Menú completo, repetitivo, todas las opciones funcionales, validación de entradas |
| **Muy Bueno** | 12-14 | Menú funcional con todas las opciones |
| **Bueno** | 9-11 | Menú funcional con la mayoría de opciones |
| **Regular** | 5-8 | Menú básico con opciones faltantes |
| **Insuficiente** | 0-4 | Menú no funcional o muy incompleto |

### 9.7 Claridad, Prolijidad y Estilo (5%)

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 5 | Código perfectamente indentado, comentarios útiles, estructura clara |
| **Muy Bueno** | 4 | Código prolijo con buena estructura |
| **Bueno** | 3 | Código legible pero con problemas menores |
| **Regular** | 2 | Problemas de indentación o falta de claridad |
| **Insuficiente** | 0-1 | Código desordenado e ilegible |

---

## 10. Defensa Oral

### Importancia

> **La defensa oral es OBLIGATORIA e INDISPENSABLE para la aprobación del trabajo.**

### Aspectos Evaluados en la Defensa

| Aspecto | Descripción |
|---------|-------------|
| **Comprensión del código** | El estudiante debe explicar cada línea de su programa |
| **Conceptos teóricos** | Definir y explicar variables, secuenciales, condicionales, repetitivas |
| **Decisiones de diseño** | Justificar por qué eligió determinada implementación |
| **Resolución de problemas** | Responder a modificaciones propuestas por el docente |
| **Vocabulario técnico** | Uso correcto de terminología de programación |

### Preguntas Frecuentes en la Defensa

1. ¿Qué es una variable y cuáles usaste en tu programa?
2. ¿Por qué usaste `while` para la validación y no otra estructura?
3. Explica cómo funciona el `match-case` en tu menú
4. ¿Cuál es la diferencia entre `if-elif-else` y condicionales anidadas?
5. ¿Cómo funciona el bucle `for` en la simulación de crecimiento?
6. ¿Qué pasaría si cambio esta condición? (modificación en vivo)
7. ¿Por qué elegiste ese nombre para esta variable?
8. ¿Cómo validaste que los datos ingresados sean correctos?

### Consejos para la Defensa

```
✓ Practicar la explicación del código antes de la defensa
✓ Entender cada línea, no memorizar
✓ Ser capaz de modificar el código en vivo
✓ Preparar respuestas para posibles preguntas
✓ Usar vocabulario técnico apropiado
✓ Mantener la calma y pensar antes de responder
```

---

## 11. Ejemplos de Código

### Estructura General del Programa

```python
# ============================================
# TRABAJO PRÁCTICO INTEGRADOR - DOCUMENTO 1
# Fundamentos de Programación en Python
# ============================================

# --- Inicialización de variables ---
nombre_pais = ""
poblacion = 0
superficie = 0.0
continente = ""
datos_cargados = False

# --- Bucle principal del menú ---
while True:
    # Mostrar menú
    print("\n===== MENÚ PRINCIPAL =====")
    print("1. Cargar/Actualizar datos del país")
    print("2. Mostrar resumen")
    print("3. Analizar situación demográfica")
    print("4. Simular crecimiento poblacional")
    print("0. Salir")
    print("==========================")

    opcion = input("Ingrese una opción: ")

    # Selección con match-case (OBLIGATORIO)
    match opcion:
        case "1":
            # Código para cargar datos
            pass
        case "2":
            # Código para mostrar resumen
            pass
        case "3":
            # Código para análisis demográfico
            pass
        case "4":
            # Código para simulación
            pass
        case "0":
            print("¡Hasta luego!")
            break
        case _:
            print("Opción inválida. Intente nuevamente.")
```

### Ejemplo de Validación con While

```python
# Validación de población (debe ser positiva)
poblacion = int(input("Ingrese la población: "))
while poblacion <= 0:
    print("Error: La población debe ser un número positivo.")
    poblacion = int(input("Ingrese la población: "))
```

### Ejemplo de Simulación con For

```python
# Simulación de crecimiento poblacional
anios = int(input("¿Cuántos años desea simular? "))
tasa = float(input("Ingrese la tasa de crecimiento (%): "))

poblacion_actual = poblacion
print(f"\nSimulación de crecimiento para {nombre_pais}")
print(f"Población inicial: {poblacion_actual:,}")
print(f"Tasa de crecimiento: {tasa}%\n")

for anio in range(1, anios + 1):
    poblacion_actual = poblacion_actual * (1 + tasa / 100)
    print(f"Año {anio}: {poblacion_actual:,.0f} habitantes")
```

---

## Información de Contacto

Para consultas sobre este trabajo práctico, comunicarse con el docente a cargo durante los horarios de clase o por los canales oficiales de la cátedra.

---

**Cátedra de Programación 1 - Año 2026**

*Documento generado para uso académico*