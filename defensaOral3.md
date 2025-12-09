# Preguntas para Defensa Oral - Trabajo Práctico Integrador Documento 3 (Final)

## Banco de Preguntas de Alta Complejidad

---

## Información para el Docente

Este documento contiene **20 preguntas de alta complejidad** diseñadas para evaluar la comprensión profunda del estudiante sobre listas paralelas, diccionarios, archivos CSV y algoritmo de ordenamiento burbuja. Las preguntas están formuladas para:

1. **Detectar fraude académico** o uso directo de IA sin comprensión
2. **Evaluar pensamiento crítico** sobre sincronización de datos
3. **Verificar dominio conceptual** de estructuras de datos
4. **Comprobar autoría** mediante preguntas sobre decisiones de diseño

### Instrucciones de Uso

- Seleccionar **mínimo 5 preguntas** de diferentes categorías
- El estudiante debe responder **sin acceso al código** (o con acceso limitado)
- Evaluar no solo la respuesta correcta sino la **justificación y razonamiento**
- Prestar atención a respuestas **memorizadas vs. comprendidas**
- Solicitar **modificaciones en vivo** para verificar comprensión real

### Señales de Alerta (posible fraude)

- No puede explicar qué son las listas paralelas ni por qué se sincronizan
- No entiende por qué el intercambio debe hacerse en TODAS las listas al ordenar
- No puede explicar cómo funciona el diccionario acumulador
- No sabe qué hace `strip()` y `split(",")` en la lectura del CSV
- No puede hacer un intercambio burbuja paso a paso en pizarra
- Confunde índice con elemento de lista

---

## CATEGORÍA A: Listas y Listas Paralelas

---

### Pregunta 1: Concepto de Lista y Operaciones Básicas

**Pregunta:**
Explicá qué es una lista en Python. Luego, mostrame cómo se declara una lista vacía, cómo se agrega un elemento con `append()`, cómo se accede a un elemento por índice, y qué devuelve `len()`. ¿Qué pasa si intento acceder a un índice que no existe?

**Respuesta Esperada:**

**¿Qué es una lista?**

Una lista es una **estructura de datos ordenada y mutable** que puede contener múltiples elementos de cualquier tipo.

```python
# Declaración de lista vacía
nombres = []

# También válido (pero menos común):
nombres = list()

# Agregar elementos con append()
nombres.append("Argentina")
nombres.append("Brasil")
nombres.append("Chile")
# nombres = ["Argentina", "Brasil", "Chile"]

# Acceso por índice (empieza en 0)
print(nombres[0])  # "Argentina"
print(nombres[1])  # "Brasil"
print(nombres[2])  # "Chile"

# len() devuelve la cantidad de elementos
print(len(nombres))  # 3

# Índice negativo (desde el final)
print(nombres[-1])  # "Chile" (último elemento)
```

**Si accedo a un índice que no existe:**

```python
nombres = ["Argentina", "Brasil", "Chile"]
print(nombres[5])  # IndexError: list index out of range
```

Python lanza una excepción `IndexError` porque el índice 5 está fuera del rango válido (0, 1, 2).

**Justificación de Evaluación:**
Evalúa:
- Comprensión básica de listas
- Conocimiento de operaciones fundamentales
- Entendimiento de índices y errores

---

### Pregunta 2: Concepto de Listas Paralelas y Sincronización

**Pregunta:**
En tu programa usás 4 listas: `nombres`, `poblaciones`, `superficies`, `continentes`. ¿Qué son las "listas paralelas"? ¿Por qué se llaman "sincronizadas"? ¿Qué representa el índice 0 en cada una de estas listas?

**Respuesta Esperada:**

**¿Qué son las listas paralelas?**

Las **listas paralelas** son múltiples listas donde los elementos en la **misma posición (índice)** corresponden a la **misma entidad**. En mi programa, las 4 listas representan atributos de países:

```python
nombres = ["Argentina", "Brasil", "Chile"]
poblaciones = [45376763, 212559417, 19116201]
superficies = [2780400, 8515767, 756102]
continentes = ["América", "América", "América"]

# El índice 0 en TODAS las listas representa a Argentina:
# nombres[0]      = "Argentina"
# poblaciones[0]  = 45376763
# superficies[0]  = 2780400
# continentes[0]  = "América"

# El índice 1 representa a Brasil
# El índice 2 representa a Chile
```

**¿Por qué se llaman "sincronizadas"?**

Se llaman **sincronizadas** porque deben mantenerse "en sincronía" en todas las operaciones:

1. **Al agregar un país**: Debo hacer `append()` en TODAS las listas
2. **Al eliminar un país**: Debo eliminar el mismo índice en TODAS las listas
3. **Al ordenar**: Debo intercambiar el mismo índice en TODAS las listas

Si pierdo la sincronización, los datos quedan **corruptos**:

```
SINCRONIZADO (correcto):
  Índice 0: Argentina - 45376763 - 2780400 - América
  Índice 1: Brasil    - 212559417 - 8515767 - América

DESINCRONIZADO (incorrecto):
  Índice 0: Argentina - 212559417 - 2780400 - América  ← ERROR: Argentina NO tiene 212M
  Índice 1: Brasil    - 45376763  - 8515767 - América  ← ERROR: Brasil NO tiene 45M
```

**Justificación de Evaluación:**
Evalúa:
- Comprensión del concepto fundamental del trabajo
- Entendimiento de la relación entre listas
- Capacidad de explicar sincronización

---

### Pregunta 3: ¿Qué Pasa Si No Sincronizo las Listas?

**Pregunta:**
Imaginá que al agregar un país nuevo, solo hacés `nombres.append("México")` pero te olvidás de agregar a las otras 3 listas. ¿Qué problemas causaría esto? ¿Qué error vería el usuario al intentar mostrar todos los países?

**Respuesta Esperada:**

**Escenario del error:**

```python
# Estado inicial correcto
nombres = ["Argentina", "Brasil"]      # len = 2
poblaciones = [45376763, 212559417]    # len = 2
superficies = [2780400, 8515767]       # len = 2
continentes = ["América", "América"]   # len = 2

# Agrego solo a nombres (ERROR)
nombres.append("México")

# Estado después del error
nombres = ["Argentina", "Brasil", "México"]  # len = 3
poblaciones = [45376763, 212559417]          # len = 2
superficies = [2780400, 8515767]             # len = 2
continentes = ["América", "América"]         # len = 2
```

**¿Qué pasa al mostrar todos los países?**

```python
def mostrar_todos_los_paises():
    for i in range(len(nombres)):  # range(3) → 0, 1, 2
        print(f"País: {nombres[i]}")
        print(f"Población: {poblaciones[i]}")  # ← ERROR en i=2
```

**Cuando i = 2:**
- `nombres[2]` → "México" (existe)
- `poblaciones[2]` → **IndexError: list index out of range**

El programa **crashea** porque `poblaciones` solo tiene 2 elementos (índices 0 y 1).

**Otros problemas potenciales:**

1. **Estadísticas incorrectas**: El promedio de población sería incorrecto
2. **Ordenamiento corrupto**: Si ordeno, las listas quedarían aún más desincronizadas
3. **Filtros fallidos**: Al filtrar por continente, México no tendría continente asignado

**Por eso es CRÍTICO agregar a TODAS las listas:**

```python
# Correcto
nombres.append("México")
poblaciones.append(128932753)
superficies.append(1964375)
continentes.append("América")
```

**Justificación de Evaluación:**
Evalúa:
- Comprensión de las consecuencias de la desincronización
- Capacidad de predecir errores
- Pensamiento sobre integridad de datos

---

## CATEGORÍA B: Archivos CSV

---

### Pregunta 4: Lectura de Archivo CSV Paso a Paso

**Pregunta:**
Explicá paso a paso qué hace cada línea de este código que lee el archivo CSV:

```python
with open(ruta_archivo, "r", encoding="utf-8") as archivo:
    archivo.readline()
    for linea in archivo:
        campos = linea.strip().split(",")
        nombres.append(campos[0])
        poblaciones.append(int(campos[1]))
```

**Respuesta Esperada:**

**Línea 1: `with open(ruta_archivo, "r", encoding="utf-8") as archivo:`**

- `open()`: Función que abre un archivo
- `ruta_archivo`: Variable con la ruta (ej: "paises.csv")
- `"r"`: Modo lectura (read)
- `encoding="utf-8"`: Codificación para caracteres especiales (tildes, ñ)
- `with ... as archivo`: Context manager que cierra el archivo automáticamente al terminar
- `archivo`: Variable que representa el archivo abierto

**Línea 2: `archivo.readline()`**

- Lee **una línea** del archivo (la primera)
- **Propósito**: Saltar el encabezado ("nombre,poblacion,superficie,continente")
- El resultado se descarta (no se guarda en variable)

**Línea 3: `for linea in archivo:`**

- Itera sobre las **líneas restantes** del archivo
- Cada iteración, `linea` contiene una string como `"Argentina,45376763,2780400,América\n"`

**Línea 4: `campos = linea.strip().split(",")`**

- `strip()`: Elimina espacios en blanco y saltos de línea (`\n`) del inicio y final
  - `"Argentina,45376763,2780400,América\n"` → `"Argentina,45376763,2780400,América"`
- `split(",")`: Separa la string por comas, creando una lista
  - `"Argentina,45376763,2780400,América"` → `["Argentina", "45376763", "2780400", "América"]`
- `campos`: Lista con los 4 valores de esa línea

**Línea 5: `nombres.append(campos[0])`**

- `campos[0]`: Primer elemento ("Argentina")
- `append()`: Lo agrega a la lista `nombres`

**Línea 6: `poblaciones.append(int(campos[1]))`**

- `campos[1]`: Segundo elemento ("45376763")
- `int()`: Convierte de string a entero (45376763)
- `append()`: Lo agrega a la lista `poblaciones`

**Ejemplo completo con el archivo:**

```csv
nombre,poblacion,superficie,continente
Argentina,45376763,2780400,América
Brasil,212559417,8515767,América
```

```
Iteración 1:
  linea = "Argentina,45376763,2780400,América\n"
  campos = ["Argentina", "45376763", "2780400", "América"]
  nombres = ["Argentina"]
  poblaciones = [45376763]

Iteración 2:
  linea = "Brasil,212559417,8515767,América\n"
  campos = ["Brasil", "212559417", "8515767", "América"]
  nombres = ["Argentina", "Brasil"]
  poblaciones = [45376763, 212559417]
```

**Justificación de Evaluación:**
Evalúa:
- Comprensión detallada de lectura de archivos
- Conocimiento de métodos de strings
- Capacidad de trazar ejecución

---

### Pregunta 5: ¿Por Qué Usar `strip()` y `split(",")`?

**Pregunta:**
¿Qué pasaría si no usaras `strip()` antes de `split(",")`? ¿Y qué pasaría si el archivo CSV usara punto y coma (`;`) como separador en lugar de coma?

**Respuesta Esperada:**

**Sin `strip()`:**

```python
# Línea del archivo incluye salto de línea
linea = "Argentina,45376763,2780400,América\n"

# Sin strip()
campos = linea.split(",")
# campos = ["Argentina", "45376763", "2780400", "América\n"]
#                                                       ^^
#                                           El \n queda pegado al último campo

continentes.append(campos[3])
# continentes = ["América\n"]  ← Tiene el salto de línea

# Al comparar:
if continentes[0] == "América":  # False, porque es "América\n"
    print("Coincide")  # No se ejecuta
```

**Problemas:**
1. Los filtros por continente **no funcionarían** correctamente
2. Las comparaciones de strings **fallarían**
3. Al mostrar datos, podrían aparecer **líneas en blanco** inesperadas

**Con otro separador (`;`):**

Si el archivo usa punto y coma:
```csv
nombre;poblacion;superficie;continente
Argentina;45376763;2780400;América
```

```python
# Con split(",") - INCORRECTO
campos = "Argentina;45376763;2780400;América".split(",")
# campos = ["Argentina;45376763;2780400;América"]
# Solo UN elemento, no se separó

# La solución es cambiar el separador:
campos = linea.strip().split(";")
# campos = ["Argentina", "45376763", "2780400", "América"]
```

**Conclusión:**
- `strip()` es **esencial** para limpiar caracteres invisibles
- El separador en `split()` debe **coincidir** con el formato del archivo

**Justificación de Evaluación:**
Evalúa:
- Comprensión del propósito de cada método
- Capacidad de predecir errores sutiles
- Entendimiento de formatos de archivo

---

### Pregunta 6: Manejo de Errores en la Lectura del CSV

**Pregunta:**
En tu función `cargar_csv()`, ¿qué excepciones capturás y por qué? Si una línea del archivo tiene datos corruptos (ej: "México,ABC,1964375,América"), ¿qué pasa con esa línea y con el resto del archivo?

**Respuesta Esperada:**

**Excepciones capturadas:**

```python
def cargar_csv(ruta_archivo):
    try:
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            # ...
            for linea in archivo:
                try:
                    campos = linea.strip().split(",")
                    nombres.append(campos[0])
                    poblaciones.append(int(campos[1]))  # Puede fallar
                    superficies.append(int(campos[2]))
                    continentes.append(campos[3])       # Puede fallar
                except (ValueError, IndexError):
                    print(f"Error en línea {numero_linea}, omitida.")
    except FileNotFoundError:
        print("Archivo no encontrado")
```

**Excepciones y sus causas:**

| Excepción | Causa | Ejemplo |
|-----------|-------|---------|
| `FileNotFoundError` | Archivo no existe | `open("noexiste.csv")` |
| `ValueError` | `int()` no puede convertir | `int("ABC")` |
| `IndexError` | Faltan campos en la línea | `campos[3]` cuando solo hay 2 |

**Escenario: Línea con datos corruptos**

Archivo:
```csv
nombre,poblacion,superficie,continente
Argentina,45376763,2780400,América
México,ABC,1964375,América
Chile,19116201,756102,América
```

**Flujo de ejecución:**

1. **Línea "Argentina,..."**: Se procesa correctamente ✓
2. **Línea "México,ABC,..."**:
   - `int("ABC")` lanza `ValueError`
   - Se captura en el `except`
   - Se muestra "Error en línea 3, omitida."
   - El bucle `for` **continúa** con la siguiente línea
3. **Línea "Chile,..."**: Se procesa correctamente ✓

**Resultado final:**
```python
nombres = ["Argentina", "Chile"]      # México no se cargó
poblaciones = [45376763, 19116201]
superficies = [2780400, 756102]
continentes = ["América", "América"]
```

**¿Por qué el try/except está DENTRO del for?**

- Si estuviera FUERA, al fallar una línea **saldría del bucle** y no leería el resto
- DENTRO del for, captura el error de **esa línea** y continúa con las demás

**Justificación de Evaluación:**
Evalúa:
- Comprensión de manejo de excepciones
- Diseño robusto para datos reales
- Ubicación estratégica del try/except

---

## CATEGORÍA C: Algoritmo de Ordenamiento Burbuja

---

### Pregunta 7: Explicación del Algoritmo Burbuja

**Pregunta:**
Explicá con tus palabras cómo funciona el algoritmo de ordenamiento burbuja. ¿Por qué se llama "burbuja"? ¿Cuántas comparaciones hace aproximadamente para ordenar una lista de N elementos?

**Respuesta Esperada:**

**¿Cómo funciona?**

El algoritmo burbuja compara **elementos adyacentes** (vecinos) y los **intercambia** si están en el orden incorrecto. Repite este proceso varias veces hasta que la lista esté ordenada.

```python
# Lista inicial: [64, 34, 25, 12]

# Primera pasada:
[64, 34, 25, 12]  → Compara 64 y 34 → Intercambia
[34, 64, 25, 12]  → Compara 64 y 25 → Intercambia
[34, 25, 64, 12]  → Compara 64 y 12 → Intercambia
[34, 25, 12, 64]  → 64 está en su posición final

# Segunda pasada:
[34, 25, 12, 64]  → Compara 34 y 25 → Intercambia
[25, 34, 12, 64]  → Compara 34 y 12 → Intercambia
[25, 12, 34, 64]  → 34 está en su posición

# Tercera pasada:
[25, 12, 34, 64]  → Compara 25 y 12 → Intercambia
[12, 25, 34, 64]  → Ordenado!
```

**¿Por qué se llama "burbuja"?**

Porque los elementos **más grandes "flotan"** hacia el final de la lista, como burbujas que suben a la superficie del agua. En cada pasada, el elemento más grande no procesado "burbujea" hasta su posición correcta.

**Cantidad de comparaciones:**

- Primera pasada: N-1 comparaciones
- Segunda pasada: N-2 comparaciones
- ...
- Última pasada: 1 comparación

Total: (N-1) + (N-2) + ... + 1 = **N*(N-1)/2** ≈ **N²/2**

Para N=30 países: 30*29/2 = **435 comparaciones** (en el peor caso)

**Código con los dos bucles:**

```python
n = len(nombres)
for i in range(n - 1):           # Pasadas
    for j in range(n - 1 - i):   # Comparaciones
        if poblaciones[j] > poblaciones[j + 1]:
            # Intercambiar...
```

- El bucle externo (`i`) controla las **pasadas**
- El bucle interno (`j`) hace las **comparaciones** de esa pasada
- `n - 1 - i` porque en cada pasada hay un elemento menos que revisar

**Justificación de Evaluación:**
Evalúa:
- Comprensión conceptual del algoritmo
- Capacidad de explicar con ejemplos
- Conocimiento de complejidad

---

### Pregunta 8: ¿Por Qué Intercambiar en TODAS las Listas?

**Pregunta:**
Esta es la pregunta más importante del trabajo: Al ordenar por población usando burbuja, ¿por qué debés intercambiar los elementos en las 4 listas (`nombres`, `poblaciones`, `superficies`, `continentes`) y no solo en `poblaciones`? Explicá con un ejemplo concreto qué pasaría si solo intercambiaras en `poblaciones`.

**Respuesta Esperada:**

**El problema:**

Tengo listas paralelas donde el índice representa la misma entidad:

```
ANTES de ordenar:
  Índice 0: Argentina - 45,376,763  - 2,780,400 - América
  Índice 1: Brasil    - 212,559,417 - 8,515,767 - América
```

Quiero ordenar por población (menor a mayor). Brasil tiene más población, así que debería quedar al final.

**Si SOLO intercambio en poblaciones (INCORRECTO):**

```python
# Solo intercambio poblaciones
aux = poblaciones[0]
poblaciones[0] = poblaciones[1]
poblaciones[1] = aux

# Resultado:
nombres = ["Argentina", "Brasil"]        # NO cambió
poblaciones = [212559417, 45376763]      # SÍ cambió
superficies = [2780400, 8515767]         # NO cambió
continentes = ["América", "América"]     # NO cambió
```

**Estado corrupto:**
```
  Índice 0: Argentina - 212,559,417 - 2,780,400 - América
  Índice 1: Brasil    - 45,376,763  - 8,515,767 - América
```

**¡ABSURDO!** Ahora el sistema dice que:
- Argentina tiene 212 millones de habitantes (falso, tiene 45M)
- Brasil tiene 45 millones de habitantes (falso, tiene 212M)

Los datos están **CORRUPTOS**. Perdí la relación entre el nombre y su población.

**Si intercambio en TODAS las listas (CORRECTO):**

```python
# Intercambiar nombres
aux = nombres[0]
nombres[0] = nombres[1]
nombres[1] = aux

# Intercambiar poblaciones
aux = poblaciones[0]
poblaciones[0] = poblaciones[1]
poblaciones[1] = aux

# Intercambiar superficies
aux = superficies[0]
superficies[0] = superficies[1]
superficies[1] = aux

# Intercambiar continentes
aux = continentes[0]
continentes[0] = continentes[1]
continentes[1] = aux
```

**Resultado correcto:**
```
  Índice 0: Brasil    - 212,559,417 - 8,515,767 - América
  Índice 1: Argentina - 45,376,763  - 2,780,400 - América
```

Ahora Brasil sigue teniendo sus datos correctos, solo cambió su posición.

**Analogía:**
Es como mover fichas de un tablero. Si muevo la ficha "Argentina" a otra casilla, toda la información de Argentina debe moverse junto con ella.

**Justificación de Evaluación:**
Evalúa:
- **COMPRENSIÓN CRÍTICA** del concepto central del trabajo
- Capacidad de explicar con datos concretos
- Entendimiento de integridad de datos

---

### Pregunta 9: Trazar el Algoritmo en Pizarra

**Pregunta:**
Tenés estas listas con 3 países. Mostrá paso a paso cómo quedan las listas después de ordenar por población de menor a mayor usando burbuja:

```python
nombres = ["Brasil", "Argentina", "Chile"]
poblaciones = [212559417, 45376763, 19116201]
```

**Respuesta Esperada:**

**Estado inicial:**
```
Índice 0: Brasil    - 212,559,417
Índice 1: Argentina - 45,376,763
Índice 2: Chile     - 19,116,201
```

**Primera pasada (i=0):**

n = 3, rango del j: 0, 1 (n-1-i = 2)

**j=0:** Comparar índices 0 y 1
- `poblaciones[0] > poblaciones[1]` → `212559417 > 45376763` → **TRUE**
- Intercambiar en TODAS las listas

```
Índice 0: Argentina - 45,376,763
Índice 1: Brasil    - 212,559,417
Índice 2: Chile     - 19,116,201
```

**j=1:** Comparar índices 1 y 2
- `poblaciones[1] > poblaciones[2]` → `212559417 > 19116201` → **TRUE**
- Intercambiar en TODAS las listas

```
Índice 0: Argentina - 45,376,763
Índice 1: Chile     - 19,116,201
Índice 2: Brasil    - 212,559,417  ← Brasil está en posición final
```

**Segunda pasada (i=1):**

Rango del j: 0 (n-1-i = 1)

**j=0:** Comparar índices 0 y 1
- `poblaciones[0] > poblaciones[1]` → `45376763 > 19116201` → **TRUE**
- Intercambiar en TODAS las listas

```
Índice 0: Chile     - 19,116,201
Índice 1: Argentina - 45,376,763
Índice 2: Brasil    - 212,559,417
```

**Resultado final:**
```python
nombres = ["Chile", "Argentina", "Brasil"]
poblaciones = [19116201, 45376763, 212559417]
```

Ordenado de menor a mayor población ✓

**Resumen de intercambios:**
1. Brasil ↔ Argentina (Brasil baja)
2. Brasil ↔ Chile (Brasil sigue bajando)
3. Argentina ↔ Chile (Argentina baja)

**Justificación de Evaluación:**
Evalúa:
- Capacidad de ejecutar el algoritmo manualmente
- Comprensión paso a paso
- **Crítico para detectar fraude** (si no puede hacerlo, no escribió el código)

---

## CATEGORÍA D: Diccionario como Acumulador

---

### Pregunta 10: ¿Qué es un Diccionario y Cómo lo Usás?

**Pregunta:**
Explicá qué es un diccionario en Python. En tu programa, ¿dónde usás un diccionario? ¿Cuáles son las claves y cuáles son los valores en ese diccionario?

**Respuesta Esperada:**

**¿Qué es un diccionario?**

Un diccionario es una estructura de datos que almacena pares **clave-valor**. Cada clave es única y permite acceder a su valor asociado.

```python
# Ejemplo de diccionario
persona = {
    "nombre": "Juan",
    "edad": 25,
    "ciudad": "Buenos Aires"
}

# Acceso por clave
print(persona["nombre"])  # "Juan"
print(persona["edad"])    # 25
```

**¿Dónde uso un diccionario en mi programa?**

En la función `contar_paises_por_continente()`:

```python
def contar_paises_por_continente():
    conteo = {}  # Diccionario vacío

    for i in range(len(continentes)):
        continente = continentes[i]

        if continente in conteo:
            conteo[continente] = conteo[continente] + 1
        else:
            conteo[continente] = 1

    return conteo
```

**Claves y valores:**

| Clave | Valor | Significado |
|-------|-------|-------------|
| "América" | 6 | Hay 6 países de América |
| "Europa" | 8 | Hay 8 países de Europa |
| "Asia" | 5 | Hay 5 países de Asia |
| "Oceanía" | 2 | Hay 2 países de Oceanía |
| "África" | 5 | Hay 5 países de África |

**Resultado ejemplo:**
```python
conteo = {
    "América": 6,
    "Europa": 8,
    "Asia": 5,
    "Oceanía": 2,
    "África": 5
}
```

**¿Por qué diccionario y no listas?**

- Con diccionario, puedo acceder directamente: `conteo["América"]`
- Con listas, necesitaría buscar la posición de "América" primero
- El diccionario agrupa automáticamente por categoría

**Justificación de Evaluación:**
Evalúa:
- Comprensión de diccionarios
- Conocimiento de su aplicación en el programa
- Diferencia con otras estructuras

---

### Pregunta 11: Patrón del Diccionario Acumulador

**Pregunta:**
Explicá línea por línea qué hace este código:

```python
conteo = {}
for i in range(len(continentes)):
    continente = continentes[i]
    if continente in conteo:
        conteo[continente] = conteo[continente] + 1
    else:
        conteo[continente] = 1
```

¿Por qué necesitás el `if ... in ...` antes de incrementar?

**Respuesta Esperada:**

**Línea 1: `conteo = {}`**
- Crea un diccionario **vacío**
- Acá vamos a ir acumulando los conteos

**Línea 2: `for i in range(len(continentes)):`**
- Recorre los índices de la lista `continentes`
- Si hay 30 países, `i` toma valores 0, 1, 2, ..., 29

**Línea 3: `continente = continentes[i]`**
- Obtiene el continente del país actual
- Ejemplo: si `i=0` y `continentes[0]="América"`, entonces `continente = "América"`

**Línea 4: `if continente in conteo:`**
- Verifica si la clave ya **existe** en el diccionario
- `"América" in {}` → `False` (primera vez)
- `"América" in {"América": 1}` → `True` (ya existe)

**Línea 5: `conteo[continente] = conteo[continente] + 1`**
- Si la clave existe, **incrementa** su valor en 1
- `conteo["América"] = 1 + 1 = 2`

**Líneas 6-7: `else: conteo[continente] = 1`**
- Si la clave **no existe**, la crea con valor **1**
- Primera aparición de ese continente

**¿Por qué necesito el `if ... in ...`?**

Si intento incrementar una clave que no existe:

```python
conteo = {}
conteo["América"] = conteo["América"] + 1
# KeyError: 'América'
```

Python no sabe cuánto vale `conteo["América"]` si no existe. El `if` me permite:
1. **Verificar** si la clave existe
2. Si existe: **incrementar**
3. Si no existe: **inicializar en 1**

**Ejemplo de ejecución:**

```
continentes = ["América", "Europa", "América", "Asia"]

i=0, continente="América"
  "América" in {} → False
  conteo = {"América": 1}

i=1, continente="Europa"
  "Europa" in {"América": 1} → False
  conteo = {"América": 1, "Europa": 1}

i=2, continente="América"
  "América" in {"América": 1, "Europa": 1} → True
  conteo = {"América": 2, "Europa": 1}

i=3, continente="Asia"
  "Asia" in {"América": 2, "Europa": 1} → False
  conteo = {"América": 2, "Europa": 1, "Asia": 1}
```

**Justificación de Evaluación:**
Evalúa:
- Comprensión detallada del patrón acumulador
- Conocimiento de manejo de diccionarios
- Capacidad de trazar ejecución

---

### Pregunta 12: Recorrido del Diccionario

**Pregunta:**
Después de contar los países por continente, mostrás los resultados con:

```python
for continente in conteo:
    cantidad = conteo[continente]
    print(f"{continente}: {cantidad}")
```

¿Qué valores toma la variable `continente` en cada iteración? ¿Recorre las claves o los valores?

**Respuesta Esperada:**

**¿Qué recorre el `for`?**

Cuando iterás sobre un diccionario con `for clave in diccionario:`, recorrés las **CLAVES**, no los valores.

```python
conteo = {"América": 6, "Europa": 8, "Asia": 5}

for continente in conteo:
    print(continente)

# Imprime:
# América
# Europa
# Asia
```

**En mi código:**

```python
for continente in conteo:           # continente = clave
    cantidad = conteo[continente]   # accedo al valor usando la clave
    print(f"{continente}: {cantidad}")
```

**Iteración por iteración:**

| Iteración | `continente` (clave) | `conteo[continente]` (valor) |
|-----------|---------------------|------------------------------|
| 1 | "América" | 6 |
| 2 | "Europa" | 8 |
| 3 | "Asia" | 5 |

**Otras formas de recorrer (no usadas en el TP):**

```python
# Solo valores:
for cantidad in conteo.values():
    print(cantidad)  # 6, 8, 5

# Claves y valores juntos:
for continente, cantidad in conteo.items():
    print(f"{continente}: {cantidad}")
```

**¿Por qué usar `for clave in diccionario`?**

Es la forma más simple y suficiente para mi caso. Solo necesito las claves para acceder a los valores.

**Justificación de Evaluación:**
Evalúa:
- Comprensión de iteración sobre diccionarios
- Diferencia entre claves y valores
- Conocimiento de alternativas

---

## CATEGORÍA E: Búsquedas y Filtros

---

### Pregunta 13: Búsqueda de Máximo con Índice

**Pregunta:**
Tu función `obtener_indice_mayor_poblacion()` retorna un **índice**, no un país. ¿Por qué diseñaste la función así? ¿Cómo usás ese índice para mostrar el nombre del país con mayor población?

**Respuesta Esperada:**

**¿Por qué retorno índice y no el país?**

En listas paralelas, el **índice es la clave** para acceder a todos los datos de una entidad. Si retorno solo el nombre, pierdo acceso a los otros atributos.

```python
def obtener_indice_mayor_poblacion():
    if len(nombres) == 0:
        return -1

    indice_mayor = 0

    for i in range(len(poblaciones)):
        if poblaciones[i] > poblaciones[indice_mayor]:
            indice_mayor = i

    return indice_mayor  # Retorno el ÍNDICE
```

**¿Cómo uso el índice?**

```python
# Obtengo el índice
indice = obtener_indice_mayor_poblacion()

# Accedo a TODOS los datos del país usando ese índice
print(f"País: {nombres[indice]}")
print(f"Población: {poblaciones[indice]}")
print(f"Superficie: {superficies[indice]}")
print(f"Continente: {continentes[indice]}")
```

**Alternativa (menos flexible):**

```python
# Si retornara solo el nombre:
def obtener_nombre_mayor_poblacion():
    # ...
    return nombres[indice_mayor]  # Solo el nombre

nombre = obtener_nombre_mayor_poblacion()  # "China"
# ¿Cómo obtengo la población de China?
# Tendría que buscar de nuevo en la lista de nombres
```

**Ventajas de retornar índice:**

1. **Acceso a todos los atributos** sin búsquedas adicionales
2. **Eficiente**: Una sola búsqueda
3. **Consistente** con el paradigma de listas paralelas

**Justificación de Evaluación:**
Evalúa:
- Comprensión de diseño de funciones para listas paralelas
- Pensamiento sobre eficiencia
- Coherencia con la arquitectura del programa

---

### Pregunta 14: Filtros con Comparación Case-Insensitive

**Pregunta:**
En tu función de filtro por continente usás `.lower()` para comparar. ¿Por qué? ¿Qué pasaría si el usuario ingresa "america" (minúsculas) pero en el CSV está "América" (con mayúscula y tilde)?

**Respuesta Esperada:**

**El código:**

```python
def filtrar_por_continente(continente_buscar):
    continente_lower = continente_buscar.lower()

    for i in range(len(nombres)):
        if continentes[i].lower() == continente_lower:
            print(f"- {nombres[i]}")
```

**¿Por qué uso `.lower()`?**

Para hacer la comparación **case-insensitive** (que ignore mayúsculas/minúsculas).

**Sin `.lower()`:**

```python
# Usuario ingresa: "america"
# En la lista: "América"

if "América" == "america":  # False
    # No encuentra nada
```

El filtro **no encontraría** ningún país, aunque América existe.

**Con `.lower()`:**

```python
# Usuario ingresa: "america"
continente_lower = "america".lower()  # "america"

# En la lista: "América"
if "América".lower() == "america":    # "américa" == "america"
    # ¿Sigue sin funcionar por la tilde!
```

**Problema de la tilde:**

Incluso con `.lower()`, `"américa" != "america"` porque la tilde es un carácter diferente.

**Soluciones posibles:**

1. **Consistencia en datos**: Asegurar que el CSV use siempre el mismo formato
2. **Normalización** (no requerida en TP):
   ```python
   import unicodedata
   def normalizar(texto):
       return unicodedata.normalize('NFD', texto).encode('ascii', 'ignore').decode()
   ```
3. **Búsqueda parcial** con `in`:
   ```python
   if continente_lower in continentes[i].lower():
   ```

**En mi implementación:**

Asumo que el usuario ingresa el continente de la misma forma que está en el CSV. El `.lower()` soluciona el problema de mayúsculas, pero no el de tildes.

**Justificación de Evaluación:**
Evalúa:
- Comprensión de comparación de strings
- Conocimiento de problemas reales de datos
- Pensamiento crítico sobre limitaciones

---

## CATEGORÍA F: Estructura del Programa

---

### Pregunta 15: Uso de `global` en las Funciones

**Pregunta:**
En `cargar_csv()` usás `global nombres, poblaciones, superficies, continentes`. ¿Qué hace la palabra `global`? ¿Por qué es necesaria en esa función pero no en `mostrar_todos_los_paises()`?

**Respuesta Esperada:**

**¿Qué hace `global`?**

La palabra `global` indica que queremos **modificar** una variable global, no crear una variable local con el mismo nombre.

```python
nombres = []  # Variable global

def cargar_csv(ruta):
    global nombres  # Declaro que voy a modificar la global
    nombres = []    # Esto modifica la lista GLOBAL
    nombres.append("Argentina")
```

**Sin `global`:**

```python
nombres = ["Existente"]  # Variable global

def cargar_csv(ruta):
    nombres = []        # Crea una variable LOCAL llamada "nombres"
    nombres.append("Argentina")
    # La global sigue siendo ["Existente"]

cargar_csv("archivo.csv")
print(nombres)  # ["Existente"] - ¡No cambió!
```

**¿Por qué es necesaria en `cargar_csv()` pero no en `mostrar_todos_los_paises()`?**

**`cargar_csv()` - Necesita `global`:**
```python
def cargar_csv(ruta):
    global nombres
    nombres = []              # REASIGNA la variable (crea nueva lista)
    nombres.append("...")     # Modifica la nueva lista
```
La reasignación `nombres = []` requiere `global`.

**`mostrar_todos_los_paises()` - NO necesita `global`:**
```python
def mostrar_todos_los_paises():
    # Solo LEE la lista, no la reasigna
    for i in range(len(nombres)):
        print(nombres[i])
```
Solo accede y lee, no modifica la referencia.

**`agregar_pais()` - Caso especial:**
```python
def agregar_pais():
    # NO necesita global porque no reasigna
    nombres.append("México")  # Modifica la lista existente
```
`append()` modifica **el contenido** de la lista, no reasigna la variable.

**Regla:**
- **Necesito `global`**: Si hago `variable = valor` (reasignación)
- **NO necesito `global`**: Si solo leo o uso métodos como `append()`

**Justificación de Evaluación:**
Evalúa:
- Comprensión de alcance de variables
- Diferencia entre reasignar y modificar
- Conocimiento de comportamiento de Python

---

### Pregunta 16: El Menú con `match-case`

**Pregunta:**
¿Por qué usás `match-case` para el menú en lugar de `if-elif-else`? ¿Qué hace el `case _:` al final? ¿Es lo mismo que un `else`?

**Respuesta Esperada:**

**¿Por qué `match-case`?**

1. **Requisito del TP**: Es obligatorio usar `match-case` dentro de `main()`
2. **Legibilidad**: Para menús con múltiples opciones, es más claro que `if-elif-else`
3. **Expresivo**: Indica explícitamente que estamos evaluando casos

```python
# Con match-case (más legible):
match opcion:
    case "1":
        cargar_csv(ruta)
    case "2":
        agregar_pais()
    case "0":
        break
    case _:
        print("Opción inválida")

# Equivalente con if-elif-else:
if opcion == "1":
    cargar_csv(ruta)
elif opcion == "2":
    agregar_pais()
elif opcion == "0":
    break
else:
    print("Opción inválida")
```

**¿Qué hace `case _:`?**

El guion bajo `_` es el **patrón comodín** (wildcard). Coincide con **cualquier valor** que no haya coincidido con los casos anteriores.

```python
opcion = "7"

match opcion:
    case "1":  # No coincide
        ...
    case "2":  # No coincide
        ...
    case _:    # Coincide con "7" (y cualquier otro valor)
        print("Opción inválida")
```

**¿Es lo mismo que `else`?**

Funcionalmente sí, pero hay diferencias técnicas:

1. **`case _:`**: Es un patrón que coincide con cualquier valor
2. **`else`**: Es una rama alternativa si ninguna condición es verdadera

En la práctica, para un menú simple, funcionan igual.

**Nota sobre Python:**

`match-case` fue introducido en **Python 3.10**. Por eso el programa requiere Python 3.10 o superior.

**Justificación de Evaluación:**
Evalúa:
- Conocimiento de match-case
- Comprensión del patrón comodín
- Requisitos del TP

---

## CATEGORÍA G: Modificaciones en Vivo

---

### Pregunta 17: Agregar Filtro por Densidad Poblacional

**Pregunta:**
Modificá en vivo tu código para agregar un filtro que muestre países con densidad poblacional mayor a un valor ingresado por el usuario. La densidad se calcula como población / superficie.

**Respuesta Esperada:**

**Nueva función a crear:**

```python
def filtrar_por_densidad_minima(densidad_minima: float) -> None:
    """
    Filtra y muestra países con densidad mayor al valor especificado.

    Args:
        densidad_minima: Densidad mínima en hab/km²
    """
    encontrados = 0

    print(f"\n--- Países con densidad mayor a {densidad_minima} hab/km² ---")

    for i in range(len(nombres)):
        densidad = poblaciones[i] / superficies[i]
        if densidad > densidad_minima:
            print(f"- {nombres[i]}: {densidad:.2f} hab/km²")
            encontrados = encontrados + 1

    if encontrados == 0:
        print("No se encontraron países con esa densidad.")
    else:
        print(f"\nTotal: {encontrados} país(es)")
```

**Integración en el menú de filtros:**

```python
def menu_filtros():
    print("\n--- FILTRAR PAÍSES ---")
    print("A. Por continente")
    print("B. Por rango de población")
    print("C. Por rango de superficie")
    print("D. Por densidad mínima")  # Nueva opción
    print("0. Volver")

    opcion_filtro = input("Seleccione una opción: ").upper()

    # ... casos existentes ...

    elif opcion_filtro == "D":
        minimo = input("Densidad mínima (hab/km²): ")
        while True:
            try:
                minimo = float(minimo)
                break
            except ValueError:
                print("Error: Debe ingresar un número.")
                minimo = input("Densidad mínima (hab/km²): ")

        filtrar_por_densidad_minima(minimo)
```

**Puntos clave:**

1. **Cálculo de densidad**: `poblaciones[i] / superficies[i]`
2. **Uso de `float`** para el input (la densidad puede ser decimal)
3. **Manejo de excepciones** para validar la entrada
4. **Formato de salida** con 2 decimales: `{densidad:.2f}`

**Justificación de Evaluación:**
Evalúa:
- Capacidad de crear funciones nuevas
- Comprensión del patrón de filtro
- Integración en código existente

---

### Pregunta 18: Ordenar por Densidad

**Pregunta:**
Modificá en vivo tu código para agregar una opción de ordenar los países por densidad poblacional. Recordá que debés intercambiar en TODAS las listas.

**Respuesta Esperada:**

**Nueva función de ordenamiento:**

```python
def ordenar_por_densidad(ascendente: bool = True) -> None:
    """
    Ordena las listas paralelas por densidad poblacional usando burbuja.

    Args:
        ascendente: True para menor a mayor, False para mayor a menor
    """
    n = len(nombres)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            # Calcular densidades para comparar
            densidad_j = poblaciones[j] / superficies[j]
            densidad_j1 = poblaciones[j + 1] / superficies[j + 1]

            # Determinar si debe intercambiar
            if ascendente:
                debe_intercambiar = densidad_j > densidad_j1
            else:
                debe_intercambiar = densidad_j < densidad_j1

            if debe_intercambiar:
                # CRÍTICO: Intercambiar en TODAS las listas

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

**Puntos clave:**

1. **Calcular densidad en cada comparación** (no está almacenada)
2. **Misma estructura** que otros ordenamientos
3. **Intercambio en las 4 listas** para mantener sincronización
4. **No almaceno la densidad** en una lista (es calculada)

**Integración en menú:**

```python
elif criterio == "4":
    ordenar_por_densidad(ascendente)
    tipo_orden = "menor a mayor" if ascendente else "mayor a menor"
    print(f"\n--- Lista ordenada por DENSIDAD ({tipo_orden}) ---")
```

**Justificación de Evaluación:**
Evalúa:
- Comprensión del algoritmo burbuja
- **CRÍTICO**: Intercambio en todas las listas
- Manejo de valores calculados (no almacenados)

---

## CATEGORÍA H: Casos de Error y Robustez

---

### Pregunta 19: ¿Qué Pasa Si el Archivo CSV Está Vacío?

**Pregunta:**
Si el archivo CSV solo tiene el encabezado pero ningún dato de país, ¿qué pasa con tu programa? ¿Las funciones de estadísticas funcionan o crashean?

**Respuesta Esperada:**

**Archivo vacío (solo encabezado):**
```csv
nombre,poblacion,superficie,continente
```

**Estado después de cargar:**
```python
nombres = []
poblaciones = []
superficies = []
continentes = []
```

Las listas quedan vacías pero existen.

**¿Qué pasa con las funciones?**

**`mostrar_todos_los_paises()`** - OK:
```python
def mostrar_todos_los_paises():
    if len(nombres) == 0:
        print("No hay países cargados.")
        return
    # ...
```
Tiene verificación, muestra mensaje amigable.

**`mostrar_estadisticas()`** - DEPENDE de la implementación:
```python
def mostrar_estadisticas():
    if len(nombres) == 0:
        print("No hay datos para mostrar.")
        return
    # ...
```
Si tiene verificación, OK. Si no, podría fallar.

**`calcular_promedio_poblacion()`** - PROBLEMA POTENCIAL:
```python
def calcular_promedio_poblacion():
    suma = 0
    for i in range(len(poblaciones)):  # No itera (lista vacía)
        suma = suma + poblaciones[i]

    return suma / len(poblaciones)  # 0 / 0 = ZeroDivisionError!
```

**Solución correcta:**
```python
def calcular_promedio_poblacion():
    if len(poblaciones) == 0:
        return 0.0  # O mostrar mensaje

    suma = 0
    for i in range(len(poblaciones)):
        suma = suma + poblaciones[i]

    return suma / len(poblaciones)
```

**`obtener_indice_mayor_poblacion()`** - PROBLEMA POTENCIAL:
```python
def obtener_indice_mayor_poblacion():
    indice_mayor = 0  # ¿índice 0 de una lista vacía?

    for i in range(len(poblaciones)):  # No itera
        if poblaciones[i] > poblaciones[indice_mayor]:  # Nunca ejecuta
            indice_mayor = i

    return indice_mayor  # Retorna 0, pero poblaciones[0] no existe!
```

**Solución correcta:**
```python
def obtener_indice_mayor_poblacion():
    if len(nombres) == 0:
        return -1  # Indicador de "no hay datos"

    indice_mayor = 0
    # ...
```

**Conclusión:**

Todas las funciones que operan sobre las listas deben verificar `if len(nombres) == 0:` antes de proceder.

**Justificación de Evaluación:**
Evalúa:
- Pensamiento sobre casos borde
- Robustez del código
- Programación defensiva

---

### Pregunta 20: Comparación con Lista de Diccionarios

**Pregunta:**
Una alternativa a las listas paralelas es usar una **lista de diccionarios**:

```python
paises = [
    {"nombre": "Argentina", "poblacion": 45376763, ...},
    {"nombre": "Brasil", "poblacion": 212559417, ...}
]
```

¿Cuáles son las ventajas y desventajas de cada enfoque? ¿Por qué el TP te pide usar listas paralelas?

**Respuesta Esperada:**

**Lista de Diccionarios:**

```python
paises = [
    {"nombre": "Argentina", "poblacion": 45376763, "superficie": 2780400, "continente": "América"},
    {"nombre": "Brasil", "poblacion": 212559417, "superficie": 8515767, "continente": "América"}
]

# Acceso:
print(paises[0]["nombre"])  # "Argentina"
print(paises[1]["poblacion"])  # 212559417

# Agregar:
paises.append({"nombre": "Chile", "poblacion": 19116201, ...})

# Ordenar (más simple):
# No necesito sincronizar, el diccionario "viaja junto"
```

**Listas Paralelas:**

```python
nombres = ["Argentina", "Brasil"]
poblaciones = [45376763, 212559417]
superficies = [2780400, 8515767]
continentes = ["América", "América"]

# Acceso:
print(nombres[0])  # "Argentina"
print(poblaciones[1])  # 212559417

# Agregar (debo sincronizar):
nombres.append("Chile")
poblaciones.append(19116201)
superficies.append(756102)
continentes.append("América")
```

**Comparación:**

| Aspecto | Lista de Diccionarios | Listas Paralelas |
|---------|----------------------|------------------|
| **Agregar** | Un solo `append()` | 4 `append()` (sincronizar) |
| **Ordenar** | Intercambio simple | Intercambio en 4 listas |
| **Legibilidad** | `pais["nombre"]` | `nombres[i]` |
| **Integridad** | Datos juntos | Riesgo de desincronización |
| **Complejidad** | Requiere diccionarios | Solo listas |
| **Aprendizaje** | Concepto más avanzado | Concepto más básico |

**¿Por qué el TP pide listas paralelas?**

1. **Pedagógico**: Enseña el concepto de sincronización
2. **Progresivo**: Las listas se ven antes que los diccionarios en el curso
3. **Consciente**: Obliga a pensar en la integridad de datos
4. **Histórico**: Es un patrón clásico en programación
5. **Preparación**: Entender listas paralelas ayuda a valorar las alternativas

**En el mundo real:**

La lista de diccionarios (o una clase `Pais`) sería la opción preferida por ser más segura y mantenible. Pero para **aprender**, las listas paralelas fuerzan a entender conceptos fundamentales.

**Justificación de Evaluación:**
Evalúa:
- Comprensión de alternativas
- Pensamiento crítico sobre diseño
- Madurez para reconocer trade-offs

---

## Resumen de Preguntas por Categoría

| # | Categoría | Pregunta | Dificultad |
|---|-----------|----------|------------|
| 1 | Listas | Concepto y operaciones básicas | Media |
| 2 | Listas Paralelas | Concepto y sincronización | Alta |
| 3 | Listas Paralelas | Consecuencias de desincronización | Alta |
| 4 | Archivos CSV | Lectura paso a paso | Alta |
| 5 | Archivos CSV | Por qué strip() y split() | Media-Alta |
| 6 | Archivos CSV | Manejo de errores | Alta |
| 7 | Burbuja | Explicación del algoritmo | Media-Alta |
| 8 | Burbuja | **Por qué intercambiar en TODAS las listas** | **Crítica** |
| 9 | Burbuja | Trazar algoritmo en pizarra | **Crítica** |
| 10 | Diccionarios | Concepto y uso | Media |
| 11 | Diccionarios | Patrón acumulador | Alta |
| 12 | Diccionarios | Recorrido | Media |
| 13 | Búsquedas | Por qué retornar índice | Media-Alta |
| 14 | Filtros | Comparación case-insensitive | Media |
| 15 | Estructura | Uso de global | Alta |
| 16 | Estructura | match-case y case _ | Media |
| 17 | En Vivo | Filtro por densidad | Alta |
| 18 | En Vivo | **Ordenar por densidad** | **Crítica** |
| 19 | Robustez | Archivo vacío | Alta |
| 20 | Diseño | Comparación con lista de diccionarios | Alta |

---

## Guía de Evaluación de Respuestas

### Respuesta Excelente (100%)
- Responde correctamente todos los puntos
- Justifica con ejemplos concretos y código
- Demuestra comprensión profunda de listas paralelas y sincronización
- Puede hacer modificaciones en vivo sin ayuda
- Explica el intercambio en TODAS las listas con claridad

### Respuesta Muy Buena (80%)
- Responde correctamente la mayoría de puntos
- Entiende la sincronización aunque con algunas imprecisiones
- Puede hacer modificaciones con mínima guía
- Conoce el patrón del diccionario acumulador

### Respuesta Buena (60%)
- Responde los puntos principales
- Comprensión básica de listas paralelas
- Puede necesitar ayuda en modificaciones
- Entiende el algoritmo burbuja aunque no pueda trazarlo completamente

### Respuesta Insuficiente (<60%)
- No puede explicar qué son las listas paralelas
- No entiende por qué intercambiar en TODAS las listas
- No puede trazar el algoritmo burbuja paso a paso
- No puede hacer modificaciones en vivo
- **Posible indicador de fraude académico**

---

## Preguntas Críticas para Detectar Fraude

Las siguientes preguntas son **especialmente importantes** para verificar autoría:

1. **Pregunta 8**: ¿Por qué intercambiar en TODAS las listas al ordenar?
2. **Pregunta 9**: Trazar el algoritmo burbuja paso a paso en pizarra
3. **Pregunta 18**: Crear ordenamiento por densidad en vivo

Si el estudiante no puede responder estas preguntas, hay alta probabilidad de que no haya escrito el código.

---

**Documento para uso exclusivo del docente**

*Cátedra de Programación 1 - Año 2026*