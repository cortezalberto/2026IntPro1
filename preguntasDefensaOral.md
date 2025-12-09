# Preguntas para Defensa Oral - Trabajo Práctico Integrador

## Banco de Preguntas de Alta Complejidad

---

## Información para el Docente

Este documento contiene **20 preguntas de alta complejidad** diseñadas para evaluar la comprensión profunda del estudiante sobre el código presentado. Las preguntas están formuladas para:

1. **Detectar fraude académico** o uso directo de IA sin comprensión
2. **Evaluar pensamiento crítico** y capacidad de razonamiento
3. **Verificar dominio conceptual** de las estructuras de programación
4. **Comprobar autoría** mediante preguntas sobre decisiones de diseño

### Instrucciones de Uso

- Seleccionar **mínimo 5 preguntas** de diferentes categorías
- El estudiante debe responder **sin acceso al código** (o con acceso limitado)
- Evaluar no solo la respuesta correcta sino la **justificación y razonamiento**
- Prestar atención a respuestas **memorizadas vs. comprendidas**

### Señales de Alerta (posible fraude)

- No puede explicar por qué eligió determinada estructura
- No comprende el flujo de ejecución del programa
- No puede realizar modificaciones simples en vivo
- Usa terminología incorrecta o inconsistente
- No puede predecir comportamiento ante cambios

---

## CATEGORÍA A: Variables y Tipos de Datos

---

### Pregunta 1: Inicialización y Propósito de Variables

**Pregunta:**
En tu programa, inicializaste `poblacion = 0` y `superficie = 0.0`. ¿Por qué usaste `0` para población y `0.0` para superficie? ¿Qué pasaría si inicializaras ambas como `0`? ¿Y si las inicializaras como `None` o no las inicializaras?

**Respuesta Esperada:**

La diferencia radica en los **tipos de datos** que Python infiere:

1. **`poblacion = 0`** → Python infiere que es un `int` (entero). Esto es correcto porque la población se mide en números enteros de habitantes (no existen 0.5 personas).

2. **`superficie = 0.0`** → Python infiere que es un `float` (decimal). Esto es correcto porque la superficie puede tener decimales (ej: 2780400.75 km²).

**Si ambas fueran `0`:**
- Funcionaría, pero al hacer `superficie = float(input(...))` se convierte a float de todas formas.
- La inicialización con `0.0` es más explícita y muestra intención de diseño.

**Si usara `None`:**
- `None` representa "ausencia de valor".
- Causaría errores al intentar operaciones matemáticas sin verificar antes.
- Ejemplo: `densidad = poblacion / superficie` daría `TypeError` si superficie es `None`.

**Si no las inicializara:**
- Python daría `NameError: name 'poblacion' is not defined` al intentar usarlas antes de asignarles valor.
- La inicialización garantiza que las variables existan en el ámbito global.

**Justificación de Evaluación:**
El estudiante debe demostrar comprensión de:
- Inferencia de tipos en Python
- Diferencia entre int y float
- El concepto de None
- Errores de variables no definidas

---

### Pregunta 2: Variable de Control Booleana

**Pregunta:**
Usaste una variable `datos_cargados = False`. Explicá: ¿Por qué es necesaria esta variable? ¿Podrías haber verificado si hay datos de otra forma? ¿Qué alternativas tendrías y por qué elegiste esta?

**Respuesta Esperada:**

**Propósito de `datos_cargados`:**
Es una variable de control (flag/bandera) que indica si el usuario ya ejecutó la opción 1 y cargó datos válidos. Permite verificar rápidamente si es seguro acceder a las otras opciones.

**Alternativas posibles:**

1. **Verificar si `nombre_pais` está vacío:**
   ```python
   if nombre_pais == "":
       print("No hay datos")
   ```
   - **Problema:** El usuario podría ingresar una cadena vacía como nombre válido.

2. **Verificar si `poblacion` es 0:**
   ```python
   if poblacion == 0:
       print("No hay datos")
   ```
   - **Problema:** Si el usuario ingresa 0 (aunque lo rechazamos), la lógica fallaría.

3. **Usar `None` como valor inicial:**
   ```python
   nombre_pais = None
   if nombre_pais is None:
       print("No hay datos")
   ```
   - **Problema:** Más propenso a errores de tipo al operar.

**Por qué elegí `datos_cargados`:**
- Es **explícita**: su nombre indica claramente su propósito
- Es **independiente** de los valores de las otras variables
- Es **segura**: no puede dar falsos positivos/negativos
- Es una **práctica estándar** en programación (patrón flag)

**Justificación de Evaluación:**
Evalúa comprensión de:
- Patrones de control de flujo
- Variables booleanas
- Análisis de alternativas y trade-offs

---

## CATEGORÍA B: Estructuras de Control - While

---

### Pregunta 3: Bucle While para Validación

**Pregunta:**
En la línea 110, usás `while poblacion <= 0:` para validar. ¿Por qué el `input()` está ANTES del while y también DENTRO del while? ¿Qué pasaría si solo estuviera dentro? ¿Y si solo estuviera antes?

**Respuesta Esperada:**

**Estructura actual (correcta):**
```python
poblacion = int(input("Ingrese la población: "))  # ANTES
while poblacion <= 0:
    print("Error...")
    poblacion = int(input("Ingrese nuevamente: "))  # DENTRO
```

**Por qué está ANTES del while:**
- El `while` necesita evaluar una condición inicial.
- Si no hay un valor previo, `poblacion` no existiría y daría `NameError`.
- Este primer input captura el **intento inicial** del usuario.

**Por qué está DENTRO del while:**
- Si el valor inicial es inválido (≤ 0), necesitamos **pedir otro valor**.
- Sin este input interno, el bucle sería infinito (siempre evaluaría el mismo valor inválido).

**Si solo estuviera DENTRO:**
```python
while poblacion <= 0:  # ERROR: poblacion no existe aún
    poblacion = int(input("..."))
```
- `NameError` porque `poblacion` no está definida antes del while.
- El while nunca se evalúa porque falla antes.

**Si solo estuviera ANTES:**
```python
poblacion = int(input("..."))
while poblacion <= 0:
    print("Error")  # Bucle infinito!
```
- El bucle sería **infinito** si el usuario ingresa un valor inválido.
- Nunca se le da oportunidad de corregir porque no hay nuevo input.

**Justificación de Evaluación:**
Evalúa comprensión profunda de:
- Flujo de ejecución de while
- Concepto de condición de entrada vs. actualización
- Bucles infinitos y cómo evitarlos

---

### Pregunta 4: While True vs While con Condición

**Pregunta:**
El menú usa `while True:` con un `break` para salir. ¿Por qué no usaste `while opcion != "0":` directamente? ¿Cuáles son las ventajas y desventajas de cada enfoque?

**Respuesta Esperada:**

**Enfoque 1: `while True` con `break` (usado en el programa):**
```python
while True:
    # mostrar menú
    opcion = input("...")
    match opcion:
        case "0":
            break  # Sale del bucle
```

**Enfoque 2: `while opcion != "0":`**
```python
opcion = ""  # Necesita inicialización
while opcion != "0":
    # mostrar menú
    opcion = input("...")
```

**Ventajas de `while True`:**
1. **No requiere inicializar** la variable opcion antes
2. **Más claro semánticamente**: "repetir infinitamente hasta que decida salir"
3. **El break está junto al case "0"**: la lógica de salida está centralizada
4. **Más flexible**: puedo agregar múltiples puntos de salida si fuera necesario

**Desventajas de `while True`:**
1. Requiere recordar poner el `break`
2. Algunos consideran que `while True` es menos "elegante"

**Ventajas de `while opcion != "0"`:**
1. La condición de salida es explícita en el encabezado del while
2. No necesita `break`

**Desventajas de `while opcion != "0"`:**
1. **Requiere inicializar** opcion con un valor que no sea "0" antes del bucle
2. La variable se lee antes de ser asignada (semánticamente confuso)
3. Si cambio la opción de salida, debo modificar dos lugares

**Por qué elegí `while True`:**
Es el patrón estándar para menús interactivos donde la condición de salida se evalúa DENTRO del bucle, no antes de cada iteración.

**Justificación de Evaluación:**
Evalúa:
- Comprensión de patrones de diseño
- Análisis comparativo de soluciones
- Capacidad de argumentar decisiones

---

## CATEGORÍA C: Estructuras de Control - Match-Case

---

### Pregunta 5: Match-Case vs If-Elif-Else

**Pregunta:**
Usaste `match-case` para el menú. ¿Podrías haberlo hecho con `if-elif-else`? ¿Cuál es la diferencia fundamental? ¿En qué situaciones preferirías uno sobre el otro?

**Respuesta Esperada:**

**Sí, podría haberlo hecho con if-elif-else:**
```python
if opcion == "1":
    # cargar datos
elif opcion == "2":
    # mostrar resumen
elif opcion == "3":
    # análisis
elif opcion == "4":
    # simulación
elif opcion == "0":
    break
else:
    print("Opción inválida")
```

**Diferencias fundamentales:**

| Aspecto | match-case | if-elif-else |
|---------|------------|--------------|
| Legibilidad | Más limpio para múltiples opciones | Más verboso |
| Comparación | Patrones estructurales | Expresiones booleanas |
| Flexibilidad | Soporta destructuring, guards | Solo comparaciones |
| Versión Python | 3.10+ | Todas las versiones |
| Caso default | `case _:` | `else:` |

**Cuándo usar match-case:**
- Comparar una variable contra múltiples valores fijos
- Menús y selección de opciones
- Parseo de comandos
- Cuando hay muchas opciones (>3)

**Cuándo usar if-elif-else:**
- Condiciones complejas con operadores lógicos
- Rangos numéricos (ej: `if x > 10 and x < 20`)
- Cuando se necesita compatibilidad con Python < 3.10
- Pocas opciones (2-3)

**Por qué elegí match-case:**
- Era **requisito obligatorio** del trabajo
- Es más legible para un menú de 5 opciones
- El `case _:` es más elegante que `else:`
- Es la forma "moderna" de Python 3.10+

**Justificación de Evaluación:**
Evalúa:
- Conocimiento de estructuras alternativas
- Comprensión de cuándo usar cada una
- Conciencia de versiones de Python

---

### Pregunta 6: Case Default y Orden de Casos

**Pregunta:**
¿Qué hace el `case _:` en tu programa? ¿Qué pasaría si lo pusieras PRIMERO en lugar de último? ¿Y si lo eliminaras completamente?

**Respuesta Esperada:**

**Qué hace `case _:`:**
Es el **caso por defecto** (wildcard/comodín). El guion bajo `_` es un patrón que coincide con **cualquier valor** que no haya sido capturado por los casos anteriores. Funciona como el `else` en un if-elif-else.

**Si lo pusiera PRIMERO:**
```python
match opcion:
    case _:
        print("Opción inválida")  # ¡Se ejecuta SIEMPRE!
    case "1":
        # Nunca se alcanza
    case "2":
        # Nunca se alcanza
```
- El `case _:` capturaría **TODOS** los valores, incluyendo "1", "2", etc.
- Los demás casos **nunca se ejecutarían**.
- El programa siempre mostraría "Opción inválida".

**Si lo eliminara completamente:**
```python
match opcion:
    case "1":
        # código
    case "2":
        # código
    # ... sin case _:
```
- Si el usuario ingresa "5", "abc", o cualquier valor no contemplado...
- **No ocurre nada**: el match simplemente no ejecuta ningún bloque.
- El programa continúa normalmente, lo cual es **mala experiencia de usuario**.
- El usuario no sabe si su entrada fue procesada o ignorada.

**Por qué es importante tenerlo AL FINAL:**
- Garantiza que siempre hay una respuesta al usuario
- Es buena práctica de programación defensiva
- El orden importa: match evalúa de arriba hacia abajo

**Justificación de Evaluación:**
Evalúa:
- Comprensión del orden de evaluación
- Conocimiento del patrón wildcard
- Programación defensiva

---

## CATEGORÍA D: Estructuras Condicionales

---

### Pregunta 7: Condicional Simple vs Alternativa

**Pregunta:**
En el análisis demográfico tenés un `if` simple (línea 207) y un `if-else` (línea 220). ¿Por qué en un caso usás solo `if` y en el otro usás `if-else`? ¿Qué pasaría si convirtieras el `if` simple en `if-else`?

**Respuesta Esperada:**

**If simple (línea 207):**
```python
if poblacion > 10000000:
    print("El país tiene más de 10 millones de habitantes.")
# Si no cumple, no muestra nada
```

**If-else (línea 220):**
```python
if superficie > 1000000:
    print("País de superficie GRANDE")
else:
    print("País de superficie PEQUEÑA")
```

**Por qué son diferentes:**

El **if simple** se usa cuando:
- Solo nos interesa **informar si se cumple** una condición
- No hay una acción alternativa necesaria
- Es un "dato adicional" o "alerta"

El **if-else** se usa cuando:
- Queremos una **clasificación binaria exhaustiva**
- Siempre debe haber una respuesta (grande O pequeña)
- Ambos caminos son igual de importantes

**Si convirtiera el if simple en if-else:**
```python
if poblacion > 10000000:
    print("El país tiene más de 10 millones de habitantes.")
else:
    print("El país tiene 10 millones o menos de habitantes.")
```
- **Funcionaría correctamente**
- Pero sería **redundante** con el análisis `if-elif-else` que viene después
- El propósito del if simple era demostrar la estructura, no clasificar

**Justificación del diseño:**
- El if simple demuestra el uso de **condicional sin alternativa**
- El if-else demuestra la **bifurcación binaria**
- Son requisitos diferentes del trabajo práctico

**Justificación de Evaluación:**
Evalúa:
- Diferencia conceptual entre if e if-else
- Cuándo usar cada estructura
- Comprensión de los requisitos del TP

---

### Pregunta 8: Orden de Condiciones en If-Elif-Else

**Pregunta:**
En la clasificación poblacional (líneas 235-240), evaluás primero `> 50000000`, luego `>= 10000000`, y finalmente `else`. ¿Qué pasaría si invirtieras el orden y evaluaras primero `< 10000000`?

**Respuesta Esperada:**

**Código actual (correcto):**
```python
if poblacion > 50000000:        # Primero: muy poblado
    print("MUY POBLADO")
elif poblacion >= 10000000:     # Segundo: población media
    print("POBLACIÓN MEDIA")
else:                           # Tercero: poca población
    print("POCA POBLACIÓN")
```

**Si invirtiera el orden:**
```python
if poblacion < 10000000:        # Primero: poca población
    print("POCA POBLACIÓN")
elif poblacion <= 50000000:     # Segundo: ¿población media?
    print("POBLACIÓN MEDIA")
else:                           # Tercero: muy poblado
    print("MUY POBLADO")
```

**Problema con el orden invertido:**
- Para `poblacion = 45000000` (45 millones):
  - **Orden original:** Entra en `elif` → "POBLACIÓN MEDIA" ✓
  - **Orden invertido:** No cumple `< 10M`, cumple `<= 50M` → "POBLACIÓN MEDIA" ✓

- Para `poblacion = 5000000` (5 millones):
  - **Orden original:** No cumple ningún if/elif, entra en `else` → "POCA POBLACIÓN" ✓
  - **Orden invertido:** Cumple `< 10M` → "POCA POBLACIÓN" ✓

- **Parece funcionar, pero la lógica es menos clara:**
  - El orden original va de "mayor a menor" (más restrictivo primero)
  - El orden invertido va de "menor a mayor"
  - Ambos funcionan, pero el original es más legible

**Error común si cambiamos mal las condiciones:**
```python
if poblacion >= 10000000:       # ¡ERROR!
    print("POBLACIÓN MEDIA")    # Captura también > 50M
elif poblacion > 50000000:      # Nunca se alcanza
    print("MUY POBLADO")
```
Aquí sí habría error porque `>= 10M` incluye a los `> 50M`.

**Conclusión:**
El orden importa cuando las condiciones se **solapan**. Siempre evaluar primero la condición **más restrictiva**.

**Justificación de Evaluación:**
Evalúa:
- Comprensión del orden de evaluación
- Capacidad de predecir comportamiento
- Análisis lógico de rangos

---

### Pregunta 9: Condicionales Anidadas

**Pregunta:**
En las líneas 252-259 tenés condicionales anidadas. ¿Podrías reescribirlas usando operadores `and` en lugar de anidar? ¿Cuáles serían las ventajas y desventajas de cada enfoque?

**Respuesta Esperada:**

**Código actual (anidado):**
```python
if continente == "América" or continente == "america" or continente == "AMERICA":
    if poblacion > 30000000:
        print("País GRANDE dentro de América")
    else:
        print("País MEDIANO o PEQUEÑO dentro de América")
else:
    print("Análisis no regionalizado")
```

**Reescritura con `and`:**
```python
es_america = continente == "América" or continente == "america" or continente == "AMERICA"

if es_america and poblacion > 30000000:
    print("País GRANDE dentro de América")
elif es_america and poblacion <= 30000000:
    print("País MEDIANO o PEQUEÑO dentro de América")
else:
    print("Análisis no regionalizado")
```

**O más compacto:**
```python
if (continente.lower() == "américa") and (poblacion > 30000000):
    print("País GRANDE dentro de América")
elif (continente.lower() == "américa"):
    print("País MEDIANO o PEQUEÑO dentro de América")
else:
    print("Análisis no regionalizado")
```

**Ventajas de condicionales anidadas:**
1. **Estructura jerárquica clara**: primero verifico continente, luego población
2. **Menos repetición**: no repito la condición del continente
3. **Requisito del TP**: debemos demostrar el uso de anidadas
4. **Más eficiente**: si no es América, no evalúa la población

**Desventajas de condicionales anidadas:**
1. Mayor indentación (puede ser confuso en casos complejos)
2. Más líneas de código

**Ventajas de usar `and`:**
1. Todo en el mismo nivel de indentación
2. Condiciones explícitas en cada rama

**Desventajas de usar `and`:**
1. Repetición de la condición del continente
2. Más evaluaciones (evalúa `es_america` múltiples veces)
3. No demuestra el concepto de "anidamiento"

**Por qué elegí anidadas:**
- Era **requisito obligatorio** demostrar esta estructura
- Es la forma natural de expresar "si es de América, entonces analizar más"

**Justificación de Evaluación:**
Evalúa:
- Capacidad de transformar código equivalente
- Comprensión de operadores lógicos
- Análisis de trade-offs

---

## CATEGORÍA E: Bucle For y Cálculos

---

### Pregunta 10: Range en el Bucle For

**Pregunta:**
En la línea 321 usás `range(1, cantidad_anios + 1)`. ¿Por qué `+ 1`? ¿Qué pasaría si usaras solo `range(cantidad_anios)`? ¿Y si usaras `range(0, cantidad_anios)`?

**Respuesta Esperada:**

**Código actual:**
```python
for anio in range(1, cantidad_anios + 1):
    print(f"Año {anio}: ...")
```
Para `cantidad_anios = 5`, itera: 1, 2, 3, 4, 5

**Por qué `+ 1`:**
La función `range(inicio, fin)` genera números desde `inicio` hasta `fin - 1` (el fin es **exclusivo**).
- `range(1, 5)` genera: 1, 2, 3, 4 (no incluye el 5)
- `range(1, 6)` genera: 1, 2, 3, 4, 5 (incluye el 5)

Para mostrar "Año 1" hasta "Año 5", necesito que el range llegue hasta 5 inclusive, por eso `cantidad_anios + 1`.

**Si usara `range(cantidad_anios)`:**
```python
for anio in range(5):  # Genera: 0, 1, 2, 3, 4
    print(f"Año {anio}: ...")
```
- Mostraría: "Año 0", "Año 1", "Año 2", "Año 3", "Año 4"
- **Problema:** El año 0 no tiene sentido en una simulación
- Además, haría 5 iteraciones pero empezando en 0

**Si usara `range(0, cantidad_anios)`:**
```python
for anio in range(0, 5):  # Genera: 0, 1, 2, 3, 4
```
- Exactamente igual que `range(5)`
- Los mismos problemas: empieza en 0, termina en 4

**Alternativa equivalente:**
```python
for anio in range(cantidad_anios):  # 0, 1, 2, 3, 4
    print(f"Año {anio + 1}: ...")    # Mostraría 1, 2, 3, 4, 5
```
Funcionaría, pero es menos elegante que usar `range(1, cantidad_anios + 1)`.

**Justificación de Evaluación:**
Evalúa:
- Comprensión de range() y sus parámetros
- Concepto de rango exclusivo
- Capacidad de predecir comportamiento

---

### Pregunta 11: Cálculo Acumulativo

**Pregunta:**
En la línea 323, la fórmula es `poblacion_proyectada = poblacion_proyectada * (1 + tasa_crecimiento / 100)`. ¿Por qué dividís por 100? ¿Por qué multiplicás por `(1 + tasa)` en lugar de solo sumar el porcentaje?

**Respuesta Esperada:**

**Por qué dividir por 100:**
La tasa de crecimiento se ingresa como **porcentaje** (ej: 2 para 2%).
Para convertir un porcentaje a decimal, se divide por 100:
- 2% = 2/100 = 0.02
- 5% = 5/100 = 0.05

Si no dividiera por 100:
```python
# Con tasa = 2 (queriendo decir 2%)
poblacion * (1 + 2)  # = poblacion * 3 = ¡triplica la población!
```

**Por qué `(1 + tasa)` en lugar de solo sumar:**

El crecimiento poblacional es **multiplicativo**, no aditivo.

**Forma correcta (multiplicativa):**
```python
poblacion_nueva = poblacion_actual * (1 + 0.02)
# = poblacion_actual * 1.02
# = poblacion_actual + (poblacion_actual * 0.02)
```
El `1` representa mantener el 100% de la población actual, y el `0.02` representa el 2% de crecimiento.

**Forma incorrecta (aditiva):**
```python
poblacion_nueva = poblacion_actual + (poblacion_actual * 0.02)
```
Matemáticamente es equivalente, pero menos elegante y más propenso a errores.

**Forma MUY incorrecta:**
```python
poblacion_nueva = poblacion_actual + 0.02  # ¡Solo suma 0.02 habitantes!
```

**Ejemplo numérico:**
- Población inicial: 1,000,000
- Tasa: 2%

```
Año 1: 1,000,000 * 1.02 = 1,020,000
Año 2: 1,020,000 * 1.02 = 1,040,400  (no 1,040,000)
Año 3: 1,040,400 * 1.02 = 1,061,208  (crecimiento compuesto)
```

El crecimiento es **compuesto** porque cada año se calcula sobre la población del año anterior, no sobre la original.

**Justificación de Evaluación:**
Evalúa:
- Comprensión matemática de porcentajes
- Diferencia entre crecimiento simple y compuesto
- Capacidad de explicar fórmulas

---

### Pregunta 12: Variable Auxiliar para Proyección

**Pregunta:**
En la línea 313 creás `poblacion_proyectada = poblacion`. ¿Por qué no modificás directamente la variable `poblacion`? ¿Qué pasaría si lo hicieras?

**Respuesta Esperada:**

**Código actual:**
```python
poblacion_proyectada = poblacion  # Copia el valor
for anio in range(1, cantidad_anios + 1):
    poblacion_proyectada = poblacion_proyectada * (1 + tasa/100)
```

**Por qué uso una variable auxiliar:**

1. **Preservar el valor original:**
   La variable `poblacion` contiene el dato REAL cargado por el usuario. Si la modifico durante la simulación, pierdo el valor original.

2. **Poder hacer múltiples simulaciones:**
   Si el usuario quiere simular otra vez con diferentes parámetros, necesito el valor original de `poblacion`.

3. **Mostrar el resumen comparativo:**
   Al final muestro:
   ```python
   crecimiento_absoluto = poblacion_proyectada - poblacion
   ```
   Si hubiera modificado `poblacion`, ambos valores serían iguales y el crecimiento sería 0.

**Si modificara directamente `poblacion`:**
```python
# Simulación 1: 5 años, 2%
# poblacion pasa de 45M a 49.7M

# Simulación 2: 5 años, 2%
# poblacion pasa de 49.7M a 54.8M  ← ¡ERROR! Debería partir de 45M

# Opción 2 - Mostrar resumen:
# Mostraría los datos de la simulación, no los originales
```

**Principio de programación:**
No modificar datos de entrada dentro de procesamientos temporales. Usar variables auxiliares para cálculos que no deben afectar los datos originales.

**Justificación de Evaluación:**
Evalúa:
- Comprensión de efectos colaterales
- Principios de preservación de datos
- Capacidad de predecir comportamiento del programa

---

## CATEGORÍA F: Flujo del Programa y Lógica

---

### Pregunta 13: Secuencia de Ejecución

**Pregunta:**
Si un usuario ejecuta el programa y directamente elige la opción 3 (análisis) sin haber cargado datos, ¿qué sucede exactamente? Explicá paso a paso qué líneas se ejecutan y en qué orden.

**Respuesta Esperada:**

**Secuencia de ejecución paso a paso:**

1. **Líneas 30-37:** Se inicializan las variables
   - `nombre_pais = ""`
   - `poblacion = 0`
   - `superficie = 0.0`
   - `continente = ""`
   - `datos_cargados = False`

2. **Líneas 45-50:** Se muestra el mensaje de bienvenida

3. **Línea 59:** Comienza el `while True:`

4. **Líneas 65-77:** Se muestra el menú principal

5. **Línea 80:** `opcion = input(...)` → Usuario ingresa "3"

6. **Línea 88:** `match opcion:` → Se evalúa "3"

7. **Línea 181:** `case "3":` → Coincide, entra en este bloque

8. **Líneas 183-186:** Se muestra el encabezado "ANÁLISIS DEMOGRÁFICO"

9. **Línea 192:** `if datos_cargados == False:`
   - `datos_cargados` vale `False` (nunca se cambió)
   - La condición es `True`, entra al bloque

10. **Líneas 193-194:** Se muestra:
    ```
    ⚠ No hay datos cargados.
    → Use la opción 1 para ingresar los datos del país.
    ```

11. **El bloque `else` (líneas 195-264) NO se ejecuta**

12. **Vuelve a línea 59:** El `while True` continúa, se muestra el menú de nuevo

**Qué NO sucede:**
- No se ejecuta ningún análisis
- No hay error de división por cero
- No hay error de variable no definida
- El programa no se cierra

**Por qué funciona así:**
La verificación `if datos_cargados == False` protege todo el código de análisis, evitando errores cuando no hay datos válidos.

**Justificación de Evaluación:**
Evalúa:
- Capacidad de trazar ejecución mentalmente
- Comprensión del flujo de control
- Entendimiento de la protección de datos

---

### Pregunta 14: Validación de Entrada Numérica

**Pregunta:**
En tu programa, ¿qué pasa si el usuario ingresa "abc" cuando se le pide la población? ¿Tu código maneja ese error? ¿Cómo podrías mejorarlo?

**Respuesta Esperada:**

**Código actual (línea 108):**
```python
poblacion = int(input("Ingrese la población: "))
```

**Qué pasa si ingresa "abc":**
```
ValueError: invalid literal for int() with base 10: 'abc'
```
El programa **se detiene** con un error. No está manejado.

**Por qué no está manejado:**
El trabajo práctico tiene **restricciones**: no podemos usar `try-except` (manejo de excepciones) ya que no es contenido del Documento 1. Solo podemos usar:
- Variables
- Secuenciales
- Condicionales
- Repetitivas

**Cómo podría mejorarlo (con restricciones):**
No es posible validar tipo de dato sin try-except. La única alternativa sería usar `isdigit()`:

```python
entrada = input("Ingrese la población: ")
while not entrada.isdigit():
    print("Error: debe ingresar un número")
    entrada = input("Ingrese nuevamente: ")
poblacion = int(entrada)
```

**Problema con isdigit():**
- No acepta números negativos (lo cual está bien para población)
- No acepta decimales (lo cual está bien para población)
- Funciona solo para enteros positivos

**Cómo lo mejoraría con try-except (fuera del alcance):**
```python
while True:
    try:
        poblacion = int(input("Ingrese la población: "))
        if poblacion > 0:
            break
        print("Debe ser positivo")
    except ValueError:
        print("Debe ingresar un número válido")
```

**Justificación de Evaluación:**
Evalúa:
- Conciencia de las limitaciones del código
- Conocimiento de manejo de errores
- Comprensión de las restricciones del TP
- Capacidad de proponer mejoras

---

### Pregunta 15: Comparación de Strings para Continente

**Pregunta:**
En la línea 252 comparás el continente así: `continente == "América" or continente == "america" or continente == "AMERICA"`. ¿Por qué tres comparaciones? ¿Hay una forma más elegante de hacerlo?

**Respuesta Esperada:**

**Por qué tres comparaciones:**
El usuario puede ingresar el continente de diferentes formas:
- "América" (con tilde y mayúscula inicial)
- "america" (todo minúsculas)
- "AMERICA" (todo mayúsculas)

Si solo comparara con "América", un usuario que escriba "america" no entraría en el análisis regionalizado, lo cual sería una mala experiencia.

**Formas más elegantes:**

**Opción 1: Usar `.lower()` o `.upper()`**
```python
if continente.lower() == "américa":
    # código
```
- **Problema:** "america" (sin tilde) no coincide con "américa"

**Opción 2: Usar `.lower()` sin tilde**
```python
if continente.lower() == "america":
    # código
```
- Funciona para: "America", "AMERICA", "america", "AmErIcA"
- **Problema:** No acepta "América" con tilde

**Opción 3: Normalizar quitando tildes (requiere unicodedata)**
```python
import unicodedata
def quitar_tildes(texto):
    return ''.join(c for c in unicodedata.normalize('NFD', texto)
                   if unicodedata.category(c) != 'Mn')

if quitar_tildes(continente.lower()) == "america":
    # código
```
- **Problema:** Requiere import y función, no permitido en el TP

**Opción 4: Usar `in` con una lista/tupla**
```python
if continente in ["América", "america", "AMERICA", "America"]:
    # código
```
- **Problema:** Requiere lista, no permitido en el TP

**Por qué elegí las tres comparaciones:**
- Es la única forma permitida dentro de las restricciones
- Cubre los casos más comunes
- Es explícito y fácil de entender
- No requiere estructuras prohibidas

**Mejora posible permitida:**
```python
continente_lower = continente.lower()
if continente_lower == "américa" or continente_lower == "america":
    # código
```
Reduce comparaciones y es más limpio.

**Justificación de Evaluación:**
Evalúa:
- Conocimiento de métodos de string
- Conciencia de las restricciones
- Capacidad de proponer alternativas
- Comprensión de normalización de texto

---

## CATEGORÍA G: Diseño y Decisiones

---

### Pregunta 16: Estructura del Programa

**Pregunta:**
Tu programa tiene todo el código en un solo archivo sin funciones. ¿Por qué no usaste funciones? Si pudieras usar funciones, ¿cómo reorganizarías el código?

**Respuesta Esperada:**

**Por qué no usé funciones:**
Es una **restricción explícita** del Documento 1 del trabajo práctico. No está permitido usar `def` para definir funciones propias. El objetivo es evaluar el dominio de estructuras básicas antes de avanzar a modularización.

**Si pudiera usar funciones, organizaría así:**

```python
def mostrar_menu():
    """Muestra el menú principal"""
    print("╔═══════════════════════════╗")
    print("║     MENÚ PRINCIPAL        ║")
    # ...

def cargar_datos():
    """Carga los datos del país con validación"""
    nombre = input("Nombre: ")
    poblacion = validar_entero_positivo("Población: ")
    superficie = validar_float_positivo("Superficie: ")
    continente = input("Continente: ")
    return nombre, poblacion, superficie, continente

def validar_entero_positivo(mensaje):
    """Solicita un entero positivo con validación"""
    valor = int(input(mensaje))
    while valor <= 0:
        print("Error: debe ser positivo")
        valor = int(input(mensaje))
    return valor

def mostrar_resumen(nombre, poblacion, superficie, continente):
    """Muestra el resumen del país"""
    densidad = poblacion / superficie
    print(f"País: {nombre}")
    # ...

def analisis_demografico(poblacion, superficie, continente):
    """Realiza el análisis demográfico"""
    # if simple, if-else, if-elif-else, anidadas

def simular_crecimiento(poblacion, anios, tasa):
    """Simula el crecimiento poblacional"""
    for anio in range(1, anios + 1):
        # ...

# Programa principal
def main():
    datos_cargados = False
    nombre = poblacion = superficie = continente = None

    while True:
        mostrar_menu()
        opcion = input("Opción: ")

        match opcion:
            case "1":
                nombre, poblacion, superficie, continente = cargar_datos()
                datos_cargados = True
            # ...

if __name__ == "__main__":
    main()
```

**Ventajas de usar funciones:**
1. **Modularidad:** Cada función hace una sola cosa
2. **Reutilización:** `validar_entero_positivo` se puede usar varias veces
3. **Legibilidad:** El código principal es más corto
4. **Testeo:** Se puede probar cada función por separado
5. **Mantenimiento:** Cambios localizados

**Por qué el TP no las permite:**
- Primero se deben dominar las estructuras básicas
- Evita que los estudiantes copien funciones sin entender
- El Documento 2 incorporará funciones

**Justificación de Evaluación:**
Evalúa:
- Comprensión de las restricciones
- Conocimiento de modularización
- Capacidad de diseño de software
- Visión de mejora del código

---

### Pregunta 17: Decisión de Umbrales

**Pregunta:**
En el análisis demográfico usás umbrales como 10 millones, 50 millones, 30 millones. ¿De dónde salieron estos números? ¿Qué pasaría si quisieras hacerlos configurables por el usuario?

**Respuesta Esperada:**

**De dónde salieron los umbrales:**
Están definidos en los **requisitos del trabajo práctico**:
- 10,000,000 (if simple): Umbral estándar para países "con poblacion significativa"
- 1,000,000 km² (superficie): Aproximadamente el tamaño de Egipto, umbral para "país grande"
- 50,000,000 (clasificación): Países muy poblados como España, Corea
- 10,000,000 - 50,000,000: Rango de población media
- 30,000,000 (América): Umbral para países grandes del continente

Estos son valores **arbitrarios pero razonables** basados en demografía mundial.

**Si quisiera hacerlos configurables:**

**Opción 1: Variables al inicio (permitido)**
```python
# Configuración de umbrales
UMBRAL_POBLACION_ALTA = 10000000
UMBRAL_SUPERFICIE_GRANDE = 1000000
UMBRAL_MUY_POBLADO = 50000000
UMBRAL_AMERICA_GRANDE = 30000000

# Luego en el código:
if poblacion > UMBRAL_POBLACION_ALTA:
    print("País con población alta")
```
- **Ventaja:** Fácil de modificar, nombres descriptivos
- **Desventaja:** Requiere editar el código

**Opción 2: Solicitar al usuario (permitido)**
```python
print("Configuración de análisis:")
umbral_poblacion = int(input("Umbral de población alta: "))
umbral_superficie = float(input("Umbral de superficie grande: "))
```
- **Ventaja:** Usuario decide los criterios
- **Desventaja:** Más complejo, puede ser confuso

**Opción 3: Archivo de configuración (NO permitido)**
```python
# config.txt
# umbral_poblacion=10000000
```
No permitido porque no podemos usar archivos.

**Por qué están "hardcodeados":**
- Simplifica el programa
- Son requisitos fijos del TP
- Evita complejidad innecesaria para el estudiante

**Justificación de Evaluación:**
Evalúa:
- Comprensión del origen de los requisitos
- Conocimiento de constantes y configuración
- Capacidad de proponer extensiones
- Entendimiento de "hardcoding" vs configurabilidad

---

### Pregunta 18: Formateo de Números

**Pregunta:**
Usás `{poblacion:,}` y `{densidad:.2f}` en los f-strings. Explicá qué hace cada especificador de formato y por qué los elegiste.

**Respuesta Esperada:**

**Especificador `:,` (separador de miles):**
```python
poblacion = 45000000
print(f"{poblacion:,}")  # Salida: 45,000,000
```
- La coma `,` después de los dos puntos indica "usar separador de miles"
- En locale inglés/internacional usa coma
- Hace los números grandes más legibles

**Especificador `:.2f` (decimales fijos):**
```python
densidad = 16.187234
print(f"{densidad:.2f}")  # Salida: 16.19
```
- `.2` indica "2 decimales"
- `f` indica "formato float (punto fijo)"
- Redondea automáticamente (16.187 → 16.19)

**Otros especificadores usados:**

**`:>15,.0f` (línea 326):**
```python
print(f"{poblacion_proyectada:>15,.0f}")
```
- `>15`: Alinear a la derecha en 15 caracteres
- `,`: Separador de miles
- `.0f`: Sin decimales (entero)
- Ejemplo: `"     45,900,000"`

**`:3` (línea 326 para año):**
```python
print(f"Año {anio:3}:")
```
- Reserva 3 caracteres para el número
- Alinea los años: "Año   1", "Año  10", "Año 100"

**Por qué los elegí:**
1. **Legibilidad:** 45,000,000 es más fácil de leer que 45000000
2. **Precisión apropiada:** La densidad con 2 decimales es suficiente
3. **Alineación:** En tablas de simulación, los números quedan prolijos
4. **Profesionalismo:** El formateo hace que la salida sea más presentable

**Sin formato vs con formato:**
```
Sin formato: Población: 45000000 habitantes
Con formato: Población: 45,000,000 habitantes

Sin formato: Densidad: 16.18705035971223 hab/km²
Con formato: Densidad: 16.19 hab/km²
```

**Justificación de Evaluación:**
Evalúa:
- Conocimiento de f-strings avanzados
- Comprensión de especificadores de formato
- Atención al detalle en la presentación
- Capacidad de explicar decisiones de UI

---

## CATEGORÍA H: Casos Especiales y Errores

---

### Pregunta 19: Casos Límite

**Pregunta:**
¿Qué pasa en tu programa si el usuario ingresa una tasa de crecimiento negativa (ej: -5%)? ¿Y si ingresa 0%? ¿El programa lo permite? ¿Debería permitirlo?

**Respuesta Esperada:**

**Comportamiento actual:**

El código (línea 299):
```python
tasa_crecimiento = float(input("Ingrese la tasa de crecimiento anual (%): "))
```
**No hay validación** de la tasa. Se acepta cualquier valor.

**Con tasa negativa (-5%):**
```
Población inicial: 45,000,000
Tasa: -5%

Año 1: 42,750,000  (45M * 0.95)
Año 2: 40,612,500  (42.75M * 0.95)
Año 3: 38,581,875  (decrece)
```
- **Funciona correctamente** matemáticamente
- Representa **decrecimiento poblacional** (emigración, crisis)
- **Debería permitirse** porque es un escenario real

**Con tasa 0%:**
```
Población inicial: 45,000,000
Tasa: 0%

Año 1: 45,000,000  (45M * 1.00)
Año 2: 45,000,000  (sin cambio)
Año 3: 45,000,000  (sin cambio)
```
- **Funciona correctamente**
- Representa **población estable**
- **Debería permitirse** porque es un escenario válido

**Caso problemático: tasa = -100%:**
```
Año 1: 45M * 0 = 0
Año 2: 0 * 0 = 0
```
- La población se vuelve 0 y permanece en 0
- Matemáticamente correcto pero poco realista

**Caso problemático: tasa < -100% (ej: -150%):**
```
Año 1: 45M * (1 - 1.5) = 45M * (-0.5) = -22,500,000
```
- **¡Población negativa!**
- Esto es un error lógico
- Debería validarse

**Cómo mejorar la validación:**
```python
tasa = float(input("Ingrese la tasa: "))
while tasa < -100:
    print("Error: la tasa no puede ser menor a -100%")
    tasa = float(input("Ingrese nuevamente: "))
```

**Resumen de lo que debería permitirse:**
| Tasa | ¿Válida? | Significado |
|------|----------|-------------|
| > 0 | ✓ | Crecimiento |
| = 0 | ✓ | Estabilidad |
| -100 < tasa < 0 | ✓ | Decrecimiento |
| ≤ -100 | ✗ | Población negativa |

**Justificación de Evaluación:**
Evalúa:
- Pensamiento crítico sobre casos límite
- Comprensión matemática del modelo
- Capacidad de identificar errores potenciales
- Propuesta de mejoras

---

### Pregunta 20: División por Cero

**Pregunta:**
En tu programa calculás `densidad = poblacion / superficie`. ¿Puede ocurrir una división por cero? ¿Cómo lo prevenís? ¿Qué pasaría si no lo previnieran?

**Respuesta Esperada:**

**¿Puede ocurrir división por cero?**

En el código actual, **NO puede ocurrir** porque la superficie se valida:

```python
superficie = float(input("Ingrese la superficie en km²: "))
while superficie <= 0:
    print("Error: La superficie debe ser un número positivo mayor a cero.")
    superficie = float(input("Ingrese la superficie nuevamente: "))
```

La condición `while superficie <= 0` garantiza que:
- No se acepta 0
- No se acepta valores negativos
- Solo continúa cuando `superficie > 0`

**Cómo lo prevengo:**
1. **Validación en la carga:** El while no permite superficie ≤ 0
2. **Verificación de datos cargados:** Antes de calcular densidad, verifico `datos_cargados`
3. **Orden de ejecución:** La densidad solo se calcula si hay datos válidos

**Si NO lo previniera:**

```python
# Sin validación
superficie = float(input("Superficie: "))  # Usuario ingresa 0
# ...
densidad = poblacion / superficie  # 45000000 / 0
```

**Error resultante:**
```
ZeroDivisionError: float division by zero
```
El programa se **detendría abruptamente** con un error.

**¿Por qué `<= 0` y no solo `== 0`?**
- Superficie negativa tampoco tiene sentido físico
- Previene tanto el cero como valores absurdos
- Es más robusto

**Otros lugares donde podría haber división por cero:**

```python
crecimiento_porcentual = (crecimiento_absoluto / poblacion) * 100
```
- `poblacion` también está validada como `> 0`
- No puede ser cero

**Defensa en profundidad:**
El programa tiene múltiples capas de protección:
1. Validación de entrada con while
2. Verificación de datos_cargados
3. Flujo de control que impide llegar a cálculos sin datos

**Justificación de Evaluación:**
Evalúa:
- Comprensión de errores de ejecución
- Conocimiento de validación defensiva
- Capacidad de trazar flujo de datos
- Pensamiento preventivo en programación

---

## Resumen de Preguntas por Categoría

| # | Categoría | Pregunta | Dificultad |
|---|-----------|----------|------------|
| 1 | Variables | Inicialización 0 vs 0.0 vs None | Alta |
| 2 | Variables | Variable de control booleana | Media-Alta |
| 3 | While | Input antes y dentro del while | Alta |
| 4 | While | While True vs condición directa | Media-Alta |
| 5 | Match-Case | Match-case vs if-elif-else | Media |
| 6 | Match-Case | Case default y orden | Alta |
| 7 | Condicionales | If simple vs if-else | Media |
| 8 | Condicionales | Orden en if-elif-else | Alta |
| 9 | Condicionales | Anidadas vs operador and | Alta |
| 10 | For | Range y el +1 | Media-Alta |
| 11 | Cálculos | Fórmula de crecimiento | Alta |
| 12 | Cálculos | Variable auxiliar | Media-Alta |
| 13 | Flujo | Secuencia de ejecución | Alta |
| 14 | Errores | Validación de tipo de dato | Media-Alta |
| 15 | Strings | Comparación de continente | Media |
| 16 | Diseño | Sin funciones | Media |
| 17 | Diseño | Umbrales hardcodeados | Media |
| 18 | Formato | Especificadores f-string | Media-Alta |
| 19 | Límites | Tasa negativa y cero | Alta |
| 20 | Errores | División por cero | Alta |

---

## Guía de Evaluación de Respuestas

### Respuesta Excelente (100%)
- Responde correctamente todos los puntos
- Justifica con ejemplos de código
- Demuestra comprensión profunda
- Menciona alternativas y trade-offs
- Usa terminología técnica correcta

### Respuesta Muy Buena (80%)
- Responde correctamente la mayoría de puntos
- Justifica adecuadamente
- Demuestra buena comprensión
- Puede omitir algunos detalles menores

### Respuesta Buena (60%)
- Responde los puntos principales
- Justificación básica pero correcta
- Comprensión adecuada del concepto central
- Puede tener imprecisiones menores

### Respuesta Insuficiente (<60%)
- No responde o responde incorrectamente
- No puede justificar sus decisiones
- Demuestra falta de comprensión
- Usa terminología incorrecta
- Posible indicador de fraude académico

---

**Documento para uso exclusivo del docente**

*Cátedra de Programación 1 - Año 2026*