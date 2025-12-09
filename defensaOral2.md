# Preguntas para Defensa Oral - Trabajo Práctico Integrador Documento 2

## Banco de Preguntas de Alta Complejidad

---

## Información para el Docente

Este documento contiene **20 preguntas de alta complejidad** diseñadas para evaluar la comprensión profunda del estudiante sobre el código refactorizado con funciones y manejo de excepciones. Las preguntas están formuladas para:

1. **Detectar fraude académico** o uso directo de IA sin comprensión
2. **Evaluar pensamiento crítico** y capacidad de razonamiento sobre modularización
3. **Verificar dominio conceptual** de funciones, parámetros, retornos y excepciones
4. **Comprobar autoría** mediante preguntas sobre decisiones de diseño

### Instrucciones de Uso

- Seleccionar **mínimo 5 preguntas** de diferentes categorías
- El estudiante debe responder **sin acceso al código** (o con acceso limitado)
- Evaluar no solo la respuesta correcta sino la **justificación y razonamiento**
- Prestar atención a respuestas **memorizadas vs. comprendidas**
- Solicitar **modificaciones en vivo** para verificar comprensión real

### Señales de Alerta (posible fraude)

- No puede explicar qué parámetros recibe una función que él escribió
- No comprende la diferencia entre parámetro y argumento
- No puede explicar por qué usó `try/except` en un lugar específico
- No sabe qué retorna una función que él creó
- No puede modificar una función simple en vivo
- Confunde `return` con `print`

---

## CATEGORÍA A: Definición y Estructura de Funciones

---

### Pregunta 1: Anatomía de una Función

**Pregunta:**
En tu función `cargar_datos_pais()`, identificá y explicá cada parte: el `def`, el nombre, los paréntesis, el `-> tuple`, los dos puntos, el docstring y el `return`. ¿Qué pasaría si omitieras alguno de estos elementos?

**Respuesta Esperada:**

```python
def cargar_datos_pais() -> tuple:
    """
    Solicita los datos del país al usuario con validación.

    Returns:
        tuple: (nombre, poblacion, superficie, continente)
    """
    # ... código ...
    return (nombre, poblacion, superficie, continente)
```

**Análisis de cada parte:**

1. **`def`**: Palabra reservada que indica "definición de función". Sin ella, Python no reconoce que estamos creando una función.

2. **`cargar_datos_pais`**: Nombre de la función, debe ser descriptivo y en snake_case. Es el identificador que usamos para llamarla.

3. **`()`**: Paréntesis que contienen los parámetros. Están vacíos porque esta función no recibe datos de entrada.

4. **`-> tuple`**: Type hint (anotación de tipo) que indica qué tipo de dato retorna la función. Es opcional pero mejora la documentación.

5. **`:`**: Dos puntos que indican el inicio del cuerpo de la función. Sin ellos hay `SyntaxError`.

6. **Docstring `""" """`**: Documentación de la función. Explica qué hace, qué recibe y qué retorna. Es buena práctica pero no obligatorio.

7. **`return`**: Sentencia que devuelve un valor al código que llamó a la función y termina su ejecución.

**Si omitiera:**
- Sin `def`: `SyntaxError` - Python no entiende qué queremos hacer
- Sin nombre: `SyntaxError` - no podemos llamar algo sin nombre
- Sin `()`: `SyntaxError` - sintaxis incorrecta
- Sin `-> tuple`: Funciona, pero perdemos documentación de tipo
- Sin `:`: `SyntaxError` - sintaxis inválida
- Sin docstring: Funciona, pero código menos documentado
- Sin `return`: La función retorna `None` implícitamente

**Justificación de Evaluación:**
Evalúa comprensión de:
- Sintaxis de funciones en Python
- Diferencia entre elementos obligatorios y opcionales
- Propósito de cada componente

---

### Pregunta 2: Función que No Retorna vs Función que Retorna

**Pregunta:**
En tu programa, `mostrar_menu()` no tiene `return` pero `cargar_datos_pais()` sí lo tiene. ¿Cuál es la diferencia conceptual? ¿Qué retorna realmente `mostrar_menu()`? ¿Qué pasaría si intentaras guardar su resultado en una variable?

**Respuesta Esperada:**

**Diferencia conceptual:**

- **`mostrar_menu()`**: Es una función de **efecto secundario** (side effect). Su propósito es realizar una acción (mostrar texto en pantalla), no producir un valor.

- **`cargar_datos_pais()`**: Es una función **productora de datos**. Su propósito es generar y devolver información que será usada por otras partes del programa.

**¿Qué retorna `mostrar_menu()`?**

Aunque no tiene `return` explícito, **toda función en Python retorna algo**. Si no hay `return`, retorna `None` implícitamente.

```python
def mostrar_menu() -> None:
    print("===== MENÚ =====")
    # No hay return
    # Equivale a: return None
```

**Si guardara el resultado:**

```python
resultado = mostrar_menu()
print(resultado)  # Imprime: None
print(type(resultado))  # Imprime: <class 'NoneType'>
```

La variable `resultado` contendría `None`, que es un valor válido pero no útil en este contexto.

**¿Por qué diseñé así las funciones?**

| Función | Propósito | ¿Retorna? |
|---------|-----------|-----------|
| `mostrar_menu()` | Mostrar opciones | No (None) |
| `leer_opcion_menu()` | Obtener input | Sí (str) |
| `cargar_datos_pais()` | Obtener datos | Sí (tuple) |
| `mostrar_resumen()` | Mostrar info | No (None) |
| `analizar_demografia()` | Mostrar análisis | No (None) |
| `simular_crecimiento()` | Mostrar simulación | No (None) |
| `main()` | Orquestar | No (None) |

Las funciones que **muestran** no retornan. Las que **obtienen datos** sí retornan.

**Justificación de Evaluación:**
Evalúa:
- Comprensión de `return` implícito vs explícito
- Diferencia entre funciones de efecto y funciones productoras
- Diseño de interfaces de funciones

---

### Pregunta 3: El Patrón `if __name__ == "__main__"`

**Pregunta:**
Al final de tu código tenés `if __name__ == "__main__": main()`. Explicá qué significa `__name__`, cuándo vale `"__main__"`, y qué pasaría si eliminaras esta línea. ¿Podrías ejecutar el programa igual?

**Respuesta Esperada:**

**¿Qué es `__name__`?**

`__name__` es una variable especial (dunder = double underscore) que Python crea automáticamente para cada módulo. Su valor depende de **cómo se ejecuta el archivo**:

1. **Si ejecuto el archivo directamente:**
   ```
   python gestor_pais_funciones.py
   ```
   `__name__` vale `"__main__"`

2. **Si importo el archivo desde otro módulo:**
   ```python
   import gestor_pais_funciones
   ```
   `__name__` vale `"gestor_pais_funciones"` (el nombre del módulo)

**¿Por qué usar este patrón?**

```python
if __name__ == "__main__":
    main()
```

Esto permite que el archivo tenga **doble propósito**:

1. **Como programa ejecutable:** Si lo corro directamente, `main()` se ejecuta
2. **Como módulo importable:** Si lo importo, las funciones están disponibles pero `main()` NO se ejecuta automáticamente

**Ejemplo práctico:**

```python
# En otro archivo: test_funciones.py
import gestor_pais_funciones

# Puedo usar las funciones individualmente
gestor_pais_funciones.mostrar_menu()
datos = gestor_pais_funciones.cargar_datos_pais()

# Sin el if __name__, al hacer import se ejecutaría todo el main()
```

**Si eliminara esta línea:**

**Opción 1: Solo dejo `main()` sin el `if`:**
```python
# Al final del archivo
main()  # Se ejecuta SIEMPRE, incluso al importar
```
- El programa funciona si lo ejecuto directamente
- Pero al importarlo, se ejecutaría automáticamente (no deseado)

**Opción 2: No llamo a `main()` en absoluto:**
```python
# Archivo termina después de def main():
```
- Al ejecutar el archivo, no pasa nada
- Las funciones existen pero nadie las llama
- Necesitaría ejecutar manualmente: `python -c "import gestor_pais_funciones; gestor_pais_funciones.main()"`

**Justificación de Evaluación:**
Evalúa:
- Comprensión de módulos en Python
- Diferencia entre ejecutar e importar
- Buenas prácticas de estructuración

---

## CATEGORÍA B: Parámetros y Argumentos

---

### Pregunta 4: Parámetros vs Argumentos

**Pregunta:**
En `mostrar_resumen(nombre, poblacion, superficie, continente)`, ¿qué son `nombre, poblacion, superficie, continente`? ¿Son parámetros o argumentos? ¿Y cuando llamás a la función en `main()` con `mostrar_resumen(nombre_pais, poblacion, superficie, continente)`?

**Respuesta Esperada:**

**Definición de términos:**

- **Parámetro**: Variable que aparece en la **definición** de la función. Es un "placeholder" o "variable local" que recibirá un valor.

- **Argumento**: Valor real que se **pasa** a la función cuando se la llama.

**En la definición (parámetros):**
```python
def mostrar_resumen(nombre, poblacion, superficie, continente) -> None:
    #                ^^^^^^  ^^^^^^^^^  ^^^^^^^^^^  ^^^^^^^^^^
    #                Estos son PARÁMETROS (variables locales de la función)
```

**En la llamada (argumentos):**
```python
mostrar_resumen(nombre_pais, poblacion, superficie, continente)
#               ^^^^^^^^^^^  ^^^^^^^^^  ^^^^^^^^^^  ^^^^^^^^^^
#               Estos son ARGUMENTOS (valores que se pasan)
```

**¿Qué pasa internamente?**

Cuando llamo a la función, Python hace una **asignación implícita**:
```python
# Es como si hiciera:
nombre = nombre_pais
poblacion = poblacion  # (el de main() se copia al parámetro)
superficie = superficie
continente = continente
```

**Detalle importante:**
Los nombres pueden coincidir o no:
```python
# En main():
nombre_pais = "Argentina"

# Llamada - el argumento tiene nombre diferente al parámetro:
mostrar_resumen(nombre_pais, ...)  # nombre_pais → nombre
```

El parámetro `nombre` recibe el valor del argumento `nombre_pais`. Son variables **diferentes** con el mismo valor.

**Analogía:**
- **Parámetro** = Etiqueta del sobre vacío (espera recibir algo)
- **Argumento** = Carta que meto en el sobre (valor real)

**Tipos de argumentos (no usados en el TP pero relevantes):**

```python
# Posicionales (los que uso):
mostrar_resumen("Argentina", 45000000, 2780400, "América")

# Por nombre (keyword):
mostrar_resumen(nombre="Argentina", poblacion=45000000, ...)

# Valores por defecto:
def funcion(x, y=10):  # y tiene valor por defecto
```

**Justificación de Evaluación:**
Evalúa:
- Diferencia conceptual clave en funciones
- Comprensión del paso de datos
- Terminología técnica correcta

---

### Pregunta 5: ¿Por Qué `cargar_datos_pais()` No Recibe Parámetros?

**Pregunta:**
Tu función `cargar_datos_pais()` no recibe ningún parámetro, pero retorna 4 valores. En cambio, `mostrar_resumen()` recibe 4 parámetros pero no retorna nada. ¿Por qué diseñaste las funciones así? ¿Podrías haberlo hecho al revés?

**Respuesta Esperada:**

**Diseño actual y su justificación:**

**`cargar_datos_pais() -> tuple`:**
- **No recibe parámetros** porque su trabajo es **obtener datos nuevos** del usuario mediante `input()`
- **Retorna una tupla** porque necesita **comunicar los datos obtenidos** al código que la llamó
- Los datos no existen antes de llamar a la función; ella los crea

**`mostrar_resumen(nombre, poblacion, superficie, continente) -> None`:**
- **Recibe 4 parámetros** porque necesita **datos existentes** para mostrar
- **No retorna nada** porque su trabajo es **mostrar en pantalla** (efecto secundario)
- Solo formatea y presenta datos, no produce datos nuevos

**¿Podría hacerlo al revés?**

**Opción alternativa 1: `cargar_datos_pais` recibe parámetros**
```python
def cargar_datos_pais(nombre_actual, poblacion_actual, ...):
    # ¿Para qué servirían estos parámetros?
    # No tiene sentido, porque queremos datos NUEVOS del usuario
```
- No tendría sentido recibir datos si vamos a pedir otros nuevos
- A menos que quisiera mostrar "valor anterior" como referencia

**Opción alternativa 2: `mostrar_resumen` retorna algo**
```python
def mostrar_resumen(nombre, poblacion, superficie, continente) -> str:
    densidad = poblacion / superficie
    resumen = f"País: {nombre}\nDensidad: {densidad}"
    return resumen  # En lugar de print

# En main():
texto = mostrar_resumen(...)
print(texto)
```
- Esto **sí tendría sentido** y es un patrón válido
- Separa la **generación** del texto de su **presentación**
- Pero agrega complejidad innecesaria para este TP

**Opción alternativa 3: Usar variables globales (MAL)**
```python
nombre_pais = ""  # Global

def cargar_datos_pais():
    global nombre_pais
    nombre_pais = input("...")

def mostrar_resumen():  # Sin parámetros
    global nombre_pais
    print(f"País: {nombre_pais}")
```
- **Funciona pero es mala práctica**
- Las funciones dependen de estado externo
- Difícil de testear y mantener
- Viola el principio de bajo acoplamiento

**Por qué mi diseño es correcto:**
- `cargar_datos_pais`: Es una **función productora** (factory function)
- `mostrar_resumen`: Es una **función consumidora** (toma datos, hace algo con ellos)
- Los datos fluyen **explícitamente** mediante parámetros y retornos
- No hay dependencias ocultas (variables globales)

**Justificación de Evaluación:**
Evalúa:
- Comprensión de diseño de funciones
- Diferencia entre funciones productoras y consumidoras
- Conocimiento de alternativas y sus problemas

---

### Pregunta 6: Paso de Parámetros por Valor vs Referencia

**Pregunta:**
En `simular_crecimiento(poblacion)`, si dentro de la función modificás el valor de `poblacion`, ¿se modifica también la variable `poblacion` de `main()`? Explicá qué tipo de paso de parámetros usa Python.

**Respuesta Esperada:**

**Comportamiento en mi código:**

```python
def simular_crecimiento(poblacion) -> None:
    # ...
    poblacion_proyectada = poblacion  # Copio el valor
    for anio in range(1, anios + 1):
        poblacion_proyectada = poblacion_proyectada * (1 + tasa / 100)
    # 'poblacion' original no se modifica

# En main():
poblacion = 45000000
simular_crecimiento(poblacion)
print(poblacion)  # Sigue siendo 45000000
```

**¿Por qué no se modifica?**

Python usa un modelo llamado **"pass by object reference"** o **"pass by assignment"**:

1. **Para tipos inmutables** (int, float, str, tuple):
   - Se pasa una **referencia al objeto**
   - Pero como el objeto es inmutable, cualquier "modificación" crea un **nuevo objeto**
   - La variable original no se afecta

2. **Para tipos mutables** (list, dict, set):
   - Se pasa la **misma referencia**
   - Las modificaciones **sí afectan** al objeto original

**Ejemplo con inmutable (mi caso):**
```python
def modificar(x):
    print(f"Antes: x = {x}, id = {id(x)}")
    x = x + 1  # Crea un NUEVO entero, reasigna x
    print(f"Después: x = {x}, id = {id(x)}")

valor = 10
print(f"Original: {id(valor)}")
modificar(valor)
print(f"Valor después: {valor}")  # Sigue siendo 10
```

**Ejemplo con mutable (hipotético, no permitido en TP):**
```python
def modificar_lista(lista):
    lista.append(4)  # Modifica el objeto original

mi_lista = [1, 2, 3]
modificar_lista(mi_lista)
print(mi_lista)  # [1, 2, 3, 4] - ¡Fue modificada!
```

**Por qué usé una variable auxiliar:**
```python
def simular_crecimiento(poblacion) -> None:
    poblacion_proyectada = poblacion  # Creo copia explícita
```
- Aunque `poblacion` (int) no se modificaría en `main()` de todas formas
- Es **buena práctica** crear una variable auxiliar
- Hace explícita la intención de no modificar el dato original
- Mejora la legibilidad del código

**Justificación de Evaluación:**
Evalúa:
- Comprensión del modelo de paso de parámetros de Python
- Diferencia entre tipos mutables e inmutables
- Decisiones de diseño defensivo

---

## CATEGORÍA C: Retorno de Valores y Tuplas

---

### Pregunta 7: Retorno de Tupla y Desempaquetado

**Pregunta:**
Tu función `cargar_datos_pais()` retorna `(nombre, poblacion, superficie, continente)`. En `main()` lo recibís como `nombre_pais, poblacion, superficie, continente = cargar_datos_pais()`. Explicá qué es una tupla, qué es el desempaquetado, y qué pasaría si pusieras más o menos variables a la izquierda.

**Respuesta Esperada:**

**¿Qué es una tupla?**

Una tupla es una **secuencia inmutable** de elementos. Se crea con paréntesis (o sin ellos en el return):

```python
# Formas de crear tuplas:
tupla1 = (1, 2, 3)
tupla2 = 1, 2, 3  # Paréntesis opcionales
tupla3 = ("Argentina", 45000000, 2780400.0, "América")
```

Características:
- **Inmutable**: No se pueden modificar sus elementos después de crear
- **Ordenada**: Los elementos tienen posición fija
- **Permite diferentes tipos**: Puede contener int, str, float mezclados

**¿Qué es el desempaquetado (unpacking)?**

Es asignar los elementos de una tupla a múltiples variables en una sola línea:

```python
# Empaquetado (crear tupla):
datos = ("Argentina", 45000000, 2780400.0, "América")

# Desempaquetado (extraer valores):
nombre, poblacion, superficie, continente = datos
# Equivale a:
# nombre = datos[0]
# poblacion = datos[1]
# superficie = datos[2]
# continente = datos[3]
```

**En mi código:**
```python
# La función retorna una tupla:
def cargar_datos_pais() -> tuple:
    return (nombre, poblacion, superficie, continente)

# En main(), desempaqueto directamente:
nombre_pais, poblacion, superficie, continente = cargar_datos_pais()
```

**¿Qué pasa si hay diferente cantidad de variables?**

**Menos variables:**
```python
nombre, poblacion = cargar_datos_pais()  # Solo 2 variables
# ValueError: too many values to unpack (expected 2)
```
La tupla tiene 4 elementos, pero solo hay 2 variables. Python no sabe dónde poner los otros 2.

**Más variables:**
```python
a, b, c, d, e = cargar_datos_pais()  # 5 variables
# ValueError: not enough values to unpack (expected 5, got 4)
```
La tupla tiene 4 elementos, pero hay 5 variables. Falta un valor.

**Solución con `*` (no requerido en TP):**
```python
nombre, *resto = cargar_datos_pais()
# nombre = "Argentina"
# resto = [45000000, 2780400.0, "América"]  # Lista con el resto
```

**¿Por qué no retorno un diccionario? (no permitido)**
```python
# Alternativa (no permitida):
def cargar_datos_pais():
    return {
        "nombre": nombre,
        "poblacion": poblacion,
        ...
    }

# Más explícito pero requiere diccionarios
datos = cargar_datos_pais()
print(datos["nombre"])
```

**Justificación de Evaluación:**
Evalúa:
- Comprensión de tuplas
- Conocimiento de desempaquetado
- Capacidad de predecir errores

---

### Pregunta 8: ¿Por Qué Retornar Tupla y No Variables Separadas?

**Pregunta:**
En Python, una función solo puede retornar UN valor. Sin embargo, tu `cargar_datos_pais()` retorna 4 datos. ¿Cómo es esto posible? ¿Por qué no hiciste 4 funciones separadas, una para cada dato?

**Respuesta Esperada:**

**¿Cómo retorna 4 datos si solo puede retornar uno?**

La clave está en que **retorno UN objeto que contiene 4 valores**: una tupla.

```python
return (nombre, poblacion, superficie, continente)
#      ^----------------------------------------^
#      Esto es UN solo objeto: una tupla de 4 elementos
```

Técnicamente, sigue siendo un solo valor de retorno, solo que ese valor es una estructura compuesta.

**¿Por qué no 4 funciones separadas?**

**Opción alternativa:**
```python
def cargar_nombre() -> str:
    return input("Nombre: ")

def cargar_poblacion() -> int:
    # validación...
    return poblacion

def cargar_superficie() -> float:
    # validación...
    return superficie

def cargar_continente() -> str:
    return input("Continente: ")

# En main():
nombre = cargar_nombre()
poblacion = cargar_poblacion()
superficie = cargar_superficie()
continente = cargar_continente()
```

**Problemas de este enfoque:**

1. **Cohesión baja**: Los 4 datos están relacionados (son de UN país). Separarlos rompe esa relación conceptual.

2. **Más llamadas a funciones**: 4 llamadas en lugar de 1.

3. **No se puede cancelar a mitad**: Si el usuario carga el nombre y luego quiere cancelar, ya está parcialmente cargado.

4. **Código repetitivo**: Cada función tendría estructura similar.

5. **Difícil de mantener**: Si agrego un campo nuevo, debo crear otra función y modificar `main()`.

**Principio de diseño: Alta Cohesión**

Una función debe hacer **una tarea completa y coherente**. "Cargar los datos de un país" es UNA tarea, aunque involucre 4 datos.

```python
# Alta cohesión: Una función = Una responsabilidad completa
def cargar_datos_pais() -> tuple:
    """Carga TODOS los datos de UN país"""
    # Todo el proceso de carga está junto
```

**¿Cuándo SÍ separaría en funciones?**

Si la validación fuera muy compleja:
```python
def validar_poblacion(mensaje: str) -> int:
    """Función auxiliar para validar enteros positivos"""
    while True:
        try:
            valor = int(input(mensaje))
            if valor > 0:
                return valor
        except ValueError:
            pass

def cargar_datos_pais() -> tuple:
    nombre = input("Nombre: ")
    poblacion = validar_poblacion("Población: ")  # Reutiliza validación
    # ...
```

Pero en el TP básico, no es necesario ese nivel de abstracción.

**Justificación de Evaluación:**
Evalúa:
- Comprensión de cohesión
- Diseño de funciones
- Capacidad de argumentar decisiones

---

## CATEGORÍA D: Manejo de Excepciones

---

### Pregunta 9: Try-Except y el Flujo de Ejecución

**Pregunta:**
En la validación de población tenés un `try-except` dentro de un `while`. Si el usuario ingresa "abc", explicá paso a paso qué líneas se ejecutan, en qué orden, y dónde continúa el programa.

**Respuesta Esperada:**

**Código relevante:**
```python
poblacion = input("Ingrese la población: ")
while True:
    try:
        poblacion = int(poblacion)
        if poblacion <= 0:
            print("Error: debe ser positiva.")
            poblacion = input("Ingrese nuevamente: ")
        else:
            break
    except ValueError:
        print("Error: debe ingresar un número entero.")
        poblacion = input("Ingrese nuevamente: ")
```

**Escenario: Usuario ingresa "abc"**

**Paso 1:** `poblacion = input(...)` → `poblacion = "abc"`

**Paso 2:** `while True:` → Entramos al bucle

**Paso 3:** `try:` → Iniciamos bloque try

**Paso 4:** `poblacion = int(poblacion)` → `int("abc")`
- Python intenta convertir "abc" a entero
- **¡FALLA!** → Se lanza `ValueError`

**Paso 5:** El flujo **SALTA** al bloque `except ValueError:`
- Las líneas dentro del `try` después de `int()` **NO se ejecutan**
- El `if poblacion <= 0` **NUNCA se evalúa** en esta iteración

**Paso 6:** `print("Error: debe ingresar...")` → Se muestra el mensaje

**Paso 7:** `poblacion = input(...)` → Usuario ingresa nuevo valor (ej: "45000000")

**Paso 8:** Fin del except, el `while True` **vuelve al inicio**

**Paso 9:** `try:` → Nuevo intento

**Paso 10:** `poblacion = int("45000000")` → `poblacion = 45000000` ✓
- Conversión exitosa, **NO hay excepción**

**Paso 11:** `if poblacion <= 0:` → `if 45000000 <= 0:` → `False`

**Paso 12:** `else: break` → Sale del while

**Diagrama de flujo:**

```
                    ┌─────────────────┐
                    │ input inicial   │
                    └────────┬────────┘
                             ▼
              ┌─────────────────────────────┐
         ┌───►│      while True:            │
         │    └──────────────┬──────────────┘
         │                   ▼
         │    ┌─────────────────────────────┐
         │    │   try:                      │
         │    │     int(poblacion)          │───────┐
         │    └──────────────┬──────────────┘       │
         │                   │ Éxito                │ ValueError
         │                   ▼                      ▼
         │    ┌─────────────────────────────┐    ┌──────────────┐
         │    │   if poblacion <= 0:        │    │ except:      │
         │    └──────────────┬──────────────┘    │  print error │
         │          True     │     False         │  input nuevo │
         │           │       │       │           └──────┬───────┘
         │           ▼       │       ▼                  │
         │    ┌──────────┐   │  ┌─────────┐             │
         │    │ print    │   │  │  break  │             │
         │    │ input    │   │  └────┬────┘             │
         │    └────┬─────┘   │       │                  │
         │         │         │       ▼                  │
         └─────────┴─────────┘    [SALE]                │
                                   DEL                  │
                                  WHILE                 │
         └──────────────────────────────────────────────┘
```

**Justificación de Evaluación:**
Evalúa:
- Comprensión del flujo try-except
- Capacidad de trazar ejecución
- Entendimiento de excepciones

---

### Pregunta 10: ¿Por Qué `except ValueError` y No Solo `except`?

**Pregunta:**
En tu código usás `except ValueError:`. ¿Qué pasaría si usaras solo `except:` sin especificar el tipo? ¿Por qué es mejor especificar? ¿Qué otros tipos de excepciones podrían ocurrir en esa línea?

**Respuesta Esperada:**

**Diferencia:**

```python
# Específico (mi código):
except ValueError:
    print("Error de tipo")

# Genérico:
except:
    print("Algún error")

# También genérico:
except Exception:
    print("Algún error")
```

**¿Por qué especificar `ValueError`?**

1. **Precisión**: Solo capturo el error que **espero y sé manejar**
2. **Otros errores se propagan**: Si hay un bug diferente, lo veo en lugar de ocultarlo
3. **Buena práctica**: PEP 8 recomienda no usar `except:` desnudo
4. **Debugging**: Si uso `except:` genérico, podría ocultar errores inesperados

**¿Qué pasa con `except:` genérico?**

```python
while True:
    try:
        poblacion = int(input("Población: "))  # Usuario presiona Ctrl+C
        if poblacion <= 0:
            print("Debe ser positivo")
        else:
            break
    except:  # ¡Captura TODO!
        print("Ingrese un número válido")
```

Si el usuario presiona **Ctrl+C** (KeyboardInterrupt):
- Con `except ValueError:` → El programa **se detiene** (correcto, el usuario quiere salir)
- Con `except:` → Muestra "Ingrese un número válido" y **sigue pidiendo** (incorrecto)

**Otros errores que podrían ocurrir:**

| Excepción | Causa | ¿Debería capturarla? |
|-----------|-------|---------------------|
| `ValueError` | `int("abc")` | ✓ Sí, la espero |
| `KeyboardInterrupt` | Ctrl+C | ✗ No, dejar que salga |
| `EOFError` | Input en archivo vacío | ✗ Problema del sistema |
| `MemoryError` | Sin memoria | ✗ Error grave |

**Capturar múltiples excepciones específicas:**

```python
except (ValueError, TypeError):
    print("Error de tipo o valor")
```

Útil si esperamos varios tipos de error específicos.

**Justificación de Evaluación:**
Evalúa:
- Comprensión de tipos de excepciones
- Buenas prácticas de manejo de errores
- Pensamiento defensivo

---

### Pregunta 11: Ubicación del Try-Except

**Pregunta:**
En tu código, el `try-except` está DENTRO del `while`. ¿Qué pasaría si pusieras el `while` DENTRO del `try`? Escribí ambas versiones y explicá la diferencia de comportamiento.

**Respuesta Esperada:**

**Versión actual (try dentro de while):**
```python
while True:
    try:
        poblacion = int(input("Población: "))
        if poblacion <= 0:
            print("Debe ser positivo")
        else:
            break
    except ValueError:
        print("Debe ser un número")
```

**Versión alternativa (while dentro de try):**
```python
try:
    while True:
        poblacion = int(input("Población: "))
        if poblacion <= 0:
            print("Debe ser positivo")
        else:
            break
except ValueError:
    print("Debe ser un número")
    # ¿Y ahora qué? El while ya terminó...
```

**Diferencia de comportamiento:**

**Versión 1 (mi código):**
```
Usuario ingresa: "abc"
→ ValueError capturado
→ Muestra error
→ while continúa
→ Pide input de nuevo
→ Usuario ingresa: "45000000"
→ Éxito, sale del while
```
**El usuario puede reintentar infinitamente.**

**Versión 2 (while dentro de try):**
```
Usuario ingresa: "abc"
→ ValueError capturado
→ Salta FUERA del while (al except)
→ Muestra error
→ FIN del bloque try-except
→ El programa continúa SIN un valor válido
```
**El usuario solo tiene UNA oportunidad.**

**¿Por qué mi versión es correcta?**

El `try-except` debe estar **dentro** del bucle porque:

1. Cada **iteración** puede fallar independientemente
2. Queremos **reintentar** después de cada error
3. El bucle debe **sobrevivir** a las excepciones

**Analogía:**

```
Versión 1 (correcta):
while (quiero_seguir):
    try:
        hacer_algo_riesgoso()
    except:
        manejar_error()
        seguir_intentando()

Versión 2 (incorrecta):
try:
    while (quiero_seguir):
        hacer_algo_riesgoso()  # Si falla, SALE del while
except:
    manejar_error()
    # Ya no estoy en el while
```

**Justificación de Evaluación:**
Evalúa:
- Comprensión de scope de try-except
- Relación entre bucles y excepciones
- Capacidad de analizar variantes

---

## CATEGORÍA E: Función main() y Flujo del Programa

---

### Pregunta 12: ¿Por Qué Crear una Función main()?

**Pregunta:**
Todo el código de tu programa podría estar "suelto" sin una función `main()`. ¿Por qué lo encapsulaste en una función? ¿Qué ventajas tiene? ¿Qué pasaría si el código del menú estuviera directamente en el archivo sin estar dentro de `main()`?

**Respuesta Esperada:**

**Código actual:**
```python
def main() -> None:
    nombre_pais = None
    # ... todo el código del menú ...

if __name__ == "__main__":
    main()
```

**Alternativa sin main():**
```python
# Variables directamente en el archivo (globales)
nombre_pais = None
poblacion = None

while True:
    mostrar_menu()
    # ... código del menú ...
```

**Ventajas de usar `main()`:**

1. **Encapsulamiento de variables:**
   ```python
   # Con main(): variables son LOCALES
   def main():
       nombre_pais = None  # Solo existe dentro de main()

   # Sin main(): variables son GLOBALES
   nombre_pais = None  # Existe en todo el módulo
   ```

2. **Importabilidad:**
   ```python
   # Si otro archivo hace:
   import gestor_pais_funciones

   # Con main(): Solo se importan las funciones, no se ejecuta nada
   # Sin main(): Se ejecuta todo el código suelto
   ```

3. **Organización:**
   - Queda claro cuál es el "punto de entrada"
   - El flujo principal está contenido en un lugar

4. **Testeo:**
   ```python
   # Puedo testear funciones individualmente:
   from gestor_pais_funciones import cargar_datos_pais
   # Sin ejecutar el menú completo
   ```

5. **Estándar de la industria:**
   - Es la forma convencional de estructurar programas Python
   - Otros programadores esperan ver un `main()`

**¿Qué pasaría sin `main()`?**

1. Las variables del menú serían **globales**
2. Al **importar** el módulo, se ejecutaría el while True (problema)
3. Las funciones podrían acceder/modificar variables globales (acoplamiento)
4. Más difícil de **testear** y **depurar**

**Comparación con Documento 1:**

| Aspecto | Documento 1 | Documento 2 |
|---------|-------------|-------------|
| Variables | Globales | Locales en `main()` |
| Funciones | No permitidas | Obligatorias |
| Modularidad | Baja | Alta |
| Importable | No | Sí |

**Justificación de Evaluación:**
Evalúa:
- Comprensión de alcance de variables
- Diferencia entre código modular y script
- Buenas prácticas de estructuración

---

### Pregunta 13: Flujo de Datos en el Programa

**Pregunta:**
Dibujá o explicá cómo fluyen los datos desde que el usuario ingresa información hasta que se muestra en pantalla. Por ejemplo: ¿Cómo llega el nombre del país desde `cargar_datos_pais()` hasta `mostrar_resumen()`?

**Respuesta Esperada:**

**Flujo de datos paso a paso:**

```
┌─────────────────────────────────────────────────────────────────┐
│                           main()                                 │
│                                                                  │
│  1. Variables inicializadas como None:                          │
│     nombre_pais = None                                          │
│     poblacion = None                                            │
│     superficie = None                                           │
│     continente = None                                           │
│                                                                  │
│  2. Usuario elige opción 1:                                     │
│     ┌─────────────────────────────────────────────────────┐    │
│     │           cargar_datos_pais()                        │    │
│     │                                                      │    │
│     │  - input() → nombre = "Argentina"                    │    │
│     │  - input() + int() → poblacion = 45000000           │    │
│     │  - input() + float() → superficie = 2780400.0       │    │
│     │  - input() → continente = "América"                 │    │
│     │                                                      │    │
│     │  return (nombre, poblacion, superficie, continente) │    │
│     └──────────────────────────┬──────────────────────────┘    │
│                                │                                 │
│                                ▼                                 │
│  3. Desempaquetado en main():                                   │
│     nombre_pais, poblacion, superficie, continente = ...        │
│     nombre_pais = "Argentina"                                   │
│     poblacion = 45000000                                        │
│     superficie = 2780400.0                                      │
│     continente = "América"                                      │
│                                                                  │
│  4. Usuario elige opción 2:                                     │
│     ┌─────────────────────────────────────────────────────┐    │
│     │    mostrar_resumen(nombre_pais, poblacion,          │    │
│     │                    superficie, continente)           │    │
│     │                                                      │    │
│     │  Parámetros recibidos:                              │    │
│     │    nombre = "Argentina" (copiado de nombre_pais)    │    │
│     │    poblacion = 45000000                             │    │
│     │    superficie = 2780400.0                           │    │
│     │    continente = "América"                           │    │
│     │                                                      │    │
│     │  Cálculo:                                           │    │
│     │    densidad = 45000000 / 2780400.0 = 16.18          │    │
│     │                                                      │    │
│     │  print() → Muestra en pantalla                      │    │
│     └─────────────────────────────────────────────────────┘    │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

**Resumen del flujo:**

1. **Usuario → `cargar_datos_pais()`**:
   - Datos entran vía `input()`
   - Se validan y convierten
   - Se empaquetan en tupla

2. **`cargar_datos_pais()` → `main()`**:
   - Tupla retornada via `return`
   - Desempaquetada en 4 variables

3. **`main()` → `mostrar_resumen()`**:
   - Variables pasadas como argumentos
   - Recibidas como parámetros (copia de valores)

4. **`mostrar_resumen()` → Usuario**:
   - Cálculos con los datos
   - Salida vía `print()`

**Diagrama simplificado:**
```
Usuario ──input()──► cargar_datos_pais() ──return tuple──► main()
                                                              │
                            ┌─────────────argumentos──────────┘
                            ▼
              mostrar_resumen() ──print()──► Usuario
```

**Justificación de Evaluación:**
Evalúa:
- Comprensión del flujo de datos
- Capacidad de visualizar la ejecución
- Entendimiento de la comunicación entre funciones

---

### Pregunta 14: Variables Locales vs Variables de main()

**Pregunta:**
En `main()` tenés `nombre_pais`, y en `mostrar_resumen()` recibís el parámetro `nombre`. ¿Son la misma variable? Si dentro de `mostrar_resumen()` hicieras `nombre = "Brasil"`, ¿cambiaría `nombre_pais` en `main()`?

**Respuesta Esperada:**

**¿Son la misma variable?**

**NO**, son variables **diferentes** en **ámbitos diferentes**:

```python
def main():
    nombre_pais = "Argentina"  # Variable local de main()
    mostrar_resumen(nombre_pais, ...)  # Pasa el VALOR

def mostrar_resumen(nombre, ...):  # nombre es parámetro local
    # nombre es una COPIA del valor de nombre_pais
    # nombre y nombre_pais son variables DISTINTAS
```

**Si hiciera `nombre = "Brasil"`:**

```python
def mostrar_resumen(nombre, poblacion, superficie, continente):
    nombre = "Brasil"  # Reasigna la variable LOCAL
    print(f"País: {nombre}")  # Imprime "Brasil"

def main():
    nombre_pais = "Argentina"
    mostrar_resumen(nombre_pais, ...)
    print(f"En main: {nombre_pais}")  # Sigue siendo "Argentina"
```

**Resultado:**
```
País: Brasil           # Dentro de mostrar_resumen
En main: Argentina     # nombre_pais no cambió
```

**¿Por qué no cambia?**

1. Python usa **paso por asignación**
2. `str` es un tipo **inmutable**
3. Al hacer `nombre = "Brasil"`, creamos un **nuevo string** y asignamos la variable local a ese nuevo objeto
4. La variable `nombre_pais` en `main()` sigue apuntando al string original "Argentina"

**Visualización de memoria:**

```
ANTES de reasignar:
main():     nombre_pais ────────┐
                                ▼
                         ["Argentina"]
                                ▲
mostrar():  nombre ─────────────┘


DESPUÉS de nombre = "Brasil":
main():     nombre_pais ────────┐
                                ▼
                         ["Argentina"]

mostrar():  nombre ─────────────┐
                                ▼
                         ["Brasil"] (nuevo objeto)
```

**¿Cómo SÍ podría modificar el valor original?**

Con tipos **mutables** como listas (no permitido en el TP):

```python
def modificar(datos):
    datos[0] = "Brasil"  # Modifica el objeto, no la referencia

def main():
    datos_pais = ["Argentina", 45000000]
    modificar(datos_pais)
    print(datos_pais[0])  # "Brasil" - ¡Sí cambió!
```

Pero esto es **mala práctica** porque crea efectos secundarios inesperados.

**Justificación de Evaluación:**
Evalúa:
- Comprensión de ámbito de variables
- Diferencia entre variable local y parámetro
- Modelo de memoria de Python

---

## CATEGORÍA F: Verificación de Datos y Lógica

---

### Pregunta 15: Verificación de None en las Funciones

**Pregunta:**
En `mostrar_resumen()` verificás `if nombre is None:`. ¿Por qué usás `is None` y no `== None`? ¿Qué pasaría si no hicieras esta verificación? ¿Por qué la verificación está DENTRO de la función y no en `main()` antes de llamarla?

**Respuesta Esperada:**

**¿Por qué `is None` y no `== None`?**

```python
# Comparación de identidad (recomendada para None):
if nombre is None:

# Comparación de igualdad:
if nombre == None:
```

**Diferencias:**

| Operador | Compara | Comportamiento |
|----------|---------|----------------|
| `is` | Identidad (mismo objeto en memoria) | Solo True si ES None |
| `==` | Igualdad (valor) | Puede ser sobrescrito por clases |

`None` es un **singleton** en Python (solo existe un objeto `None`). Por eso `is` es más:
- **Explícito**: Deja claro que verificamos None específicamente
- **Seguro**: No puede ser engañado por implementaciones de `__eq__`
- **Estándar**: PEP 8 recomienda `is` para None

**¿Qué pasaría sin la verificación?**

```python
def mostrar_resumen(nombre, poblacion, superficie, continente):
    # Sin verificación:
    densidad = poblacion / superficie  # None / None = ERROR

# Si llamamos sin datos cargados:
mostrar_resumen(None, None, None, None)
# TypeError: unsupported operand type(s) for /: 'NoneType' and 'NoneType'
```

El programa **crashearía** con un error poco informativo.

**¿Por qué la verificación está DENTRO de la función?**

**Opción 1 (mi código): Dentro de la función**
```python
def mostrar_resumen(nombre, poblacion, superficie, continente):
    if nombre is None:
        print("No hay datos cargados")
        return
    # ... resto del código

# En main():
mostrar_resumen(nombre_pais, poblacion, superficie, continente)
```

**Opción 2: En main() antes de llamar**
```python
def mostrar_resumen(nombre, poblacion, superficie, continente):
    # Asume que los datos son válidos
    densidad = poblacion / superficie
    # ...

# En main():
if nombre_pais is not None:
    mostrar_resumen(nombre_pais, poblacion, superficie, continente)
else:
    print("No hay datos cargados")
```

**Ventajas de mi opción (dentro):**

1. **Encapsulamiento**: La función sabe protegerse a sí misma
2. **Reutilización**: Si llamo desde otro lugar, ya está protegida
3. **Responsabilidad única**: Cada función valida sus propias precondiciones
4. **Menos código repetido**: Si tuviera 3 lugares donde llamo a la función, no repito la verificación

**Desventajas de la opción 2:**
- Si olvido verificar antes de llamar, hay error
- Código repetitivo si hay múltiples llamadas
- La función es "frágil" (depende de que el caller haga lo correcto)

**Principio de diseño:**
> Las funciones deben **validar sus entradas** (programación defensiva)

**Justificación de Evaluación:**
Evalúa:
- Comprensión de `is` vs `==`
- Diseño defensivo
- Ubicación de validaciones

---

### Pregunta 16: El `return` Temprano en Verificaciones

**Pregunta:**
En `mostrar_resumen()` usás `return` después del mensaje de error cuando los datos son None. ¿Qué hace ese `return` sin valor? ¿Por qué no usaste un `else` grande para el resto del código?

**Respuesta Esperada:**

**Código actual:**
```python
def mostrar_resumen(nombre, poblacion, superficie, continente) -> None:
    if nombre is None:
        print("No hay datos cargados.")
        return  # Sale de la función inmediatamente

    # Código que procesa los datos...
    densidad = poblacion / superficie
    print(f"País: {nombre}")
    # ...
```

**¿Qué hace `return` sin valor?**

1. **Termina la función inmediatamente**
2. **Retorna `None`** (implícitamente)
3. El código después del `return` **no se ejecuta**

Es equivalente a `return None`, pero más conciso.

**Alternativa con `else`:**
```python
def mostrar_resumen(nombre, poblacion, superficie, continente) -> None:
    if nombre is None:
        print("No hay datos cargados.")
    else:
        # Todo el código está indentado un nivel más
        densidad = poblacion / superficie
        print(f"País: {nombre}")
        print(f"Población: {poblacion}")
        print(f"Superficie: {superficie}")
        print(f"Continente: {continente}")
        print(f"Densidad: {densidad}")
```

**¿Por qué prefiero el `return` temprano?**

1. **Menos indentación**:
   - Con `else`: Todo el código principal tiene 1 nivel extra de indentación
   - Con `return`: El código principal está en el nivel base

2. **Patrón "Guard Clause"** (cláusula de guarda):
   - Primero verifico condiciones de error
   - Si hay error, salgo inmediatamente
   - El código "feliz" (happy path) queda sin anidar

3. **Más legible**:
   - Queda claro que el `if` es una verificación de precondición
   - No es una bifurcación lógica del algoritmo

4. **Escalable**:
   ```python
   def funcion_con_multiples_validaciones(a, b, c):
       if a is None:
           print("Error A")
           return
       if b <= 0:
           print("Error B")
           return
       if c == "":
           print("Error C")
           return

       # Código principal sin indentación extra
       resultado = a + b
       # ...
   ```

   Con `else` anidados sería:
   ```python
   def funcion_con_else_anidados(a, b, c):
       if a is None:
           print("Error A")
       else:
           if b <= 0:
               print("Error B")
           else:
               if c == "":
                   print("Error C")
               else:
                   # Código con 4 niveles de indentación
                   resultado = a + b
   ```

**Justificación de Evaluación:**
Evalúa:
- Comprensión de `return` temprano
- Patrón Guard Clause
- Preferencias de estilo y legibilidad

---

## CATEGORÍA G: Comparación con Documento 1

---

### Pregunta 17: Diferencias Estructurales entre Doc 1 y Doc 2

**Pregunta:**
Compará tu código del Documento 1 con el del Documento 2. ¿Cuáles son las 3 diferencias más importantes? ¿Por qué la versión con funciones es "mejor"?

**Respuesta Esperada:**

**Las 3 diferencias más importantes:**

**1. Modularización con funciones:**

| Documento 1 | Documento 2 |
|-------------|-------------|
| Todo el código en secuencia | Código dividido en 7 funciones |
| 300+ líneas seguidas | Funciones de 20-50 líneas cada una |
| Un solo bloque monolítico | Responsabilidades separadas |

```python
# Doc 1: Todo junto
while True:
    print("=== MENÚ ===")
    # ... 50 líneas de menú ...
    if opcion == "1":
        # ... 40 líneas de carga ...
    elif opcion == "2":
        # ... 30 líneas de resumen ...

# Doc 2: Modular
def mostrar_menu(): ...
def cargar_datos_pais(): ...
def main():
    while True:
        mostrar_menu()
        match opcion:
            case "1":
                datos = cargar_datos_pais()
```

**2. Manejo de excepciones:**

| Documento 1 | Documento 2 |
|-------------|-------------|
| Solo validación con `while` | `while` + `try/except` |
| Crashea con input "abc" | Captura `ValueError` |
| Usuario ve error técnico | Usuario ve mensaje amigable |

```python
# Doc 1: Sin excepciones
poblacion = int(input("Población: "))  # Crashea con "abc"
while poblacion <= 0:
    poblacion = int(input("Reingrese: "))  # También crashea

# Doc 2: Con excepciones
while True:
    try:
        poblacion = int(input("Población: "))
        if poblacion <= 0:
            print("Debe ser positivo")
        else:
            break
    except ValueError:
        print("Ingrese un número válido")
```

**3. Paso de datos explícito:**

| Documento 1 | Documento 2 |
|-------------|-------------|
| Variables globales | Variables locales + parámetros |
| Dependencias ocultas | Dependencias explícitas |
| Difícil de rastrear | Fácil de seguir el flujo |

```python
# Doc 1: Variables globales
nombre_pais = ""
# ... muchas líneas después ...
print(f"País: {nombre_pais}")  # ¿De dónde viene?

# Doc 2: Parámetros explícitos
def mostrar_resumen(nombre, poblacion, superficie, continente):
    print(f"País: {nombre}")  # Viene del parámetro
```

**¿Por qué es "mejor" la versión con funciones?**

1. **Mantenibilidad**:
   - Para cambiar cómo se muestra el resumen, solo modifico `mostrar_resumen()`
   - No tengo que buscar en 300 líneas

2. **Reutilización**:
   - Puedo usar `mostrar_menu()` en otro programa
   - Puedo testear `cargar_datos_pais()` aisladamente

3. **Legibilidad**:
   - `main()` es un resumen del programa
   - Puedo entender qué hace sin leer el detalle

4. **Testabilidad**:
   - Puedo probar cada función por separado
   - Puedo simular inputs para validar comportamiento

5. **Robustez**:
   - Las excepciones previenen crashes
   - El programa es más estable

**Justificación de Evaluación:**
Evalúa:
- Comprensión de las mejoras
- Capacidad de comparar enfoques
- Argumentación de beneficios

---

### Pregunta 18: ¿Qué Se Perdió del Documento 1?

**Pregunta:**
Al refactorizar, ¿hay algo del Documento 1 que se haya perdido o cambiado negativamente? ¿El Documento 2 es estrictamente mejor en todos los aspectos?

**Respuesta Esperada:**

**Análisis honesto de trade-offs:**

**Aspectos que podrían verse como "peores":**

1. **Complejidad aumentada:**
   - Doc 1: Un archivo, leer de arriba a abajo
   - Doc 2: Necesito "saltar" entre funciones mentalmente
   - Para un programa pequeño, las funciones pueden parecer overkill

2. **Más líneas de código:**
   ```python
   # Doc 1: Directo
   print("=== MENÚ ===")
   print("1. Cargar")

   # Doc 2: Con función
   def mostrar_menu():
       """Docstring..."""
       print("=== MENÚ ===")
       print("1. Cargar")

   # Y luego llamarla:
   mostrar_menu()
   ```

3. **Curva de aprendizaje:**
   - Funciones, parámetros, return, excepciones son conceptos nuevos
   - Un principiante podría confundirse más fácilmente

4. **Overhead de llamadas:**
   - Cada llamada a función tiene un pequeño costo
   - Irrelevante en este caso, pero existe

**Sin embargo, estos "negativos" son aceptables porque:**

1. **El código es más claro a largo plazo:**
   - Sí, hay más líneas, pero están mejor organizadas
   - Un programador experimentado lo lee más rápido

2. **La complejidad es manejable:**
   - 7 funciones no son muchas
   - Cada una tiene un propósito claro

3. **Es inversión para el futuro:**
   - Si el programa crece, ya está preparado
   - Los patrones aprendidos se reutilizan

4. **El overhead es despreciable:**
   - En un menú interactivo, milisegundos no importan
   - La claridad vale más que micro-optimizaciones

**¿Se perdió funcionalidad?**

**NO.** El comportamiento visible para el usuario es **idéntico**:
- Mismo menú
- Mismas opciones
- Mismos cálculos
- Mismos mensajes

La refactorización es **interna** (mejora estructura) no **externa** (cambio de funcionalidad).

**Conclusión:**
El Documento 2 es mejor para **programas reales** y **código profesional**. El Documento 1 es más simple para **aprender los conceptos básicos**. Ambos tienen su lugar en la enseñanza.

**Justificación de Evaluación:**
Evalúa:
- Pensamiento crítico
- Capacidad de ver trade-offs
- Madurez en el análisis

---

## CATEGORÍA H: Modificaciones en Vivo

---

### Pregunta 19: Modificación en Vivo - Agregar Validación

**Pregunta:**
Modificá en vivo la función `simular_crecimiento()` para que la tasa de crecimiento no pueda ser menor a -100%. Explicá por qué es necesario y mostrá el código.

**Respuesta Esperada:**

**¿Por qué es necesario?**

Si la tasa es menor a -100% (ej: -150%), el cálculo da población **negativa**:

```python
poblacion * (1 + (-150)/100) = poblacion * (1 - 1.5) = poblacion * (-0.5)
# 45,000,000 * (-0.5) = -22,500,000 ← ¡Población negativa!
```

Esto es matemáticamente correcto pero **físicamente imposible**.

**Código original:**
```python
# Tasa sin validación de límite inferior
while True:
    try:
        tasa = float(input("Tasa de crecimiento (%): "))
        break  # Acepta cualquier valor
    except ValueError:
        print("Error: ingrese un número")
```

**Código modificado:**
```python
# Tasa con validación de límite inferior
while True:
    try:
        tasa = float(input("Tasa de crecimiento (%): "))
        if tasa < -100:
            print("Error: la tasa no puede ser menor a -100%")
        else:
            break
    except ValueError:
        print("Error: ingrese un número válido")
```

**Verificación:**
- Input: `-150` → "Error: la tasa no puede ser menor a -100%"
- Input: `-50` → Aceptado (decrecimiento válido)
- Input: `0` → Aceptado (sin crecimiento)
- Input: `5` → Aceptado (crecimiento)

**Explicación de la lógica:**
1. El `try` captura errores de conversión (input no numérico)
2. El `if tasa < -100` valida el rango lógico
3. Solo sale del while si pasa ambas validaciones

**Justificación de Evaluación:**
Evalúa:
- Capacidad de modificar código en vivo
- Comprensión de validación de rangos
- Integración de nueva lógica en estructura existente

---

### Pregunta 20: Modificación en Vivo - Nueva Función

**Pregunta:**
Creá una nueva función llamada `calcular_densidad(poblacion, superficie)` que reciba población y superficie, y retorne la densidad. Luego modificá `mostrar_resumen()` para que use esta nueva función en lugar de calcular la densidad internamente.

**Respuesta Esperada:**

**Nueva función a crear:**
```python
def calcular_densidad(poblacion, superficie) -> float:
    """
    Calcula la densidad poblacional.

    Args:
        poblacion: Cantidad de habitantes
        superficie: Extensión en km²

    Returns:
        float: Densidad en habitantes por km²
    """
    return poblacion / superficie
```

**Función `mostrar_resumen()` original:**
```python
def mostrar_resumen(nombre, poblacion, superficie, continente) -> None:
    if nombre is None:
        print("No hay datos cargados.")
        return

    densidad = poblacion / superficie  # Cálculo interno

    print(f"País: {nombre}")
    print(f"Densidad: {densidad:.2f} hab/km²")
```

**Función `mostrar_resumen()` modificada:**
```python
def mostrar_resumen(nombre, poblacion, superficie, continente) -> None:
    if nombre is None:
        print("No hay datos cargados.")
        return

    densidad = calcular_densidad(poblacion, superficie)  # Usa la función

    print(f"País: {nombre}")
    print(f"Densidad: {densidad:.2f} hab/km²")
```

**Beneficios de este cambio:**

1. **Reutilización**: `calcular_densidad()` puede usarse en otras partes del programa
2. **Single Responsibility**: `mostrar_resumen()` solo muestra, no calcula
3. **Testabilidad**: Puedo testear el cálculo de densidad aisladamente
4. **Flexibilidad**: Si cambio la fórmula, solo modifico un lugar

**Posible uso adicional:**
```python
# En analizar_demografia() también podría usar:
def analizar_demografia(poblacion, superficie, continente):
    densidad = calcular_densidad(poblacion, superficie)

    if densidad > 100:
        print("Alta densidad poblacional")
    elif densidad > 50:
        print("Densidad media")
    else:
        print("Baja densidad")
```

**Justificación de Evaluación:**
Evalúa:
- Capacidad de crear funciones nuevas
- Comprensión de refactorización
- Integración de código en estructura existente

---

## Resumen de Preguntas por Categoría

| # | Categoría | Pregunta | Dificultad |
|---|-----------|----------|------------|
| 1 | Funciones | Anatomía de una función | Alta |
| 2 | Funciones | Retorna vs No retorna | Media-Alta |
| 3 | Funciones | Patrón `if __name__` | Alta |
| 4 | Parámetros | Parámetros vs Argumentos | Media |
| 5 | Parámetros | Por qué sin parámetros | Media-Alta |
| 6 | Parámetros | Paso por valor vs referencia | Alta |
| 7 | Retorno | Tupla y desempaquetado | Media-Alta |
| 8 | Retorno | Por qué retornar tupla | Media |
| 9 | Excepciones | Flujo try-except | Alta |
| 10 | Excepciones | `except ValueError` vs `except` | Media-Alta |
| 11 | Excepciones | Ubicación try dentro de while | Alta |
| 12 | main() | Por qué usar main() | Media |
| 13 | Flujo | Flujo de datos | Alta |
| 14 | Variables | Locales vs de main() | Alta |
| 15 | Verificación | is None vs == None | Media-Alta |
| 16 | Verificación | Return temprano | Media |
| 17 | Comparación | Diferencias Doc 1 vs Doc 2 | Media |
| 18 | Comparación | Trade-offs de la refactorización | Alta |
| 19 | En Vivo | Agregar validación de tasa | Media-Alta |
| 20 | En Vivo | Crear función calcular_densidad | Alta |

---

## Guía de Evaluación de Respuestas

### Respuesta Excelente (100%)
- Responde correctamente todos los puntos
- Justifica con ejemplos de código
- Demuestra comprensión profunda de funciones y excepciones
- Menciona alternativas y trade-offs
- Usa terminología técnica correcta (parámetro, argumento, return, excepción)

### Respuesta Muy Buena (80%)
- Responde correctamente la mayoría de puntos
- Justifica adecuadamente
- Demuestra buena comprensión de la modularización
- Puede omitir algunos detalles menores

### Respuesta Buena (60%)
- Responde los puntos principales
- Justificación básica pero correcta
- Comprensión adecuada del concepto central
- Puede tener imprecisiones menores en terminología

### Respuesta Insuficiente (<60%)
- No responde o responde incorrectamente
- No puede justificar por qué usó funciones
- No entiende el flujo parámetro → función → return
- Confunde conceptos básicos (parámetro vs variable)
- No puede hacer modificaciones en vivo
- **Posible indicador de fraude académico**

---

**Documento para uso exclusivo del docente**

*Cátedra de Programación 1 - Año 2026*