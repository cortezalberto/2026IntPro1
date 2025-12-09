# Rúbrica de Evaluación n8n - Documento 3 (TPI Final)

## Trabajo Práctico Integrador Final - Listas Paralelas, Diccionarios y CSV

---

## Información del Workflow

| Campo | Valor |
|-------|-------|
| **Materia** | Programación 1 |
| **Documento** | Documento 3 - TPI Final |
| **Sistema** | n8n (Herramienta de Evaluación Automatizada) |
| **Puntaje Total** | 100 puntos |
| **Nota de Aprobación** | 60 puntos mínimo |

---

## Descripción del Workflow n8n

Este workflow automatiza la corrección del Documento 3 (TPI Final), verificando:
- Uso correcto de listas paralelas sincronizadas
- Manejo de archivos CSV
- Diccionario como acumulador
- Algoritmo de ordenamiento burbuja con intercambio sincronizado
- Funciones, búsquedas, filtros y estadísticas

---

## Nodos del Workflow

### 1. NODO TRIGGER: Recepción de Archivo

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Webhook / Form Trigger |
| **Nombre** | `Recibir_Entrega_TPI` |
| **Método** | POST |
| **Campos** | `archivo_py`, `archivo_csv`, `legajo`, `nombre_alumno` |

```json
{
  "webhook_path": "/evaluacion/tpi",
  "response_mode": "onReceived",
  "options": {
    "rawBody": true
  }
}
```

---

### 2. NODO: Validación Inicial

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code (JavaScript/Python) |
| **Nombre** | `Validar_Archivos` |
| **Función** | Verificar archivos .py y .csv |

**Código del nodo:**
```javascript
const archivoPy = $input.first().json.archivo_py;
const archivoCsv = $input.first().json.archivo_csv;
const nombre = $input.first().json.nombre_alumno;
const legajo = $input.first().json.legajo;

let resultado = {
  valido: true,
  errores: [],
  alumno: nombre,
  legajo: legajo
};

if (!archivoPy || !archivoPy.endsWith('.py')) {
  resultado.valido = false;
  resultado.errores.push("Falta archivo Python (.py)");
}

if (!archivoCsv || !archivoCsv.endsWith('.csv')) {
  resultado.valido = false;
  resultado.errores.push("Falta archivo CSV (.csv)");
}

return resultado;
```

---

### 3. NODO: Análisis de Listas Paralelas (25 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_Listas_Paralelas` |
| **Peso** | 25% = 25 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| LP-01 | Lista `nombres = []` declarada | 4.0 | `nombres\s*=\s*\[\s*\]` |
| LP-02 | Lista `poblaciones = []` declarada | 4.0 | `poblaciones\s*=\s*\[\s*\]` |
| LP-03 | Lista `superficies = []` declarada | 4.0 | `superficies\s*=\s*\[\s*\]` |
| LP-04 | Lista `continentes = []` declarada | 4.0 | `continentes\s*=\s*\[\s*\]` |
| LP-05 | Uso de `append()` en todas las listas | 5.0 | 4 append consecutivos |
| LP-06 | Recorrido con índice común | 4.0 | `for i in range(len(` |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let puntaje = 0;
let detalles = [];

// LP-01: nombres = []
if (/nombres\s*=\s*\[\s*\]/.test(codigo)) {
  puntaje += 4;
  detalles.push("✓ LP-01: Lista nombres = [] declarada (+4)");
} else {
  detalles.push("✗ LP-01: Falta lista nombres = [] (0)");
}

// LP-02: poblaciones = []
if (/poblaciones\s*=\s*\[\s*\]/.test(codigo)) {
  puntaje += 4;
  detalles.push("✓ LP-02: Lista poblaciones = [] declarada (+4)");
} else {
  detalles.push("✗ LP-02: Falta lista poblaciones = [] (0)");
}

// LP-03: superficies = []
if (/superficies\s*=\s*\[\s*\]/.test(codigo)) {
  puntaje += 4;
  detalles.push("✓ LP-03: Lista superficies = [] declarada (+4)");
} else {
  detalles.push("✗ LP-03: Falta lista superficies = [] (0)");
}

// LP-04: continentes = []
if (/continentes\s*=\s*\[\s*\]/.test(codigo)) {
  puntaje += 4;
  detalles.push("✓ LP-04: Lista continentes = [] declarada (+4)");
} else {
  detalles.push("✗ LP-04: Falta lista continentes = [] (0)");
}

// LP-05: Uso de append() sincronizado
// Buscar 4 append consecutivos (nombres, poblaciones, superficies, continentes)
const appendPattern = /nombres\.append\s*\([^)]+\)[\s\S]{0,100}poblaciones\.append\s*\([^)]+\)[\s\S]{0,100}superficies\.append\s*\([^)]+\)[\s\S]{0,100}continentes\.append\s*\([^)]+\)/;

if (appendPattern.test(codigo)) {
  puntaje += 5;
  detalles.push("✓ LP-05: Append sincronizado en las 4 listas (+5)");
} else {
  // Verificar al menos que use append en cada lista
  const appendNombres = /nombres\.append/.test(codigo);
  const appendPoblaciones = /poblaciones\.append/.test(codigo);
  const appendSuperficies = /superficies\.append/.test(codigo);
  const appendContinentes = /continentes\.append/.test(codigo);

  const appendCount = [appendNombres, appendPoblaciones, appendSuperficies, appendContinentes].filter(x => x).length;

  if (appendCount === 4) {
    puntaje += 3;
    detalles.push("~ LP-05: Append en las 4 listas pero no sincronizado (+3)");
  } else if (appendCount >= 2) {
    puntaje += 1.5;
    detalles.push(`~ LP-05: Append parcial (${appendCount}/4 listas) (+1.5)`);
  } else {
    detalles.push("✗ LP-05: No usa append sincronizado (0)");
  }
}

// LP-06: Recorrido con índice común
if (/for\s+\w+\s+in\s+range\s*\(\s*len\s*\(\s*nombres\s*\)\s*\)/.test(codigo)) {
  puntaje += 4;
  detalles.push("✓ LP-06: Recorrido con for i in range(len(nombres)) (+4)");
} else if (/for\s+\w+\s+in\s+range\s*\(\s*len\s*\(/.test(codigo)) {
  puntaje += 2;
  detalles.push("~ LP-06: Recorrido con range(len()) presente (+2)");
} else {
  detalles.push("✗ LP-06: Falta recorrido con índice común (0)");
}

return {
  seccion: "Listas Paralelas",
  puntaje_maximo: 25,
  puntaje_obtenido: puntaje,
  detalles: detalles
};
```

---

### 4. NODO: Análisis de CSV (15 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_CSV` |
| **Peso** | 15% = 15 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| CSV-01 | Uso de `with open(..., encoding="utf-8")` | 3.0 | `with\s+open\s*\([^)]*encoding` |
| CSV-02 | Saltar encabezado con `readline()` | 2.0 | `\.readline\s*\(\s*\)` |
| CSV-03 | Lectura con `for linea in archivo:` | 2.0 | `for\s+\w+\s+in\s+archivo` |
| CSV-04 | Uso de `strip()` | 2.0 | `\.strip\s*\(\s*\)` |
| CSV-05 | Uso de `split(",")` | 2.0 | `\.split\s*\(\s*["'],["']\s*\)` |
| CSV-06 | Conversión con `int()` | 2.0 | `int\s*\(` en contexto de campos |
| CSV-07 | Captura de `FileNotFoundError` | 1.0 | `except\s+FileNotFoundError` |
| CSV-08 | Captura de `ValueError`/`IndexError` | 1.0 | `except\s+(ValueError|IndexError)` |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let puntaje = 0;
let detalles = [];

// CSV-01: with open(..., encoding)
if (/with\s+open\s*\([^)]*encoding\s*=\s*["']utf-8["']/.test(codigo)) {
  puntaje += 3;
  detalles.push("✓ CSV-01: with open() con encoding='utf-8' (+3)");
} else if (/with\s+open\s*\(/.test(codigo)) {
  puntaje += 1.5;
  detalles.push("~ CSV-01: with open() sin encoding explícito (+1.5)");
} else {
  detalles.push("✗ CSV-01: No usa with open() (0)");
}

// CSV-02: readline() para saltar encabezado
if (/\.readline\s*\(\s*\)/.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ CSV-02: Usa readline() para saltar encabezado (+2)");
} else {
  detalles.push("✗ CSV-02: No salta encabezado con readline() (0)");
}

// CSV-03: for linea in archivo
if (/for\s+\w+\s+in\s+archivo/.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ CSV-03: Lectura con for línea in archivo (+2)");
} else {
  detalles.push("✗ CSV-03: Falta lectura línea por línea (0)");
}

// CSV-04: strip()
if (/\.strip\s*\(\s*\)/.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ CSV-04: Uso de strip() (+2)");
} else {
  detalles.push("✗ CSV-04: No usa strip() (0)");
}

// CSV-05: split(",")
if (/\.split\s*\(\s*["'],["']\s*\)/.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ CSV-05: Uso de split(',') (+2)");
} else {
  detalles.push("✗ CSV-05: No usa split(',') (0)");
}

// CSV-06: int() para conversión
if (/int\s*\(\s*campos?\s*\[/.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ CSV-06: Conversión con int() (+2)");
} else if (/int\s*\(/.test(codigo)) {
  puntaje += 1;
  detalles.push("~ CSV-06: Usa int() pero no en campos CSV (+1)");
} else {
  detalles.push("✗ CSV-06: No convierte campos a int (0)");
}

// CSV-07: FileNotFoundError
if (/except\s+FileNotFoundError/.test(codigo)) {
  puntaje += 1;
  detalles.push("✓ CSV-07: Captura FileNotFoundError (+1)");
} else {
  detalles.push("✗ CSV-07: No captura FileNotFoundError (0)");
}

// CSV-08: ValueError o IndexError
if (/except\s+\(?\s*ValueError|except\s+\(?\s*IndexError/.test(codigo)) {
  puntaje += 1;
  detalles.push("✓ CSV-08: Captura ValueError/IndexError (+1)");
} else {
  detalles.push("✗ CSV-08: No captura errores de línea (0)");
}

return {
  seccion: "Manejo de CSV",
  puntaje_maximo: 15,
  puntaje_obtenido: puntaje,
  detalles: detalles
};
```

---

### 5. NODO: Análisis de Diccionario Acumulador (10 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_Diccionario` |
| **Peso** | 10% = 10 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| DICT-01 | Diccionario vacío `conteo = {}` | 2.0 | `\w+\s*=\s*\{\s*\}` |
| DICT-02 | Verificación con `if clave in dict:` | 3.0 | `if\s+\w+\s+in\s+\w+\s*:` |
| DICT-03 | Incremento si existe | 2.0 | `\[.*\]\s*=\s*\w+\[.*\]\s*\+\s*1` |
| DICT-04 | Inicialización si no existe | 2.0 | `\[.*\]\s*=\s*1` en else |
| DICT-05 | Recorrido con `for clave in dict:` | 1.0 | `for\s+\w+\s+in\s+conteo` |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let puntaje = 0;
let detalles = [];

// DICT-01: Diccionario vacío
if (/conteo\s*=\s*\{\s*\}/.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ DICT-01: Diccionario vacío conteo = {} (+2)");
} else if (/\w+\s*=\s*\{\s*\}/.test(codigo)) {
  puntaje += 1.5;
  detalles.push("~ DICT-01: Diccionario vacío con otro nombre (+1.5)");
} else {
  detalles.push("✗ DICT-01: No crea diccionario vacío (0)");
}

// DICT-02: Verificación con in
if (/if\s+\w+\s+in\s+conteo\s*:/.test(codigo)) {
  puntaje += 3;
  detalles.push("✓ DICT-02: Verificación con 'if clave in conteo:' (+3)");
} else if (/if\s+\w+\s+in\s+\w+\s*:/.test(codigo)) {
  puntaje += 2;
  detalles.push("~ DICT-02: Verificación con 'in' presente (+2)");
} else {
  detalles.push("✗ DICT-02: No verifica con 'in' (0)");
}

// DICT-03: Incremento
if (/\[\w+\]\s*=\s*\w+\[\w+\]\s*\+\s*1/.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ DICT-03: Incremento conteo[x] = conteo[x] + 1 (+2)");
} else if (/\[\w+\]\s*\+=\s*1/.test(codigo)) {
  puntaje += 1;
  detalles.push("~ DICT-03: Incremento con += (+1)");
} else {
  detalles.push("✗ DICT-03: No incrementa correctamente (0)");
}

// DICT-04: Inicialización en else
if (/else\s*:[\s\S]{0,50}\[\w+\]\s*=\s*1/.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ DICT-04: Inicialización en else: conteo[x] = 1 (+2)");
} else if (/\[\w+\]\s*=\s*1/.test(codigo)) {
  puntaje += 1;
  detalles.push("~ DICT-04: Inicialización en 1 presente (+1)");
} else {
  detalles.push("✗ DICT-04: No inicializa en 1 (0)");
}

// DICT-05: Recorrido
if (/for\s+\w+\s+in\s+conteo\s*:/.test(codigo)) {
  puntaje += 1;
  detalles.push("✓ DICT-05: Recorrido for clave in conteo (+1)");
} else if (/for\s+\w+\s+in\s+\w+\s*:/.test(codigo)) {
  puntaje += 0.5;
  detalles.push("~ DICT-05: Recorrido de diccionario presente (+0.5)");
} else {
  detalles.push("✗ DICT-05: No recorre diccionario (0)");
}

return {
  seccion: "Diccionario Acumulador",
  puntaje_maximo: 10,
  puntaje_obtenido: puntaje,
  detalles: detalles
};
```

---

### 6. NODO: Análisis de Ordenamiento Burbuja (15 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_Burbuja` |
| **Peso** | 15% = 15 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| SORT-01 | Dos bucles `for` anidados | 3.0 | `for.*:[\s\S]*for.*:` |
| SORT-02 | Comparación de adyacentes | 2.0 | `\[j\].*\[j\s*\+\s*1\]` |
| SORT-03 | Variable auxiliar para intercambio | 2.0 | `aux\s*=` |
| SORT-04 | Intercambio en `nombres` | 2.0 | `nombres\[j\].*nombres\[j\s*\+\s*1\]` |
| SORT-05 | Intercambio en `poblaciones` | 2.0 | `poblaciones\[j\].*poblaciones\[j\s*\+\s*1\]` |
| SORT-06 | Intercambio en `superficies` | 2.0 | `superficies\[j\].*superficies\[j\s*\+\s*1\]` |
| SORT-07 | Intercambio en `continentes` | 2.0 | `continentes\[j\].*continentes\[j\s*\+\s*1\]` |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let puntaje = 0;
let detalles = [];
let intercambiosSincronizados = 0;

// SORT-01: Dos bucles for anidados
if (/for\s+\w+\s+in\s+range\s*\([^)]+\)\s*:[\s\S]*?for\s+\w+\s+in\s+range\s*\([^)]+\)\s*:/m.test(codigo)) {
  puntaje += 3;
  detalles.push("✓ SORT-01: Dos bucles for anidados (+3)");
} else {
  detalles.push("✗ SORT-01: Faltan bucles for anidados (0)");
}

// SORT-02: Comparación de adyacentes
if (/\[\s*j\s*\].*[<>].*\[\s*j\s*\+\s*1\s*\]/.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ SORT-02: Comparación de elementos adyacentes (+2)");
} else {
  detalles.push("✗ SORT-02: Falta comparación de adyacentes (0)");
}

// SORT-03: Variable auxiliar
if (/aux\s*=\s*\w+\s*\[\s*j\s*\]/.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ SORT-03: Variable auxiliar para intercambio (+2)");
} else {
  detalles.push("✗ SORT-03: Falta variable auxiliar (0)");
}

// SORT-04: Intercambio en nombres
if (/nombres\s*\[\s*j\s*\]\s*=\s*nombres\s*\[\s*j\s*\+\s*1\s*\][\s\S]{0,100}nombres\s*\[\s*j\s*\+\s*1\s*\]\s*=\s*aux/.test(codigo)) {
  puntaje += 2;
  intercambiosSincronizados++;
  detalles.push("✓ SORT-04: Intercambio en lista nombres (+2)");
} else {
  detalles.push("✗ SORT-04: Falta intercambio en nombres (0)");
}

// SORT-05: Intercambio en poblaciones
if (/poblaciones\s*\[\s*j\s*\]\s*=\s*poblaciones\s*\[\s*j\s*\+\s*1\s*\][\s\S]{0,100}poblaciones\s*\[\s*j\s*\+\s*1\s*\]\s*=\s*aux/.test(codigo)) {
  puntaje += 2;
  intercambiosSincronizados++;
  detalles.push("✓ SORT-05: Intercambio en lista poblaciones (+2)");
} else {
  detalles.push("✗ SORT-05: Falta intercambio en poblaciones (0)");
}

// SORT-06: Intercambio en superficies
if (/superficies\s*\[\s*j\s*\]\s*=\s*superficies\s*\[\s*j\s*\+\s*1\s*\][\s\S]{0,100}superficies\s*\[\s*j\s*\+\s*1\s*\]\s*=\s*aux/.test(codigo)) {
  puntaje += 2;
  intercambiosSincronizados++;
  detalles.push("✓ SORT-06: Intercambio en lista superficies (+2)");
} else {
  detalles.push("✗ SORT-06: Falta intercambio en superficies (0)");
}

// SORT-07: Intercambio en continentes
if (/continentes\s*\[\s*j\s*\]\s*=\s*continentes\s*\[\s*j\s*\+\s*1\s*\][\s\S]{0,100}continentes\s*\[\s*j\s*\+\s*1\s*\]\s*=\s*aux/.test(codigo)) {
  puntaje += 2;
  intercambiosSincronizados++;
  detalles.push("✓ SORT-07: Intercambio en lista continentes (+2)");
} else {
  detalles.push("✗ SORT-07: Falta intercambio en continentes (0)");
}

// Advertencia crítica si no sincroniza
if (intercambiosSincronizados < 4 && intercambiosSincronizados > 0) {
  detalles.push("⚠️ ADVERTENCIA CRÍTICA: Intercambio NO sincronizado en todas las listas");
  detalles.push("   Esto causa CORRUPCIÓN DE DATOS - Los datos quedarán desincronizados");
}

return {
  seccion: "Ordenamiento Burbuja",
  puntaje_maximo: 15,
  puntaje_obtenido: puntaje,
  detalles: detalles,
  intercambios_sincronizados: intercambiosSincronizados,
  sincronizacion_correcta: intercambiosSincronizados === 4
};
```

---

### 7. NODO: Análisis de Búsquedas y Filtros (15 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_Busquedas_Filtros` |
| **Peso** | 15% = 15 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| BF-01 | Búsqueda de máximo con for | 3.0 | `indice_mayor` o similar |
| BF-02 | Búsqueda de mínimo con for | 3.0 | `indice_menor` o similar |
| BF-03 | Promedio con suma y división | 3.0 | `suma.*\/.*len` |
| BF-04 | Filtro por continente | 2.0 | `.lower()` y comparación |
| BF-05 | Filtro por rango de población | 2.0 | `minimo <= ... <= maximo` |
| BF-06 | Búsqueda por nombre (parcial) | 2.0 | `in` con `.lower()` |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let puntaje = 0;
let detalles = [];

// BF-01: Búsqueda de máximo
if (/indice_mayor|indice_max|idx_mayor/i.test(codigo) && /poblaciones\s*\[\s*\w+\s*\]\s*>\s*poblaciones/.test(codigo)) {
  puntaje += 3;
  detalles.push("✓ BF-01: Búsqueda de máximo con for (+3)");
} else if (/max|mayor/.test(codigo) && /for/.test(codigo)) {
  puntaje += 1.5;
  detalles.push("~ BF-01: Búsqueda de máximo presente (+1.5)");
} else {
  detalles.push("✗ BF-01: Falta búsqueda de máximo (0)");
}

// BF-02: Búsqueda de mínimo
if (/indice_menor|indice_min|idx_menor/i.test(codigo) && /poblaciones\s*\[\s*\w+\s*\]\s*<\s*poblaciones/.test(codigo)) {
  puntaje += 3;
  detalles.push("✓ BF-02: Búsqueda de mínimo con for (+3)");
} else if (/min|menor/.test(codigo) && /for/.test(codigo)) {
  puntaje += 1.5;
  detalles.push("~ BF-02: Búsqueda de mínimo presente (+1.5)");
} else {
  detalles.push("✗ BF-02: Falta búsqueda de mínimo (0)");
}

// BF-03: Promedio con suma y división
if (/suma\s*=\s*suma\s*\+|suma\s*\+=/.test(codigo) && /\/\s*len\s*\(/.test(codigo)) {
  puntaje += 3;
  detalles.push("✓ BF-03: Cálculo de promedio con suma/len (+3)");
} else if (/promedio|average/i.test(codigo)) {
  puntaje += 1.5;
  detalles.push("~ BF-03: Cálculo de promedio presente (+1.5)");
} else {
  detalles.push("✗ BF-03: Falta cálculo de promedio (0)");
}

// BF-04: Filtro por continente
if (/\.lower\s*\(\s*\)\s*==|==\s*.*\.lower\s*\(\s*\)/.test(codigo) && /continente/i.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ BF-04: Filtro por continente con .lower() (+2)");
} else if (/continente/i.test(codigo) && /if/.test(codigo)) {
  puntaje += 1;
  detalles.push("~ BF-04: Filtro por continente sin .lower() (+1)");
} else {
  detalles.push("✗ BF-04: Falta filtro por continente (0)");
}

// BF-05: Filtro por rango
if (/minimo\s*<=|>=\s*minimo|<=\s*maximo|maximo\s*>=/.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ BF-05: Filtro por rango de población (+2)");
} else {
  detalles.push("✗ BF-05: Falta filtro por rango (0)");
}

// BF-06: Búsqueda parcial
if (/\.lower\s*\(\s*\)\s*in|in\s*.*\.lower\s*\(\s*\)/.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ BF-06: Búsqueda parcial case-insensitive (+2)");
} else if (/in\s+\w+/.test(codigo)) {
  puntaje += 1;
  detalles.push("~ BF-06: Búsqueda parcial sin .lower() (+1)");
} else {
  detalles.push("✗ BF-06: Falta búsqueda parcial (0)");
}

return {
  seccion: "Búsquedas y Filtros",
  puntaje_maximo: 15,
  puntaje_obtenido: puntaje,
  detalles: detalles
};
```

---

### 8. NODO: Análisis de Funciones (10 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_Funciones` |
| **Peso** | 10% = 10 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| FUNC-01 | Función `cargar_csv()` | 1.5 | `def\s+cargar_csv` |
| FUNC-02 | Función `agregar_pais()` | 1.5 | `def\s+agregar_pais` |
| FUNC-03 | Funciones de ordenamiento | 1.5 | `def\s+ordenar_` |
| FUNC-04 | Funciones de filtrado | 1.5 | `def\s+filtrar_` |
| FUNC-05 | Función `mostrar_estadisticas()` | 1.0 | `def\s+mostrar_estadisticas` |
| FUNC-06 | Función `contar_paises_por_continente()` | 1.0 | `def\s+contar_paises` |
| FUNC-07 | Función `main()` con match-case | 1.0 | `def\s+main` + match |
| FUNC-08 | `if __name__ == "__main__"` | 1.0 | Patrón completo |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let puntaje = 0;
let detalles = [];

// FUNC-01: cargar_csv
if (/def\s+cargar_csv\s*\(/.test(codigo)) {
  puntaje += 1.5;
  detalles.push("✓ FUNC-01: Función cargar_csv() (+1.5)");
} else {
  detalles.push("✗ FUNC-01: Falta función cargar_csv() (0)");
}

// FUNC-02: agregar_pais
if (/def\s+agregar_pais\s*\(/.test(codigo)) {
  puntaje += 1.5;
  detalles.push("✓ FUNC-02: Función agregar_pais() (+1.5)");
} else {
  detalles.push("✗ FUNC-02: Falta función agregar_pais() (0)");
}

// FUNC-03: Funciones de ordenamiento
const ordenamientos = (codigo.match(/def\s+ordenar_\w+\s*\(/g) || []).length;
if (ordenamientos >= 2) {
  puntaje += 1.5;
  detalles.push(`✓ FUNC-03: Funciones de ordenamiento (${ordenamientos}) (+1.5)`);
} else if (ordenamientos >= 1) {
  puntaje += 0.75;
  detalles.push(`~ FUNC-03: Una función de ordenamiento (+0.75)`);
} else {
  detalles.push("✗ FUNC-03: Faltan funciones de ordenamiento (0)");
}

// FUNC-04: Funciones de filtrado
const filtrados = (codigo.match(/def\s+filtrar_\w+\s*\(/g) || []).length;
if (filtrados >= 2) {
  puntaje += 1.5;
  detalles.push(`✓ FUNC-04: Funciones de filtrado (${filtrados}) (+1.5)`);
} else if (filtrados >= 1) {
  puntaje += 0.75;
  detalles.push(`~ FUNC-04: Una función de filtrado (+0.75)`);
} else {
  detalles.push("✗ FUNC-04: Faltan funciones de filtrado (0)");
}

// FUNC-05: mostrar_estadisticas
if (/def\s+mostrar_estadisticas\s*\(/.test(codigo)) {
  puntaje += 1;
  detalles.push("✓ FUNC-05: Función mostrar_estadisticas() (+1)");
} else {
  detalles.push("✗ FUNC-05: Falta función mostrar_estadisticas() (0)");
}

// FUNC-06: contar_paises_por_continente
if (/def\s+contar_paises\w*\s*\(/.test(codigo)) {
  puntaje += 1;
  detalles.push("✓ FUNC-06: Función contar_paises_por_continente() (+1)");
} else {
  detalles.push("✗ FUNC-06: Falta función de conteo (+0)");
}

// FUNC-07: main() con match
if (/def\s+main\s*\(/.test(codigo) && /match\s+\w+\s*:/.test(codigo)) {
  puntaje += 1;
  detalles.push("✓ FUNC-07: Función main() con match-case (+1)");
} else if (/def\s+main\s*\(/.test(codigo)) {
  puntaje += 0.5;
  detalles.push("~ FUNC-07: Función main() sin match-case (+0.5)");
} else {
  detalles.push("✗ FUNC-07: Falta función main() (0)");
}

// FUNC-08: if __name__
if (/if\s+__name__\s*==\s*["']__main__["']\s*:\s*\n\s*main\s*\(\s*\)/.test(codigo)) {
  puntaje += 1;
  detalles.push("✓ FUNC-08: Patrón if __name__ correcto (+1)");
} else if (/if\s+__name__\s*==\s*["']__main__["']/.test(codigo)) {
  puntaje += 0.5;
  detalles.push("~ FUNC-08: Patrón if __name__ incompleto (+0.5)");
} else {
  detalles.push("✗ FUNC-08: Falta patrón if __name__ (0)");
}

return {
  seccion: "Funciones",
  puntaje_maximo: 10,
  puntaje_obtenido: puntaje,
  detalles: detalles
};
```

---

### 9. NODO: Análisis de Excepciones (5 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_Excepciones_Doc3` |
| **Peso** | 5% = 5 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| EXC-01 | try/except en lectura CSV | 1.5 | try en función CSV |
| EXC-02 | try/except en entrada numérica | 1.5 | try en input |
| EXC-03 | FileNotFoundError capturado | 1.0 | `except FileNotFoundError` |
| EXC-04 | ValueError capturado | 1.0 | `except ValueError` |

---

### 10. NODO: Análisis de Documentación (5 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_Documentacion_Doc3` |
| **Peso** | 5% = 5 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| DOC-01 | Docstrings en funciones | 2.0 | `""".*"""` |
| DOC-02 | Comentarios en secciones críticas | 1.5 | `#.*CRÍTICO` o similar |
| DOC-03 | Indentación consistente | 1.0 | Sin mezcla tabs/espacios |
| DOC-04 | Encabezado del programa | 0.5 | Comentario inicial |

---

### 11. NODO: Detección de Prohibidos

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Detectar_Prohibidos` |
| **Función** | Aplicar penalizaciones |

**Elementos prohibidos:**

| Elemento | Regex | Penalización |
|----------|-------|--------------|
| Clases | `class\s+\w+` | -15 pts |
| Lambda | `lambda\s+` | -10 pts |
| List comprehension | `\[\s*\w+\s+for\s+` | -5 pts |
| sorted() con key | `sorted\s*\([^)]*key\s*=` | -10 pts |
| max()/min() con key | `(max|min)\s*\([^)]*key\s*=` | -5 pts |
| Librerías externas | `import\s+(?!math)` | -10 pts |
| Lista de diccionarios | `\[\s*\{` | -25 pts |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let penalizaciones = [];
let totalPenalizacion = 0;

// Clases
if (/class\s+\w+\s*[:(]/.test(codigo)) {
  penalizaciones.push("⚠ Uso de clases (prohibido): -15 pts");
  totalPenalizacion += 15;
}

// Lambda
if (/lambda\s+/.test(codigo)) {
  penalizaciones.push("⚠ Uso de lambda (prohibido): -10 pts");
  totalPenalizacion += 10;
}

// List comprehension
if (/\[\s*\w+.*\s+for\s+\w+\s+in\s+/.test(codigo)) {
  penalizaciones.push("⚠ Uso de list comprehension (prohibido): -5 pts");
  totalPenalizacion += 5;
}

// sorted() con key
if (/sorted\s*\([^)]*key\s*=/.test(codigo)) {
  penalizaciones.push("⚠ Uso de sorted() con key (prohibido): -10 pts");
  totalPenalizacion += 10;
}

// max()/min() con key
if (/(max|min)\s*\([^)]*key\s*=/.test(codigo)) {
  penalizaciones.push("⚠ Uso de max()/min() con key (prohibido): -5 pts");
  totalPenalizacion += 5;
}

// Imports no permitidos
const imports = codigo.match(/import\s+\w+/g) || [];
const importsProhibidos = imports.filter(i => !/import\s+math/.test(i));
if (importsProhibidos.length > 0) {
  penalizaciones.push(`⚠ Import de librería no permitida: -10 pts`);
  totalPenalizacion += 10;
}

// Lista de diccionarios (NO usar listas paralelas)
if (/\[\s*\{[^}]+\}/.test(codigo)) {
  penalizaciones.push("⚠ USO DE LISTA DE DICCIONARIOS en lugar de listas paralelas (NO CUMPLE OBJETIVO): -25 pts");
  totalPenalizacion += 25;
}

return {
  penalizaciones: penalizaciones,
  total_penalizacion: totalPenalizacion
};
```

---

### 12. NODO: Cálculo Final

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Calcular_Nota_Final` |
| **Función** | Sumar puntajes y aplicar penalizaciones |

**Código del nodo:**
```javascript
const listasParalelas = $('Evaluar_Listas_Paralelas').first().json;
const csv = $('Evaluar_CSV').first().json;
const diccionario = $('Evaluar_Diccionario').first().json;
const burbuja = $('Evaluar_Burbuja').first().json;
const busquedasFiltros = $('Evaluar_Busquedas_Filtros').first().json;
const funciones = $('Evaluar_Funciones').first().json;
const excepciones = $('Evaluar_Excepciones_Doc3').first().json;
const documentacion = $('Evaluar_Documentacion_Doc3').first().json;
const prohibidos = $('Detectar_Prohibidos').first().json;
const info = $('Validar_Archivos').first().json;

// Sumar puntajes
let puntajeTotal =
  listasParalelas.puntaje_obtenido +
  csv.puntaje_obtenido +
  diccionario.puntaje_obtenido +
  burbuja.puntaje_obtenido +
  busquedasFiltros.puntaje_obtenido +
  funciones.puntaje_obtenido +
  excepciones.puntaje_obtenido +
  documentacion.puntaje_obtenido;

// Aplicar penalizaciones
let puntajeFinal = puntajeTotal - prohibidos.total_penalizacion;
if (puntajeFinal < 0) puntajeFinal = 0;

// Determinar nota
let nota;
if (puntajeFinal >= 95) nota = 10;
else if (puntajeFinal >= 85) nota = 9;
else if (puntajeFinal >= 75) nota = 8;
else if (puntajeFinal >= 65) nota = 7;
else if (puntajeFinal >= 60) nota = 6;
else if (puntajeFinal >= 50) nota = 5;
else if (puntajeFinal >= 40) nota = 4;
else if (puntajeFinal >= 30) nota = 3;
else if (puntajeFinal >= 20) nota = 2;
else nota = 1;

let estado = puntajeFinal >= 60 ? "APROBADO" : "DESAPROBADO";

// Advertencias críticas
let advertenciasCriticas = [];
if (!burbuja.sincronizacion_correcta) {
  advertenciasCriticas.push("⚠️ CRÍTICO: Ordenamiento NO sincroniza las 4 listas - DATOS CORRUPTOS");
}

return {
  alumno: info.alumno,
  legajo: info.legajo,
  documento: "Documento 3 - TPI Final",
  fecha_evaluacion: new Date().toISOString(),

  resumen: {
    puntaje_bruto: puntajeTotal,
    penalizaciones: prohibidos.total_penalizacion,
    puntaje_final: puntajeFinal,
    nota: nota,
    estado: estado
  },

  detalle_secciones: {
    listas_paralelas: listasParalelas,
    manejo_csv: csv,
    diccionario_acumulador: diccionario,
    ordenamiento_burbuja: burbuja,
    busquedas_filtros: busquedasFiltros,
    funciones: funciones,
    excepciones: excepciones,
    documentacion: documentacion
  },

  penalizaciones_aplicadas: prohibidos.penalizaciones,
  advertencias_criticas: advertenciasCriticas,

  requiere_defensa_oral: true,
  mensaje: estado === "APROBADO"
    ? "Trabajo aprobado. Pendiente defensa oral obligatoria."
    : "Trabajo desaprobado. Debe corregir y volver a entregar."
};
```

---

## Diagrama del Workflow

```
┌─────────────────┐
│  Webhook/Form   │
│  Trigger        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Validar        │
│  Archivos       │
└────────┬────────┘
         │
    ┌────┴────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    ▼         ▼         ▼         ▼         ▼         ▼         ▼         ▼
┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐
│ LISTAS│ │ CSV   │ │ DICT  │ │BURBUJA│ │BÚS/FIL│ │ FUNC  │ │ EXC   │ │ DOC   │
│ 25pts │ │ 15pts │ │ 10pts │ │ 15pts │ │ 15pts │ │ 10pts │ │ 5pts  │ │ 5pts  │
└───┬───┘ └───┬───┘ └───┬───┘ └───┬───┘ └───┬───┘ └───┬───┘ └───┬───┘ └───┬───┘
    └─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘
                                      │
                                      ▼
                            ┌─────────────────┐
                            │  Detectar       │
                            │  Prohibidos     │
                            └────────┬────────┘
                                     │
                                     ▼
                            ┌─────────────────┐
                            │  Calcular       │
                            │  Nota Final     │
                            └────────┬────────┘
                                     │
                            ┌────────┴────────┐
                            ▼                 ▼
                   ┌─────────────┐   ┌─────────────┐
                   │  Generar    │   │  Enviar     │
                   │  Reporte    │   │  Email      │
                   └─────────────┘   └─────────────┘
```

---

## Resumen de Ponderación

| Sección | Peso | Puntos |
|---------|------|--------|
| Listas Paralelas Sincronizadas | 25% | 25 pts |
| Manejo de CSV | 15% | 15 pts |
| Diccionario Acumulador | 10% | 10 pts |
| Ordenamiento Burbuja | 15% | 15 pts |
| Búsquedas y Filtros | 15% | 15 pts |
| Funciones | 10% | 10 pts |
| Excepciones | 5% | 5 pts |
| Documentación | 5% | 5 pts |
| **TOTAL** | **100%** | **100 pts** |

---

## Verificación Crítica: Sincronización en Ordenamiento

El nodo `Evaluar_Burbuja` incluye una verificación especial para detectar si el estudiante intercambia en **TODAS** las listas paralelas:

```javascript
// Si no sincroniza todas las listas, marcar como advertencia crítica
if (intercambiosSincronizados < 4 && intercambiosSincronizados > 0) {
  // DATOS CORRUPTOS - El ordenamiento solo intercambia algunas listas
  advertenciasCriticas.push("SINCRONIZACIÓN INCORRECTA");
}
```

Esta es la verificación más importante del TPI ya que refleja la comprensión del concepto de **listas paralelas sincronizadas**.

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

## Configuración de Credenciales n8n

| Servicio | Credencial Requerida |
|----------|---------------------|
| Email | SMTP (Gmail, Outlook, etc.) |
| Storage | Google Drive / S3 (opcional) |
| Database | PostgreSQL / MySQL (para logs) |

---

**Cátedra de Programación 1 - Año 2026**

*Workflow de evaluación automatizada - Documento 3 (TPI Final)*