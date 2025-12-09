# Rúbrica de Evaluación - Trabajo Práctico Integrador Documento 3 (Final)

## Sistema de Gestión de Datos de Países - Listas Paralelas y Diccionarios

---

## Información General

| Aspecto | Detalle |
|---------|---------|
| **Materia** | Programación 1 |
| **Instancia** | Trabajo Práctico Integrador Final - Documento 3 |
| **Tema** | Listas Paralelas, Diccionarios, Archivos CSV, Ordenamiento y Estadísticas |
| **Puntaje Total** | 100 puntos |
| **Nota de Aprobación** | 60 puntos mínimo |
| **Requisito Adicional** | Defensa oral obligatoria |

---

## Resumen de Ponderación por Criterio

| # | Criterio de Evaluación | Peso | Puntos |
|---|------------------------|------|--------|
| 1 | Uso de Listas Paralelas Sincronizadas | 25% | 25 pts |
| 2 | Carga y Manejo de Archivos CSV | 15% | 15 pts |
| 3 | Uso de Diccionario como Acumulador | 10% | 10 pts |
| 4 | Algoritmo de Ordenamiento Burbuja | 15% | 15 pts |
| 5 | Búsquedas, Filtros y Estadísticas | 15% | 15 pts |
| 6 | Modularización con Funciones | 10% | 10 pts |
| 7 | Manejo de Excepciones | 5% | 5 pts |
| 8 | Documentación y Estilo | 5% | 5 pts |
| | **TOTAL** | **100%** | **100 pts** |

---

## Detalle de Criterios de Evaluación

---

## 1. USO DE LISTAS PARALELAS SINCRONIZADAS (25 puntos)

### Concepto Clave

Las **listas paralelas** son múltiples listas donde el índice `i` representa la misma entidad en todas las listas. Deben mantenerse **sincronizadas** en todas las operaciones.

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| LP-01 | Declaración de 4 listas paralelas globales | ✓ | 4.0 |
| LP-02 | Sincronización en `append()` (agregar a TODAS las listas) | ✓ | 5.0 |
| LP-03 | Recorrido con índice común (`for i in range(len(...)):`) | ✓ | 4.0 |
| LP-04 | Acceso correcto por índice en todas las listas | ✓ | 4.0 |
| LP-05 | Sincronización en carga de CSV (4 append simultáneos) | ✓ | 4.0 |
| LP-06 | Uso de `global` para modificar listas en funciones | ✓ | 4.0 |

### Detalle de Requisitos

#### LP-01: Declaración de Listas Paralelas - 4 puntos

| Requisito | Puntos |
|-----------|--------|
| Declara `nombres = []` | 1.0 |
| Declara `poblaciones = []` | 1.0 |
| Declara `superficies = []` | 1.0 |
| Declara `continentes = []` | 1.0 |

**Implementación requerida:**
```python
# Listas paralelas globales
nombres = []       # Lista de strings
poblaciones = []   # Lista de enteros
superficies = []   # Lista de enteros
continentes = []   # Lista de strings
```

#### LP-02: Sincronización en `append()` - 5 puntos

| Requisito | Puntos |
|-----------|--------|
| Al agregar país, usa `append()` en `nombres` | 1.25 |
| Al agregar país, usa `append()` en `poblaciones` | 1.25 |
| Al agregar país, usa `append()` en `superficies` | 1.25 |
| Al agregar país, usa `append()` en `continentes` | 1.25 |

**Implementación requerida:**
```python
# CRÍTICO: Agregar a TODAS las listas paralelas
nombres.append(nombre)
poblaciones.append(poblacion)
superficies.append(superficie)
continentes.append(continente)
```

#### LP-03: Recorrido con Índice Común - 4 puntos

| Requisito | Puntos |
|-----------|--------|
| Usa `for i in range(len(nombres)):` | 2.0 |
| Accede a todas las listas con el mismo índice `i` | 2.0 |

**Implementación requerida:**
```python
for i in range(len(nombres)):
    print(f"{nombres[i]}: {poblaciones[i]} hab., {superficies[i]} km², {continentes[i]}")
```

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 25 pts | Listas paralelas correctas, sincronización perfecta en todas las operaciones |
| **Muy Bueno** | 20-24 pts | Buen uso con mínimos problemas de sincronización |
| **Bueno** | 15-19 pts | Uso adecuado pero con algunos problemas |
| **Regular** | 8-14 pts | Problemas de sincronización evidentes |
| **Insuficiente** | 0-7 pts | No usa listas paralelas o están desincronizadas |

### Penalizaciones

| Situación | Penalización |
|-----------|--------------|
| Solo agrega a algunas listas (no sincronizado) | -5 pts por cada caso |
| Usa lista de diccionarios en lugar de listas paralelas | -25 pts (no cumple objetivo) |
| No usa listas | -25 pts (no cumple objetivo) |

---

## 2. CARGA Y MANEJO DE ARCHIVOS CSV (15 puntos)

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| CSV-01 | Apertura con `with open(..., encoding="utf-8")` | ✓ | 3.0 |
| CSV-02 | Saltar encabezado con `archivo.readline()` | ✓ | 2.0 |
| CSV-03 | Lectura línea por línea con `for linea in archivo:` | ✓ | 2.0 |
| CSV-04 | Uso de `strip()` para limpiar línea | ✓ | 2.0 |
| CSV-05 | Uso de `split(",")` para separar campos | ✓ | 2.0 |
| CSV-06 | Conversión con `int()` para campos numéricos | ✓ | 2.0 |
| CSV-07 | Captura `FileNotFoundError` | ✓ | 1.0 |
| CSV-08 | Captura `ValueError` e `IndexError` en líneas | ✓ | 1.0 |

### Detalle de Requisitos

#### CSV-01 a CSV-06: Lectura del Archivo - 13 puntos

**Implementación requerida:**
```python
def cargar_csv(ruta_archivo):
    global nombres, poblaciones, superficies, continentes

    # Reiniciar listas
    nombres = []
    poblaciones = []
    superficies = []
    continentes = []

    try:
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            archivo.readline()  # Saltar encabezado

            for linea in archivo:
                campos = linea.strip().split(",")

                nombres.append(campos[0])
                poblaciones.append(int(campos[1]))
                superficies.append(int(campos[2]))
                continentes.append(campos[3])

    except FileNotFoundError:
        print("Error: Archivo no encontrado")
```

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 15 pts | Lectura correcta, manejo de errores completo, datos convertidos |
| **Muy Bueno** | 12-14 pts | Lectura correcta con manejo básico de errores |
| **Bueno** | 9-11 pts | Lectura funcional con problemas menores |
| **Regular** | 5-8 pts | Lectura parcial o errores no manejados |
| **Insuficiente** | 0-4 pts | No lee CSV o errores graves |

### Penalizaciones

| Situación | Penalización |
|-----------|--------------|
| No usa `with open()` (usa `open()` sin cerrar) | -3 pts |
| No salta encabezado | -2 pts |
| No convierte a `int()` los campos numéricos | -2 pts |
| No captura `FileNotFoundError` (programa crashea) | -3 pts |

---

## 3. USO DE DICCIONARIO COMO ACUMULADOR (10 puntos)

### Concepto Clave

El **diccionario acumulador** es un patrón donde se usa un diccionario para contar o agrupar elementos. La clave identifica la categoría y el valor almacena el conteo.

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| DICT-01 | Crea diccionario vacío `conteo = {}` | ✓ | 2.0 |
| DICT-02 | Verifica existencia con `if clave in diccionario:` | ✓ | 3.0 |
| DICT-03 | Incrementa valor si existe | ✓ | 2.0 |
| DICT-04 | Inicializa en 1 si no existe | ✓ | 2.0 |
| DICT-05 | Recorre diccionario con `for clave in diccionario:` | ✓ | 1.0 |

### Implementación Requerida

```python
def contar_paises_por_continente():
    """Cuenta países por continente usando diccionario acumulador."""
    conteo = {}  # Diccionario vacío

    for i in range(len(continentes)):
        continente = continentes[i]

        if continente in conteo:
            conteo[continente] = conteo[continente] + 1
        else:
            conteo[continente] = 1

    return conteo
```

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 10 pts | Diccionario acumulador correcto para conteo por continente |
| **Muy Bueno** | 8-9 pts | Diccionario correcto con mínimos ajustes |
| **Bueno** | 6-7 pts | Uso funcional pero mejorable |
| **Regular** | 3-5 pts | Uso parcial o incorrecto |
| **Insuficiente** | 0-2 pts | No usa diccionarios |

### Penalizaciones

| Situación | Penalización |
|-----------|--------------|
| No usa diccionario para conteo por continente | -10 pts (no cumple objetivo) |
| Usa método `.get()` o `defaultdict` (no enseñado) | -3 pts |
| No verifica existencia con `in` | -3 pts |

---

## 4. ALGORITMO DE ORDENAMIENTO BURBUJA (15 puntos)

### Concepto Clave

El algoritmo **burbuja** compara elementos adyacentes e intercambia si están en orden incorrecto. **CRÍTICO:** Al usar listas paralelas, el intercambio debe realizarse en **TODAS las listas** para mantener la sincronización.

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| SORT-01 | Dos bucles `for` anidados correctos | ✓ | 3.0 |
| SORT-02 | Comparación de elementos adyacentes | ✓ | 2.0 |
| SORT-03 | Intercambio con variable auxiliar | ✓ | 2.0 |
| SORT-04 | Intercambio en lista `nombres` | ✓ | 2.0 |
| SORT-05 | Intercambio en lista `poblaciones` | ✓ | 2.0 |
| SORT-06 | Intercambio en lista `superficies` | ✓ | 2.0 |
| SORT-07 | Intercambio en lista `continentes` | ✓ | 2.0 |

### Implementación Requerida

```python
def ordenar_por_poblacion(ascendente=True):
    """Ordena las listas paralelas por población usando burbuja."""
    n = len(nombres)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if ascendente:
                debe_intercambiar = poblaciones[j] > poblaciones[j + 1]
            else:
                debe_intercambiar = poblaciones[j] < poblaciones[j + 1]

            if debe_intercambiar:
                # CRÍTICO: Intercambiar en TODAS las listas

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
```

### Por Qué es Crítico el Intercambio Sincronizado

```
ANTES del intercambio (datos sincronizados):
  Índice 0: Argentina - 45376763 - 2780400 - América
  Índice 1: Brasil    - 212559417 - 8515767 - América

Si solo intercambiamos poblaciones (INCORRECTO):
  Índice 0: Argentina - 212559417 - 2780400 - América  ← ERROR
  Índice 1: Brasil    - 45376763  - 8515767 - América  ← ERROR

Si intercambiamos en TODAS las listas (CORRECTO):
  Índice 0: Brasil    - 212559417 - 8515767 - América  ← OK
  Índice 1: Argentina - 45376763  - 2780400 - América  ← OK
```

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 15 pts | Burbuja correcto, intercambio en TODAS las listas |
| **Muy Bueno** | 12-14 pts | Ordenamiento correcto con intercambio casi completo |
| **Bueno** | 9-11 pts | Ordenamiento funcional pero con problemas de sincronización |
| **Regular** | 5-8 pts | Ordenamiento parcial o sin sincronización |
| **Insuficiente** | 0-4 pts | Ordenamiento incorrecto o ausente |

### Penalizaciones

| Situación | Penalización |
|-----------|--------------|
| Solo intercambia en una lista (datos corruptos) | -10 pts |
| Usa `sorted()` o `.sort()` | -15 pts (no cumple objetivo) |
| Usa `lambda` | -5 pts |
| No usa variable auxiliar para intercambio | -2 pts |
| Bucles `for` incorrectos | -3 pts |

---

## 5. BÚSQUEDAS, FILTROS Y ESTADÍSTICAS (15 puntos)

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| STAT-01 | Búsqueda de máximo con `for` (retorna índice) | ✓ | 3.0 |
| STAT-02 | Búsqueda de mínimo con `for` (retorna índice) | ✓ | 3.0 |
| STAT-03 | Cálculo de promedio con suma y división | ✓ | 3.0 |
| STAT-04 | Filtro por continente funcional | ✓ | 2.0 |
| STAT-05 | Filtro por rango de población | ✓ | 2.0 |
| STAT-06 | Búsqueda por nombre (parcial, case-insensitive) | ✓ | 2.0 |

### Detalle de Requisitos

#### STAT-01/02: Búsqueda de Máximo/Mínimo - 6 puntos

**Implementación requerida:**
```python
def obtener_indice_mayor_poblacion():
    """Busca el índice del país con mayor población."""
    if len(nombres) == 0:
        return -1

    indice_mayor = 0

    for i in range(len(poblaciones)):
        if poblaciones[i] > poblaciones[indice_mayor]:
            indice_mayor = i

    return indice_mayor
```

#### STAT-03: Cálculo de Promedio - 3 puntos

**Implementación requerida:**
```python
def calcular_promedio_poblacion():
    """Calcula el promedio de población."""
    if len(poblaciones) == 0:
        return 0.0

    suma = 0
    for i in range(len(poblaciones)):
        suma = suma + poblaciones[i]

    return suma / len(poblaciones)
```

#### STAT-04/05/06: Filtros - 6 puntos

**Implementación requerida:**
```python
def filtrar_por_continente(continente_buscar):
    """Filtra países por continente."""
    continente_lower = continente_buscar.lower()

    for i in range(len(nombres)):
        if continentes[i].lower() == continente_lower:
            print(f"- {nombres[i]}: {poblaciones[i]:,} hab.")
```

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 15 pts | Todas las funciones implementadas correctamente |
| **Muy Bueno** | 12-14 pts | Funciones correctas con mínimos ajustes |
| **Bueno** | 9-11 pts | Mayoría implementadas |
| **Regular** | 5-8 pts | Implementación parcial |
| **Insuficiente** | 0-4 pts | Faltan funciones críticas |

### Penalizaciones

| Situación | Penalización |
|-----------|--------------|
| Usa `max()` o `min()` con `key=lambda` | -5 pts |
| No usa `.lower()` en búsquedas | -2 pts |
| Divide por cero (sin verificar lista vacía) | -2 pts |

---

## 6. MODULARIZACIÓN CON FUNCIONES (10 puntos)

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| FUNC-01 | Función `cargar_csv()` | ✓ | 1.5 |
| FUNC-02 | Función `agregar_pais()` | ✓ | 1.5 |
| FUNC-03 | Función `mostrar_todos_los_paises()` | ✓ | 1.0 |
| FUNC-04 | Funciones de ordenamiento (al menos 2) | ✓ | 1.5 |
| FUNC-05 | Funciones de filtrado (al menos 2) | ✓ | 1.5 |
| FUNC-06 | Función `mostrar_estadisticas()` | ✓ | 1.0 |
| FUNC-07 | Función `main()` con `match-case` | ✓ | 1.0 |
| FUNC-08 | Uso de `if __name__ == "__main__": main()` | ✓ | 1.0 |

### Funciones Obligatorias

| Función | Retorno | Descripción |
|---------|---------|-------------|
| `cargar_csv(ruta)` | `int` | Lee CSV y carga en listas paralelas |
| `agregar_pais()` | `None` | Solicita datos y agrega a las listas |
| `mostrar_todos_los_paises()` | `None` | Muestra todos los países |
| `buscar_pais(texto)` | `None` | Busca y muestra coincidencias |
| `filtrar_por_continente(cont)` | `None` | Filtra por continente |
| `ordenar_por_poblacion(asc)` | `None` | Ordena las listas |
| `contar_paises_por_continente()` | `dict` | Diccionario acumulador |
| `mostrar_estadisticas()` | `None` | Muestra estadísticas |
| `main()` | `None` | Orquesta el programa |

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 10 pts | Todas las funciones con responsabilidad única |
| **Muy Bueno** | 8-9 pts | Funciones correctas con mínimos ajustes |
| **Bueno** | 6-7 pts | Mayoría de funciones correctas |
| **Regular** | 3-5 pts | Funciones presentes pero mal organizadas |
| **Insuficiente** | 0-2 pts | Sin modularización adecuada |

---

## 7. MANEJO DE EXCEPCIONES (5 puntos)

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| EXC-01 | `try/except FileNotFoundError` en lectura CSV | ✓ | 1.5 |
| EXC-02 | `try/except ValueError` en conversión de datos CSV | ✓ | 1.0 |
| EXC-03 | `try/except ValueError` en entrada de datos numéricos | ✓ | 1.5 |
| EXC-04 | Mensajes de error claros | ✓ | 1.0 |

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 5 pts | Excepciones en todos los puntos críticos |
| **Muy Bueno** | 4 pts | Excepciones en mayoría de casos |
| **Bueno** | 3 pts | Excepciones básicas |
| **Regular** | 1-2 pts | Algunas excepciones faltantes |
| **Insuficiente** | 0 pts | Sin manejo de excepciones |

---

## 8. DOCUMENTACIÓN Y ESTILO (5 puntos)

### Requisitos Evaluados

| Código | Requisito | Obligatorio | Puntos |
|--------|-----------|-------------|--------|
| DOC-01 | Docstring en funciones principales | ✓ | 2.0 |
| DOC-02 | Comentarios explicativos en secciones críticas | ○ | 1.0 |
| DOC-03 | Indentación consistente (4 espacios) | ✓ | 1.0 |
| DOC-04 | Encabezado del programa | ○ | 1.0 |

### Escala de Calificación

| Nivel | Rango | Descripción |
|-------|-------|-------------|
| **Excelente** | 5 pts | Documentación completa, código legible |
| **Muy Bueno** | 4 pts | Buena documentación |
| **Bueno** | 3 pts | Documentación básica |
| **Regular** | 1-2 pts | Poca documentación |
| **Insuficiente** | 0 pts | Sin documentación |

---

## Restricciones y Penalizaciones

### Elementos NO PERMITIDOS

| Elemento Prohibido | Penalización |
|--------------------|--------------|
| Uso de **clases** (`class`) | -15 pts |
| Uso de **lambda** | -10 pts |
| Uso de **list comprehension** | -5 pts |
| Uso de **sorted()** con `key` | -10 pts |
| Uso de **max()/min()** con `key` | -5 pts |
| Uso de **librerías externas** | -10 pts |
| **Lista de diccionarios** en lugar de listas paralelas | -25 pts |
| **Código copiado** de otro estudiante | **0 pts + Sanción académica** |

### Elementos OBLIGATORIOS

| Elemento | Penalización si falta |
|----------|----------------------|
| Listas paralelas sincronizadas | -25 pts (no cumple objetivo) |
| Diccionario acumulador | -10 pts |
| Lectura de archivo CSV | -15 pts |
| Algoritmo burbuja con intercambio sincronizado | -15 pts |
| Funciones (`def`) | -10 pts |
| `match-case` en menú | -5 pts |

### Penalizaciones Adicionales

| Situación | Penalización |
|-----------|--------------|
| El programa no ejecuta (errores de sintaxis) | -20 pts |
| El programa tiene errores de ejecución graves | -10 pts |
| Datos corruptos después de ordenar (no sincronizado) | -15 pts |
| No se presenta el informe escrito | -10 pts |
| Informe incompleto | -5 pts |

---

## Defensa Oral

### Importancia

> **La defensa oral es OBLIGATORIA e INDISPENSABLE para la aprobación.**
>
> Sin defensa oral aprobada, la nota del trabajo será **0 (cero)** independientemente del puntaje obtenido en el código.

### Aspectos Evaluados

| Aspecto | Descripción | Impacto |
|---------|-------------|---------|
| **Comprensión de listas** | Explicar qué es una lista, operaciones básicas | Puede reducir nota |
| **Comprensión de listas paralelas** | Explicar qué son, por qué se sincronizan | **Crítico** |
| **Comprensión de diccionarios** | Explicar qué es, cómo se usa como acumulador | Puede reducir nota |
| **Manejo de archivos CSV** | Explicar lectura línea por línea | Puede reducir nota |
| **Algoritmo burbuja** | Explicar paso a paso, por qué intercambiar en todas las listas | **Crítico** |
| **Modificaciones en vivo** | Realizar cambios solicitados por el docente | Puede reducir nota |

### Preguntas Típicas

#### Listas y Listas Paralelas
1. ¿Qué es una lista? ¿Cómo se agrega un elemento?
2. ¿Qué son las listas paralelas? ¿Por qué se llaman "sincronizadas"?
3. ¿Qué pasa si agrego un país solo a la lista de nombres pero no a las demás?
4. ¿Por qué usas `for i in range(len(nombres)):` en lugar de `for nombre in nombres:`?

#### Diccionarios
5. ¿Qué es un diccionario?
6. ¿Cómo usaste el diccionario como acumulador?
7. ¿Por qué verificas con `if continente in conteo:` antes de incrementar?

#### Archivos CSV
8. ¿Cómo se lee un archivo CSV línea por línea?
9. ¿Para qué sirve `strip()` y `split(",")`?
10. ¿Qué excepciones manejaste en la lectura del archivo?

#### Ordenamiento
11. ¿Cómo funciona el algoritmo de ordenamiento burbuja?
12. **¿Por qué es CRÍTICO intercambiar en TODAS las listas al ordenar?**
13. ¿Qué pasaría si solo intercambiaras en la lista de poblaciones?
14. Muéstrame paso a paso cómo ordenas 3 países por población.

#### Modificaciones en Vivo
15. Agregá un filtro por densidad poblacional (modificación en vivo)
16. Modificá el ordenamiento para ordenar por densidad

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

### Listas Paralelas (25%)
- [ ] Declaré las 4 listas paralelas globales
- [ ] Al agregar país, uso `append()` en TODAS las listas
- [ ] Recorro con `for i in range(len(nombres)):`
- [ ] Al cargar CSV, agrego a las 4 listas simultáneamente
- [ ] Uso `global` cuando modifico listas en funciones

### Archivos CSV (15%)
- [ ] Uso `with open(..., encoding="utf-8")`
- [ ] Salto el encabezado con `readline()`
- [ ] Uso `strip()` y `split(",")`
- [ ] Convierto a `int()` los campos numéricos
- [ ] Capturo `FileNotFoundError`

### Diccionario Acumulador (10%)
- [ ] Creo diccionario vacío `conteo = {}`
- [ ] Verifico existencia con `if clave in conteo:`
- [ ] Incremento si existe, inicializo si no existe
- [ ] Recorro con `for clave in conteo:`

### Ordenamiento Burbuja (15%)
- [ ] Uso dos `for` anidados
- [ ] Comparo elementos adyacentes
- [ ] Uso variable auxiliar para intercambio
- [ ] **Intercambio en TODAS las listas paralelas**

### Búsquedas y Estadísticas (15%)
- [ ] Búsqueda de máximo/mínimo con `for` (retorna índice)
- [ ] Cálculo de promedio con suma y división
- [ ] Filtros funcionales (continente, población)
- [ ] Búsqueda por nombre case-insensitive

### Funciones (10%)
- [ ] Todas las funciones principales implementadas
- [ ] `main()` con `match-case`
- [ ] `if __name__ == "__main__": main()`

### Excepciones (5%)
- [ ] `try/except` en lectura de archivo
- [ ] `try/except` en entradas numéricas

### Restricciones
- [ ] NO usé clases
- [ ] NO usé lambda
- [ ] NO usé list comprehension
- [ ] NO usé sorted() con key
- [ ] NO usé lista de diccionarios
- [ ] SÍ usé listas paralelas (obligatorio)
- [ ] SÍ usé diccionario acumulador (obligatorio)
- [ ] El programa ejecuta sin errores
- [ ] Los datos NO se corrompen al ordenar

---

## Comparación: Documento 2 vs Documento 3

| Aspecto | Documento 2 | Documento 3 |
|---------|-------------|-------------|
| Listas | **Prohibido** | **Obligatorio** |
| Listas paralelas | No aplica | **Obligatorio** |
| Diccionarios | **Prohibido** | **Obligatorio** (acumulador) |
| Archivos CSV | **Prohibido** | **Obligatorio** |
| Ordenamiento | No aplica | **Burbuja obligatorio** |
| Datos | Un solo país | Múltiples países |
| Funciones | Obligatorio | Obligatorio |
| Excepciones | Obligatorio | Obligatorio |
| `match-case` | En `main()` | En `main()` |

---

## Información de Contacto

Para consultas sobre esta rúbrica o el trabajo práctico, comunicarse con el docente a cargo durante los horarios de clase o por los canales oficiales de la cátedra.

---

**Cátedra de Programación 1 - Año 2026**

*Documento de evaluación oficial - Trabajo Práctico Integrador Final*