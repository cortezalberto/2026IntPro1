# Rúbrica de Evaluación - Trabajo Práctico Integrador Documento 2

## Sistema de Análisis Demográfico de Países - Refactorización con Funciones

---

## Información General

| Aspecto | Detalle |
|---------|---------|
| **Materia** | Programación 1 |
| **Instancia** | Trabajo Práctico Integrador - Documento 2 |
| **Tema** | Modularización con Funciones y Manejo de Excepciones |
| **Puntaje Total** | 100 puntos |
| **Nota de Aprobación** | 60 puntos mínimo |
| **Requisito Adicional** | Defensa oral obligatoria |

---

## Resumen de Ponderación por Criterio

| # | Criterio de Evaluación | Peso | Puntos |
|---|------------------------|------|--------|
| 1 | Modularización con Funciones | 30% | 30 pts |
| 2 | Manejo de Excepciones | 20% | 20 pts |
| 3 | Parámetros y Valores de Retorno | 15% | 15 pts |
| 4 | Conservación de la Lógica del Documento 1 | 15% | 15 pts |
| 5 | Uso de Match-Case en main() | 10% | 10 pts |
| 6 | Documentación y Estilo | 10% | 10 pts |
| | **TOTAL** | **100%** | **100 pts** |

---

## Detalle de Criterios de Evaluación

---

## 1. MODULARIZACIÓN CON FUNCIONES (30 puntos)

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| FUNC-01 | Implementación de `mostrar_menu()` | ✓ | 3.0 |
| FUNC-02 | Implementación de `leer_opcion_menu()` | ✓ | 3.0 |
| FUNC-03 | Implementación de `cargar_datos_pais()` | ✓ | 6.0 |
| FUNC-04 | Implementación de `mostrar_resumen()` | ✓ | 5.0 |
| FUNC-05 | Implementación de `analizar_demografia()` | ✓ | 5.0 |
| FUNC-06 | Implementación de `simular_crecimiento()` | ✓ | 5.0 |
| FUNC-07 | Implementación de `main()` | ✓ | 3.0 |

### Detalle por Función

#### FUNC-01: `mostrar_menu()` - 3 puntos

| Requisito | Puntos |
|-----------|--------|
| Función definida correctamente con `def` | 1.0 |
| No recibe parámetros | 0.5 |
| No retorna valor (None implícito) | 0.5 |
| Muestra todas las opciones del menú (0-4) | 1.0 |

**Implementación requerida:**
```python
def mostrar_menu() -> None:
    """Muestra el menú principal en pantalla."""
    print("===== MENÚ PRINCIPAL =====")
    print("1. Cargar/Actualizar datos del país")
    print("2. Mostrar resumen")
    print("3. Analizar situación demográfica")
    print("4. Simular crecimiento poblacional")
    print("0. Salir")
```

#### FUNC-02: `leer_opcion_menu()` - 3 puntos

| Requisito | Puntos |
|-----------|--------|
| Función definida correctamente con `def` | 1.0 |
| No recibe parámetros | 0.5 |
| Retorna un string con la opción | 1.0 |
| Usa `input()` para leer la opción | 0.5 |

**Implementación requerida:**
```python
def leer_opcion_menu() -> str:
    """Lee y retorna la opción seleccionada por el usuario."""
    return input("Ingrese una opción: ")
```

#### FUNC-03: `cargar_datos_pais()` - 6 puntos

| Requisito | Puntos |
|-----------|--------|
| Función definida correctamente con `def` | 1.0 |
| No recibe parámetros | 0.5 |
| Solicita los 4 datos (nombre, población, superficie, continente) | 1.5 |
| Valida población con `while` + `try/except` | 1.0 |
| Valida superficie con `while` + `try/except` | 1.0 |
| Retorna una tupla con los 4 valores | 1.0 |

**Implementación requerida:**
```python
def cargar_datos_pais() -> tuple:
    """Solicita los datos del país con validación."""
    # ... validaciones con try/except ...
    return (nombre, poblacion, superficie, continente)
```

#### FUNC-04: `mostrar_resumen()` - 5 puntos

| Requisito | Puntos |
|-----------|--------|
| Función definida correctamente con `def` | 1.0 |
| Recibe 4 parámetros (nombre, poblacion, superficie, continente) | 1.0 |
| Verifica si los datos son None | 1.0 |
| Calcula y muestra la densidad poblacional | 1.0 |
| Muestra toda la información formateada | 1.0 |

**Implementación requerida:**
```python
def mostrar_resumen(nombre, poblacion, superficie, continente) -> None:
    """Muestra el resumen del país y calcula la densidad."""
    if nombre is None:
        print("No hay datos cargados.")
        return
    densidad = poblacion / superficie
    # ... mostrar información ...
```

#### FUNC-05: `analizar_demografia()` - 5 puntos

| Requisito | Puntos |
|-----------|--------|
| Función definida correctamente con `def` | 1.0 |
| Recibe 3 parámetros (poblacion, superficie, continente) | 0.5 |
| Verifica si los datos son None | 0.5 |
| Contiene `if` simple (población > 10M) | 0.75 |
| Contiene `if-else` (superficie grande/pequeña) | 0.75 |
| Contiene `if-elif-else` (clasificación poblacional) | 0.75 |
| Contiene condicionales anidadas (análisis América) | 0.75 |

#### FUNC-06: `simular_crecimiento()` - 5 puntos

| Requisito | Puntos |
|-----------|--------|
| Función definida correctamente con `def` | 1.0 |
| Recibe 1 parámetro (poblacion) | 0.5 |
| Verifica si los datos son None | 0.5 |
| Solicita años con `try/except` | 1.0 |
| Solicita tasa con `try/except` | 1.0 |
| Usa bucle `for` con `range()` para simulación | 1.0 |

#### FUNC-07: `main()` - 3 puntos

| Requisito | Puntos |
|-----------|--------|
| Función definida correctamente con `def` | 0.5 |
| Inicializa las 4 variables como None | 0.5 |
| Contiene el bucle `while True` | 0.5 |
| Llama a `mostrar_menu()` y `leer_opcion_menu()` | 0.5 |
| Contiene `match-case` para las opciones | 0.5 |
| Usa `if __name__ == "__main__": main()` | 0.5 |

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 30 pts | Todas las funciones implementadas correctamente con responsabilidad única, alta cohesión y bajo acoplamiento |
| **Muy Bueno** | 24-29 pts | Funciones bien definidas con mínimas mejoras posibles |
| **Bueno** | 18-23 pts | Mayoría de funciones correctas, alguna mezcla de responsabilidades |
| **Regular** | 10-17 pts | Funciones presentes pero mal organizadas o incompletas |
| **Insuficiente** | 0-9 pts | Sin modularización adecuada o código mayormente monolítico |

---

## 2. MANEJO DE EXCEPCIONES (20 puntos)

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| EXC-01 | `try/except ValueError` en lectura de población | ✓ | 5.0 |
| EXC-02 | `try/except ValueError` en lectura de superficie | ✓ | 5.0 |
| EXC-03 | `try/except ValueError` en lectura de años | ✓ | 4.0 |
| EXC-04 | `try/except ValueError` en lectura de tasa | ✓ | 4.0 |
| EXC-05 | Mensajes de error claros y amigables | ✓ | 2.0 |

### Patrón de Validación Requerido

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

### Detalle por Excepción

#### EXC-01/02: Validación de Población y Superficie - 5 pts c/u

| Requisito | Puntos |
|-----------|--------|
| Bloque `try` contiene la conversión (`int()` o `float()`) | 1.5 |
| Bloque `except ValueError` captura el error | 1.5 |
| Mensaje de error claro al usuario | 1.0 |
| El bucle `while` continúa hasta obtener valor válido | 1.0 |

#### EXC-03/04: Validación de Años y Tasa - 4 pts c/u

| Requisito | Puntos |
|-----------|--------|
| Bloque `try` contiene la conversión | 1.5 |
| Bloque `except ValueError` captura el error | 1.5 |
| Mensaje de error claro al usuario | 1.0 |

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 20 pts | `try/except` en todas las entradas numéricas, mensajes claros, manejo robusto |
| **Muy Bueno** | 16-19 pts | Excepciones en la mayoría de puntos críticos |
| **Bueno** | 12-15 pts | Excepciones básicas implementadas |
| **Regular** | 6-11 pts | Algunas excepciones, faltan casos importantes |
| **Insuficiente** | 0-5 pts | Sin manejo de excepciones o implementación incorrecta |

### Penalizaciones

| Situación | Penalización |
|-----------|--------------|
| Usar solo `while` sin `try/except` | -3 pts por cada caso |
| `except` genérico sin especificar `ValueError` | -1 pt por cada caso |
| El programa crashea con entrada "abc" | -5 pts |

---

## 3. PARÁMETROS Y VALORES DE RETORNO (15 puntos)

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| PARAM-01 | `mostrar_resumen()` recibe 4 parámetros correctos | ✓ | 3.0 |
| PARAM-02 | `analizar_demografia()` recibe 3 parámetros correctos | ✓ | 3.0 |
| PARAM-03 | `simular_crecimiento()` recibe 1 parámetro (poblacion) | ✓ | 2.0 |
| PARAM-04 | `cargar_datos_pais()` retorna tupla de 4 elementos | ✓ | 3.0 |
| PARAM-05 | Desempaquetado correcto de tupla en `main()` | ✓ | 2.0 |
| PARAM-06 | No usa variables globales para pasar datos | ✓ | 2.0 |

### Detalle de Parámetros por Función

| Función | Parámetros | Retorno |
|---------|------------|---------|
| `mostrar_menu()` | Ninguno | None |
| `leer_opcion_menu()` | Ninguno | str |
| `cargar_datos_pais()` | Ninguno | tuple (4 elementos) |
| `mostrar_resumen()` | nombre, poblacion, superficie, continente | None |
| `analizar_demografia()` | poblacion, superficie, continente | None |
| `simular_crecimiento()` | poblacion | None |
| `main()` | Ninguno | None |

### Implementación Correcta del Flujo de Datos

```python
def main() -> None:
    nombre_pais = None
    poblacion = None
    superficie = None
    continente = None

    while True:
        # ...
        match opcion:
            case "1":
                nombre_pais, poblacion, superficie, continente = cargar_datos_pais()
            case "2":
                mostrar_resumen(nombre_pais, poblacion, superficie, continente)
            case "3":
                analizar_demografia(poblacion, superficie, continente)
            case "4":
                simular_crecimiento(poblacion)
```

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 15 pts | Paso de datos correcto entre funciones, retornos apropiados, sin variables globales |
| **Muy Bueno** | 12-14 pts | Parámetros y retornos correctos con mínimos desvíos |
| **Bueno** | 9-11 pts | Mayoría de funciones con parámetros correctos |
| **Regular** | 5-8 pts | Uso parcial de parámetros, algunas variables globales |
| **Insuficiente** | 0-4 pts | Dependencia excesiva de variables globales o paso incorrecto |

### Penalizaciones

| Situación | Penalización |
|-----------|--------------|
| Usar variables globales para datos del país | -5 pts |
| Función que debería recibir parámetros no los recibe | -2 pts por función |
| Función que debería retornar valor no lo hace | -2 pts por función |

---

## 4. CONSERVACIÓN DE LA LÓGICA DEL DOCUMENTO 1 (15 puntos)

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| LOG-01 | Opción 1: Carga de datos funcional | ✓ | 2.0 |
| LOG-02 | Opción 2: Resumen con densidad | ✓ | 2.0 |
| LOG-03 | Opción 3: Análisis con 4 tipos de condicionales | ✓ | 4.0 |
| LOG-04 | Opción 4: Simulación con bucle for | ✓ | 3.0 |
| LOG-05 | Validación de datos positivos (población, superficie) | ✓ | 2.0 |
| LOG-06 | Verificación de datos no cargados (None) | ✓ | 2.0 |

### Detalle de Condicionales Requeridas (LOG-03)

| Tipo | Implementación | Puntos |
|------|----------------|--------|
| `if` simple | población > 10,000,000 | 1.0 |
| `if-else` | superficie > 1,000,000 km² | 1.0 |
| `if-elif-else` | clasificación poblacional (50M, 10M) | 1.0 |
| Anidadas | análisis regional América (30M) | 1.0 |

### Detalle de Simulación (LOG-04)

| Requisito | Puntos |
|-----------|--------|
| Uso de `for` con `range(1, anios + 1)` | 1.0 |
| Cálculo acumulativo correcto | 1.0 |
| Variable auxiliar para no modificar población original | 1.0 |

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 15 pts | Toda la funcionalidad del Documento 1 presente y funcionando correctamente |
| **Muy Bueno** | 12-14 pts | Funcionalidad completa con mínimas diferencias |
| **Bueno** | 9-11 pts | Mayoría de funcionalidades presentes |
| **Regular** | 5-8 pts | Faltan algunas funcionalidades importantes |
| **Insuficiente** | 0-4 pts | Funcionalidad muy incompleta o incorrecta |

---

## 5. USO DE MATCH-CASE EN main() (10 puntos)

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| MATCH-01 | `match-case` ubicado dentro de `main()` | ✓ | 2.0 |
| MATCH-02 | `case "1":` llama a `cargar_datos_pais()` | ✓ | 1.5 |
| MATCH-03 | `case "2":` llama a `mostrar_resumen()` | ✓ | 1.5 |
| MATCH-04 | `case "3":` llama a `analizar_demografia()` | ✓ | 1.5 |
| MATCH-05 | `case "4":` llama a `simular_crecimiento()` | ✓ | 1.5 |
| MATCH-06 | `case "0":` usa `break` para salir | ✓ | 1.0 |
| MATCH-07 | `case _:` maneja opciones inválidas | ✓ | 1.0 |

### Estructura Requerida

```python
def main() -> None:
    # ... inicialización ...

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
                print("Hasta luego")
                break
            case _:
                print("Opción inválida")
```

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 10 pts | `match-case` correcto dentro de `main()`, todos los casos, llama funciones correctas |
| **Muy Bueno** | 8-9 pts | Match-case correcto con mínimos desvíos |
| **Bueno** | 6-7 pts | Match-case funcional |
| **Regular** | 3-5 pts | Match-case con errores |
| **Insuficiente** | 0-2 pts | No usa match-case o está fuera de main() |

### Penalizaciones

| Situación | Penalización |
|-----------|--------------|
| `match-case` fuera de `main()` | -5 pts |
| Usa `if-elif-else` en lugar de `match-case` | -10 pts (0 en este criterio) |
| Falta `case _:` | -2 pts |
| Código de las opciones dentro de los case (no modularizado) | -3 pts |

---

## 6. DOCUMENTACIÓN Y ESTILO (10 puntos)

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| DOC-01 | Docstring en `mostrar_menu()` | ✓ | 1.0 |
| DOC-02 | Docstring en `leer_opcion_menu()` | ✓ | 1.0 |
| DOC-03 | Docstring en `cargar_datos_pais()` | ✓ | 1.0 |
| DOC-04 | Docstring en `mostrar_resumen()` | ✓ | 1.0 |
| DOC-05 | Docstring en `analizar_demografia()` | ✓ | 1.0 |
| DOC-06 | Docstring en `simular_crecimiento()` | ✓ | 1.0 |
| DOC-07 | Docstring en `main()` | ✓ | 1.0 |
| DOC-08 | Indentación consistente (4 espacios) | ✓ | 1.0 |
| DOC-09 | Comentarios en secciones clave | ○ | 1.0 |
| DOC-10 | Encabezado del programa con información | ○ | 1.0 |

### Formato de Docstring Requerido

```python
def nombre_funcion(parametro1, parametro2) -> tipo_retorno:
    """
    Descripción breve de lo que hace la función.

    Args:
        parametro1: Descripción del parámetro
        parametro2: Descripción del parámetro

    Returns:
        Descripción de lo que retorna (si aplica)
    """
```

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 10 pts | Docstrings en todas las funciones, código legible, bien comentado, indentación perfecta |
| **Muy Bueno** | 8-9 pts | Buena documentación con pequeñas omisiones |
| **Bueno** | 6-7 pts | Documentación básica presente |
| **Regular** | 3-5 pts | Poca documentación o problemas de formato |
| **Insuficiente** | 0-2 pts | Sin documentación o código ilegible |

---

## Restricciones y Penalizaciones

### Elementos NO PERMITIDOS

| Elemento Prohibido | Penalización |
|--------------------|--------------|
| Uso de **listas** | -15 pts |
| Uso de **diccionarios** | -15 pts |
| Uso de **clases** (`class`) | -15 pts |
| Uso de **archivos** (CSV, TXT, etc.) | -10 pts |
| Uso de **librerías externas** (excepto `math`) | -10 pts |
| **Código copiado** de otro estudiante | **0 pts + Sanción académica** |

### Elementos OBLIGATORIOS

| Elemento | Penalización si falta |
|----------|----------------------|
| Funciones (`def`) | -30 pts (no cumple el objetivo) |
| `try/except` | -20 pts (no cumple el objetivo) |
| `match-case` en menú | -10 pts |
| `if __name__ == "__main__"` | -3 pts |

### Penalizaciones Adicionales

| Situación | Penalización |
|-----------|--------------|
| El programa no ejecuta (errores de sintaxis) | -20 pts |
| El programa tiene errores de ejecución graves | -10 pts |
| No se presenta el informe escrito | -10 pts |
| Informe incompleto | -5 pts |
| No se presentan capturas de pantalla | -5 pts |

---

## Defensa Oral

### Importancia

> **La defensa oral es OBLIGATORIA e INDISPENSABLE para la aprobación.**
>
> Sin defensa oral aprobada, la nota del trabajo será **0 (cero)** independientemente del puntaje obtenido en el código.

### Aspectos Evaluados

| Aspecto | Descripción | Impacto |
|---------|-------------|---------|
| **Comprensión de funciones** | Explicar qué hace cada función, sus parámetros y retornos | Puede reducir nota si no comprende |
| **Manejo de excepciones** | Explicar dónde y por qué usa `try/except` | Puede reducir nota si no sabe |
| **Flujo de datos** | Explicar cómo pasan los datos entre funciones | Evaluación cualitativa |
| **Comparación con Doc. 1** | Justificar las mejoras de la refactorización | Evaluación cualitativa |
| **Modificaciones en vivo** | Realizar cambios solicitados por el docente | Puede reducir nota si no puede |

### Preguntas Típicas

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
11. ¿Por qué usas parámetros en lugar de variables globales?
12. ¿Qué ventajas tiene la versión con funciones?

### Resultado de la Defensa

| Resultado | Consecuencia |
|-----------|--------------|
| **Aprobada** | Se mantiene el puntaje del trabajo |
| **Aprobada con observaciones** | Se puede reducir hasta 20% del puntaje |
| **No aprobada** | Nota final: 0 (cero) - Debe rehacer el trabajo |

---

## Tabla de Conversión de Puntaje a Nota

| Puntaje | Nota | Situación |
|---------|------|-----------|
| 95-100 | 10 | Excelente |
| 85-94 | 9 | Muy Bueno |
| 75-84 | 8 | Muy Bueno |
| 65-74 | 7 | Bueno |
| 60-64 | 6 | Aprobado |
| 50-59 | 5 | Insuficiente |
| 40-49 | 4 | Insuficiente |
| 30-39 | 3 | Insuficiente |
| 20-29 | 2 | Insuficiente |
| 0-19 | 1 | Insuficiente |

---

## Checklist de Autoevaluación para el Estudiante

Antes de entregar, verificar:

### Funciones (30%)
- [ ] Implementé `mostrar_menu()` sin parámetros
- [ ] Implementé `leer_opcion_menu()` que retorna string
- [ ] Implementé `cargar_datos_pais()` que retorna tupla
- [ ] Implementé `mostrar_resumen()` con 4 parámetros
- [ ] Implementé `analizar_demografia()` con 3 parámetros
- [ ] Implementé `simular_crecimiento()` con 1 parámetro
- [ ] Implementé `main()` que orquesta todo

### Excepciones (20%)
- [ ] Usé `try/except ValueError` en población
- [ ] Usé `try/except ValueError` en superficie
- [ ] Usé `try/except ValueError` en años
- [ ] Usé `try/except ValueError` en tasa
- [ ] Los mensajes de error son claros

### Parámetros y Retornos (15%)
- [ ] Los datos pasan entre funciones vía parámetros
- [ ] `cargar_datos_pais()` retorna tupla de 4 elementos
- [ ] Desempaqueto la tupla correctamente en `main()`
- [ ] No uso variables globales para los datos

### Lógica del Doc. 1 (15%)
- [ ] Las 4 opciones funcionan correctamente
- [ ] Incluí los 4 tipos de condicionales en análisis
- [ ] La simulación usa `for` con `range()`
- [ ] Verifico si hay datos (None) antes de opciones 2, 3, 4

### Match-Case (10%)
- [ ] `match-case` está dentro de `main()`
- [ ] Cada case llama a su función correspondiente
- [ ] Tengo `case _:` para opciones inválidas
- [ ] `case "0":` usa `break` para salir

### Documentación (10%)
- [ ] Todas las funciones tienen docstring
- [ ] El código está bien indentado
- [ ] Usé `if __name__ == "__main__": main()`

### Restricciones
- [ ] NO usé listas
- [ ] NO usé diccionarios
- [ ] NO usé clases
- [ ] NO usé archivos externos
- [ ] SÍ usé funciones (obligatorio)
- [ ] SÍ usé try/except (obligatorio)
- [ ] El programa ejecuta sin errores

---

## Comparación: Documento 1 vs Documento 2

| Aspecto | Documento 1 | Documento 2 |
|---------|-------------|-------------|
| Funciones `def` | **Prohibido** | **Obligatorio** |
| `try/except` | No usado | **Obligatorio** |
| Validación | Solo `while` | `while` + `try/except` |
| Estructura | Código monolítico | Funciones modulares |
| `match-case` | En el código principal | Dentro de `main()` |
| Variables | Globales en el script | Locales en `main()` |
| Paso de datos | Directo en variables | Vía parámetros y retornos |

---

## Información de Contacto

Para consultas sobre esta rúbrica o el trabajo práctico, comunicarse con el docente a cargo durante los horarios de clase o por los canales oficiales de la cátedra.

---

**Cátedra de Programación 1 - Año 2026**

*Documento de evaluación oficial - Segunda Iteración*