# Rúbrica de Evaluación - Trabajo Práctico Integrador Documento 1

## Sistema de Análisis Demográfico de Países

---

## Información General

| Aspecto | Detalle |
|---------|---------|
| **Materia** | Programación 1 |
| **Instancia** | Trabajo Práctico Integrador - Documento 1 |
| **Tema** | Fundamentos de Programación en Python |
| **Puntaje Total** | 100 puntos |
| **Nota de Aprobación** | 60 puntos mínimo |
| **Requisito Adicional** | Defensa oral obligatoria |

---

## Resumen de Ponderación por Criterio

| # | Criterio de Evaluación | Peso | Puntos |
|---|------------------------|------|--------|
| 1 | Uso de Variables | 10% | 10 pts |
| 2 | Estructuras Secuenciales y Cálculos | 15% | 15 pts |
| 3 | Estructuras Condicionales Clásicas | 25% | 25 pts |
| 4 | Uso de Match-Case | 10% | 10 pts |
| 5 | Estructuras Repetitivas | 20% | 20 pts |
| 6 | Menú Funcional y Validado | 15% | 15 pts |
| 7 | Claridad, Prolijidad y Estilo | 5% | 5 pts |
| | **TOTAL** | **100%** | **100 pts** |

---

## Detalle de Criterios de Evaluación

---

## 1. USO DE VARIABLES (10 puntos)

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| VAR-01 | Declaración de variable `nombre_pais` (string) | ✓ | 1.5 |
| VAR-02 | Declaración de variable `poblacion` (entero) | ✓ | 1.5 |
| VAR-03 | Declaración de variable `superficie` (float) | ✓ | 1.5 |
| VAR-04 | Declaración de variable `continente` (string) | ✓ | 1.5 |
| VAR-05 | Declaración de variable `tasa_crecimiento` (float) | ✓ | 1.5 |
| VAR-06 | Nombres significativos en formato snake_case | ✓ | 1.5 |
| VAR-07 | Inicialización adecuada de variables | ✓ | 1.0 |

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 10 pts | Todas las variables declaradas correctamente con nombres significativos en snake_case, tipos correctos e inicialización adecuada |
| **Muy Bueno** | 8-9 pts | Variables correctas con mínimos desvíos en nomenclatura o inicialización |
| **Bueno** | 6-7 pts | Mayoría de variables correctas, algunos nombres poco descriptivos |
| **Regular** | 4-5 pts | Variables funcionales pero con problemas de nomenclatura o tipos incorrectos |
| **Insuficiente** | 0-3 pts | Variables incorrectas, nombres sin significado, tipos inadecuados o faltantes |

### Ejemplos

**Correcto:**
```python
nombre_pais = ""
poblacion = 0
superficie = 0.0
continente = ""
tasa_crecimiento = 0.0
datos_cargados = False
```

**Incorrecto:**
```python
n = ""          # Nombre no significativo
p = 0           # Nombre no significativo
Superficie = 0  # No usa snake_case
cont = ""       # Abreviatura confusa
```

---

## 2. ESTRUCTURAS SECUENCIALES Y CÁLCULOS (15 puntos)

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| SEC-01 | Entrada de datos con `input()` correctamente implementada | ✓ | 3.0 |
| SEC-02 | Conversión de tipos (casting) adecuada: `int()`, `float()` | ✓ | 2.0 |
| SEC-03 | Cálculo correcto de densidad poblacional | ✓ | 3.0 |
| SEC-04 | Cálculo correcto de crecimiento poblacional acumulativo | ✓ | 3.0 |
| SEC-05 | Salida de datos con `print()` formateada | ✓ | 2.0 |
| SEC-06 | Uso correcto de f-strings para formateo | ○ | 1.0 |
| SEC-07 | Formateo numérico (separadores de miles, decimales) | ○ | 1.0 |

> ✓ = Obligatorio | ○ = Opcional/Bonus

### Fórmulas Requeridas

| Cálculo | Fórmula | Ubicación |
|---------|---------|-----------|
| Densidad Poblacional | `densidad = poblacion / superficie` | Opción 2 |
| Crecimiento Anual | `poblacion_nueva = poblacion_actual * (1 + tasa/100)` | Opción 4 |
| Crecimiento Total | `crecimiento = poblacion_final - poblacion_inicial` | Opción 4 |
| Porcentaje Crecimiento | `porcentaje = (crecimiento / poblacion_inicial) * 100` | Opción 4 |

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 15 pts | Secuencias lógicas perfectas, todos los cálculos correctos, formateo profesional de salida |
| **Muy Bueno** | 12-14 pts | Secuencias correctas con formateo adecuado, cálculos sin errores |
| **Bueno** | 9-11 pts | Cálculos correctos, formateo básico funcional |
| **Regular** | 5-8 pts | Algunos errores en cálculos o secuencias desordenadas |
| **Insuficiente** | 0-4 pts | Errores graves en cálculos o secuencias ilógicas |

---

## 3. ESTRUCTURAS CONDICIONALES CLÁSICAS (25 puntos)

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| COND-01 | Implementación de `if` simple | ✓ | 5.0 |
| COND-02 | Implementación de `if-else` | ✓ | 5.0 |
| COND-03 | Implementación de `if-elif-else` | ✓ | 7.0 |
| COND-04 | Implementación de condicionales anidadas | ✓ | 8.0 |

### Detalle por Tipo de Condicional

#### COND-01: Condicional Simple (`if`) - 5 puntos

| Requisito | Puntos |
|-----------|--------|
| Evalúa si población > 10,000,000 | 2.5 |
| Muestra mensaje correcto cuando se cumple la condición | 2.5 |

**Implementación requerida:**
```python
if poblacion > 10000000:
    print("El país tiene más de 10 millones de habitantes")
```

#### COND-02: Condicional Alternativa (`if-else`) - 5 puntos

| Requisito | Puntos |
|-----------|--------|
| Evalúa si superficie > 1,000,000 km² | 2.0 |
| Muestra "País de superficie grande" cuando cumple | 1.5 |
| Muestra "País de superficie pequeña" en caso contrario | 1.5 |

**Implementación requerida:**
```python
if superficie > 1000000:
    print("País de superficie grande")
else:
    print("País de superficie pequeña")
```

#### COND-03: Condicional Múltiple (`if-elif-else`) - 7 puntos

| Requisito | Puntos |
|-----------|--------|
| Evalúa población > 50,000,000 → "Muy poblado" | 2.0 |
| Evalúa población >= 10,000,000 → "Población media" | 2.5 |
| Caso contrario → "Poca población" | 2.5 |

**Implementación requerida:**
```python
if poblacion > 50000000:
    print("Muy poblado")
elif poblacion >= 10000000:
    print("Población media")
else:
    print("Poca población")
```

#### COND-04: Condicionales Anidadas - 8 puntos

| Requisito | Puntos |
|-----------|--------|
| Evalúa primero si continente es "América" | 2.0 |
| Si es América y población > 30M → "País grande dentro de América" | 2.5 |
| Si es América y población ≤ 30M → "País mediano o pequeño" | 2.0 |
| Si no es América → "Análisis no regionalizado" | 1.5 |

**Implementación requerida:**
```python
if continente == "América":
    if poblacion > 30000000:
        print("País grande dentro de América")
    else:
        print("País mediano o pequeño dentro de América")
else:
    print("Análisis no regionalizado")
```

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 25 pts | Todos los tipos de condicionales implementados correctamente |
| **Muy Bueno** | 20-24 pts | Todos los tipos presentes con mínimos errores lógicos |
| **Bueno** | 15-19 pts | Mayoría de tipos implementados correctamente |
| **Regular** | 8-14 pts | Faltan tipos de condicionales o hay errores lógicos significativos |
| **Insuficiente** | 0-7 pts | Condicionales incorrectas, faltantes o mal estructuradas |

---

## 4. USO DE MATCH-CASE (10 puntos)

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| MATCH-01 | Uso de `match` con variable de opción | ✓ | 2.0 |
| MATCH-02 | Implementación de `case "1":` para carga de datos | ✓ | 1.5 |
| MATCH-03 | Implementación de `case "2":` para mostrar resumen | ✓ | 1.5 |
| MATCH-04 | Implementación de `case "3":` para análisis | ✓ | 1.5 |
| MATCH-05 | Implementación de `case "4":` para simulación | ✓ | 1.5 |
| MATCH-06 | Implementación de `case "0":` para salir | ✓ | 1.0 |
| MATCH-07 | Implementación de `case _:` para opción inválida | ✓ | 1.0 |

### Estructura Requerida

```python
match opcion:
    case "1":
        # Código para cargar datos
    case "2":
        # Código para mostrar resumen
    case "3":
        # Código para análisis demográfico
    case "4":
        # Código para simulación
    case "0":
        print("¡Hasta luego!")
        break
    case _:
        print("Opción inválida")
```

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 10 pts | Match-case implementado correctamente con todos los casos y caso default |
| **Muy Bueno** | 8-9 pts | Match-case correcto con mínimos desvíos |
| **Bueno** | 6-7 pts | Match-case funcional pero incompleto (falta algún case) |
| **Regular** | 3-5 pts | Match-case con errores significativos de sintaxis o lógica |
| **Insuficiente** | 0-2 pts | No usa match-case o está completamente incorrecto |

### Penalizaciones

| Situación | Penalización |
|-----------|--------------|
| Usa `if-elif-else` en lugar de `match-case` para el menú | -10 pts (0 en este criterio) |
| Falta el caso default `case _:` | -2 pts |
| Match-case fuera del bucle while | -3 pts |

---

## 5. ESTRUCTURAS REPETITIVAS (20 puntos)

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| REP-01 | Bucle `while True` para menú principal | ✓ | 4.0 |
| REP-02 | `while` para validación de población (> 0) | ✓ | 3.0 |
| REP-03 | `while` para validación de superficie (> 0) | ✓ | 3.0 |
| REP-04 | `while` para validación de años a simular (> 0) | ○ | 2.0 |
| REP-05 | Bucle `for` con `range()` para simulación | ✓ | 5.0 |
| REP-06 | Uso correcto de `break` para salir del menú | ✓ | 3.0 |

### Detalle por Estructura

#### REP-01/02/03/04: Bucle While - 12 puntos

**Menú Principal (4 pts):**
```python
while True:
    # Mostrar menú
    # match-case
    # break cuando opción == "0"
```

**Validación de Entrada (3 pts cada una):**
```python
poblacion = int(input("Ingrese población: "))
while poblacion <= 0:
    print("Error: Debe ser positivo")
    poblacion = int(input("Ingrese población: "))
```

#### REP-05: Bucle For - 5 puntos

| Requisito | Puntos |
|-----------|--------|
| Uso de `for` con `range(1, cantidad_anios + 1)` | 2.0 |
| Cálculo acumulativo dentro del bucle | 2.0 |
| Mostrar resultado de cada iteración | 1.0 |

**Implementación requerida:**
```python
for anio in range(1, cantidad_anios + 1):
    poblacion_proyectada = poblacion_proyectada * (1 + tasa / 100)
    print(f"Año {anio}: {poblacion_proyectada:,.0f}")
```

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 20 pts | While para menú y todas las validaciones, for para simulación, condiciones correctas |
| **Muy Bueno** | 16-19 pts | Ambas estructuras correctas con mínimos errores |
| **Bueno** | 12-15 pts | Estructuras funcionales pero con problemas menores |
| **Regular** | 6-11 pts | Falta alguna estructura requerida o hay errores lógicos |
| **Insuficiente** | 0-5 pts | Repetitivas incorrectas, ausentes o bucles infinitos |

### Penalizaciones

| Situación | Penalización |
|-----------|--------------|
| Bucle infinito sin posibilidad de salida | -5 pts |
| Usa `while` en lugar de `for` para simulación | -3 pts |
| No valida entradas numéricas | -3 pts por cada validación faltante |

---

## 6. MENÚ FUNCIONAL Y VALIDADO (15 puntos)

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| MENU-01 | Menú muestra todas las opciones claramente | ✓ | 2.0 |
| MENU-02 | Menú se repite después de cada operación | ✓ | 2.0 |
| MENU-03 | Opción 1 funciona correctamente (carga datos) | ✓ | 2.0 |
| MENU-04 | Opción 2 funciona correctamente (muestra resumen) | ✓ | 2.0 |
| MENU-05 | Opción 3 funciona correctamente (análisis) | ✓ | 2.0 |
| MENU-06 | Opción 4 funciona correctamente (simulación) | ✓ | 2.0 |
| MENU-07 | Opción 0 finaliza el programa correctamente | ✓ | 1.5 |
| MENU-08 | Valida que haya datos antes de opciones 2, 3 y 4 | ✓ | 1.5 |

### Validación de Datos No Cargados

| Opción | Comportamiento Esperado |
|--------|------------------------|
| 2 - Resumen | Si no hay datos: "No hay datos cargados. Use la opción 1" |
| 3 - Análisis | Si no hay datos: "No hay datos cargados. Use la opción 1" |
| 4 - Simulación | Si no hay datos: "No hay datos cargados. Use la opción 1" |

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 15 pts | Menú completo, repetitivo, todas las opciones funcionales, validación de datos |
| **Muy Bueno** | 12-14 pts | Menú funcional con todas las opciones implementadas |
| **Bueno** | 9-11 pts | Menú funcional con la mayoría de opciones |
| **Regular** | 5-8 pts | Menú básico con opciones faltantes o errores |
| **Insuficiente** | 0-4 pts | Menú no funcional o muy incompleto |

---

## 7. CLARIDAD, PROLIJIDAD Y ESTILO (5 puntos)

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| ESTILO-01 | Indentación consistente (4 espacios) | ✓ | 1.5 |
| ESTILO-02 | Comentarios explicativos en secciones clave | ✓ | 1.5 |
| ESTILO-03 | Estructura visual clara y organizada | ✓ | 1.0 |
| ESTILO-04 | Mensajes al usuario claros y profesionales | ✓ | 1.0 |

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 5 pts | Código perfectamente indentado, comentarios útiles, estructura clara |
| **Muy Bueno** | 4 pts | Código prolijo con buena estructura general |
| **Bueno** | 3 pts | Código legible pero con problemas menores de formato |
| **Regular** | 2 pts | Problemas de indentación o falta de claridad |
| **Insuficiente** | 0-1 pts | Código desordenado, sin comentarios, difícil de leer |

---

## Restricciones y Penalizaciones

### Elementos NO PERMITIDOS

| Elemento Prohibido | Penalización |
|--------------------|--------------|
| Uso de **listas** | -15 pts |
| Uso de **diccionarios** | -15 pts |
| Uso de **funciones propias** (`def`) | -15 pts |
| Uso de **archivos** (CSV, TXT, etc.) | -10 pts |
| Uso de **librerías externas** (excepto `math`) | -10 pts |
| **Código copiado** de otro estudiante | **0 pts + Sanción académica** |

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
| **Comprensión del código** | Explicar cada línea y su propósito | Puede reducir nota si no comprende |
| **Conceptos teóricos** | Definir variables, secuenciales, condicionales, repetitivas | Puede reducir nota si no sabe |
| **Decisiones de diseño** | Justificar elecciones de implementación | Evaluación cualitativa |
| **Modificaciones en vivo** | Realizar cambios solicitados por el docente | Puede reducir nota si no puede |
| **Vocabulario técnico** | Uso correcto de terminología | Evaluación cualitativa |

### Preguntas Típicas

1. ¿Qué es una variable y cuáles usaste?
2. ¿Por qué usaste `while` para validar y no otra estructura?
3. Explicá cómo funciona el `match-case` en tu menú
4. ¿Cuál es la diferencia entre `if-elif-else` y condicionales anidadas?
5. ¿Cómo funciona el `for` en la simulación?
6. ¿Qué pasa si cambio esta condición? (modificación en vivo)
7. ¿Por qué elegiste ese nombre para esta variable?
8. ¿Cómo validaste que los datos sean correctos?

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

### Variables (10%)
- [ ] Declaré `nombre_pais`, `poblacion`, `superficie`, `continente`
- [ ] Usé nombres significativos en snake_case
- [ ] Los tipos de datos son correctos (str, int, float)
- [ ] Las variables están inicializadas

### Secuenciales (15%)
- [ ] Uso `input()` para entrada de datos
- [ ] Convierto tipos con `int()` y `float()`
- [ ] Calculo la densidad correctamente
- [ ] Calculo el crecimiento acumulativo correctamente
- [ ] Formateo la salida con f-strings

### Condicionales (25%)
- [ ] Implementé `if` simple (población > 10M)
- [ ] Implementé `if-else` (superficie grande/pequeña)
- [ ] Implementé `if-elif-else` (clasificación poblacional)
- [ ] Implementé condicionales anidadas (análisis por continente)

### Match-Case (10%)
- [ ] Usé `match-case` para el menú (NO if-elif-else)
- [ ] Tengo casos para opciones 0, 1, 2, 3, 4
- [ ] Tengo `case _:` para opciones inválidas

### Repetitivas (20%)
- [ ] Usé `while True` para el menú principal
- [ ] Usé `while` para validar población > 0
- [ ] Usé `while` para validar superficie > 0
- [ ] Usé `for` con `range()` para la simulación
- [ ] Usé `break` para salir del menú

### Menú (15%)
- [ ] El menú muestra todas las opciones
- [ ] El menú se repite después de cada operación
- [ ] Todas las opciones funcionan correctamente
- [ ] Verifico si hay datos antes de opciones 2, 3, 4

### Estilo (5%)
- [ ] El código está bien indentado
- [ ] Hay comentarios explicativos
- [ ] Los mensajes son claros

### Restricciones
- [ ] NO usé listas
- [ ] NO usé diccionarios
- [ ] NO usé funciones `def`
- [ ] NO usé archivos externos
- [ ] El programa ejecuta sin errores

---

## Información de Contacto

Para consultas sobre esta rúbrica o el trabajo práctico, comunicarse con el docente a cargo durante los horarios de clase o por los canales oficiales de la cátedra.

---

**Cátedra de Programación 1 - Año 2026**

*Documento de evaluación oficial*