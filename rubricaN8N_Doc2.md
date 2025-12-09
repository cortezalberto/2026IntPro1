# Rúbrica de Evaluación n8n - Documento 2

## Trabajo Práctico Integrador - Refactorización con Funciones y Excepciones

---

## Información del Workflow

| Campo | Valor |
|-------|-------|
| **Materia** | Programación 1 |
| **Documento** | Documento 2 - Funciones y Excepciones |
| **Sistema** | n8n (Herramienta de Evaluación Automatizada) |
| **Puntaje Total** | 100 puntos |
| **Nota de Aprobación** | 60 puntos mínimo |

---

## Descripción del Workflow n8n

Este workflow automatiza la corrección del Documento 2, verificando:
- Modularización correcta con funciones
- Uso de try/except para manejo de excepciones
- Conservación de la lógica del Documento 1
- Estructura del programa con main()

---

## Nodos del Workflow

### 1. NODO TRIGGER: Recepción de Archivo

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Webhook / Form Trigger |
| **Nombre** | `Recibir_Entrega_Doc2` |
| **Método** | POST |
| **Campos** | `archivo_py`, `legajo`, `nombre_alumno` |

```json
{
  "webhook_path": "/evaluacion/doc2",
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
| **Nombre** | `Validar_Archivo` |
| **Función** | Verificar extensión .py y encoding UTF-8 |

**Código del nodo:**
```javascript
const archivo = $input.first().json.archivo_py;
const nombre = $input.first().json.nombre_alumno;
const legajo = $input.first().json.legajo;

let resultado = {
  valido: true,
  errores: [],
  puntaje_parcial: 0,
  alumno: nombre,
  legajo: legajo
};

if (!archivo || !archivo.endsWith('.py')) {
  resultado.valido = false;
  resultado.errores.push("El archivo debe tener extensión .py");
}

return resultado;
```

---

### 3. NODO: Análisis de Modularización (30 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_Modularizacion` |
| **Peso** | 30% = 30 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| MOD-01 | Función `mostrar_menu()` definida | 4.0 | `def\s+mostrar_menu\s*\(\s*\)` |
| MOD-02 | Función `leer_opcion_menu()` definida | 3.0 | `def\s+leer_opcion_menu\s*\(\s*\)` |
| MOD-03 | Función `cargar_datos_pais()` definida | 5.0 | `def\s+cargar_datos_pais\s*\(\s*\)` |
| MOD-04 | Función `mostrar_resumen()` con parámetros | 5.0 | `def\s+mostrar_resumen\s*\([^)]+\)` |
| MOD-05 | Función `analizar_demografia()` con parámetros | 5.0 | `def\s+analizar_demografia\s*\([^)]+\)` |
| MOD-06 | Función `simular_crecimiento()` con parámetros | 4.0 | `def\s+simular_crecimiento\s*\([^)]+\)` |
| MOD-07 | Función `main()` definida | 4.0 | `def\s+main\s*\(\s*\)` |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let puntaje = 0;
let detalles = [];

// MOD-01: mostrar_menu()
if (/def\s+mostrar_menu\s*\(\s*\)\s*:/.test(codigo)) {
  puntaje += 4;
  detalles.push("✓ MOD-01: Función mostrar_menu() definida (+4)");
} else {
  detalles.push("✗ MOD-01: Falta función mostrar_menu() (0)");
}

// MOD-02: leer_opcion_menu()
if (/def\s+leer_opcion_menu\s*\(\s*\)\s*:/.test(codigo)) {
  puntaje += 3;
  detalles.push("✓ MOD-02: Función leer_opcion_menu() definida (+3)");
} else {
  detalles.push("✗ MOD-02: Falta función leer_opcion_menu() (0)");
}

// MOD-03: cargar_datos_pais()
if (/def\s+cargar_datos_pais\s*\(\s*\)\s*:/.test(codigo)) {
  puntaje += 5;
  detalles.push("✓ MOD-03: Función cargar_datos_pais() definida (+5)");
} else {
  detalles.push("✗ MOD-03: Falta función cargar_datos_pais() (0)");
}

// MOD-04: mostrar_resumen() con parámetros
if (/def\s+mostrar_resumen\s*\([^)]+\)\s*:/.test(codigo)) {
  puntaje += 5;
  detalles.push("✓ MOD-04: Función mostrar_resumen() con parámetros (+5)");
} else if (/def\s+mostrar_resumen\s*\(\s*\)\s*:/.test(codigo)) {
  puntaje += 2;
  detalles.push("~ MOD-04: mostrar_resumen() sin parámetros (+2)");
} else {
  detalles.push("✗ MOD-04: Falta función mostrar_resumen() (0)");
}

// MOD-05: analizar_demografia() con parámetros
if (/def\s+analizar_demografia\s*\([^)]+\)\s*:/.test(codigo)) {
  puntaje += 5;
  detalles.push("✓ MOD-05: Función analizar_demografia() con parámetros (+5)");
} else if (/def\s+analizar_demografia\s*\(\s*\)\s*:/.test(codigo)) {
  puntaje += 2;
  detalles.push("~ MOD-05: analizar_demografia() sin parámetros (+2)");
} else {
  detalles.push("✗ MOD-05: Falta función analizar_demografia() (0)");
}

// MOD-06: simular_crecimiento() con parámetros
if (/def\s+simular_crecimiento\s*\([^)]+\)\s*:/.test(codigo)) {
  puntaje += 4;
  detalles.push("✓ MOD-06: Función simular_crecimiento() con parámetros (+4)");
} else if (/def\s+simular_crecimiento\s*\(\s*\)\s*:/.test(codigo)) {
  puntaje += 2;
  detalles.push("~ MOD-06: simular_crecimiento() sin parámetros (+2)");
} else {
  detalles.push("✗ MOD-06: Falta función simular_crecimiento() (0)");
}

// MOD-07: main()
if (/def\s+main\s*\(\s*\)\s*:/.test(codigo)) {
  puntaje += 4;
  detalles.push("✓ MOD-07: Función main() definida (+4)");
} else {
  detalles.push("✗ MOD-07: Falta función main() (0)");
}

return {
  seccion: "Modularización",
  puntaje_maximo: 30,
  puntaje_obtenido: puntaje,
  detalles: detalles
};
```

---

### 4. NODO: Análisis de Excepciones (20 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_Excepciones` |
| **Peso** | 20% = 20 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| EXC-01 | Uso de `try:` | 3.0 | `try\s*:` |
| EXC-02 | Uso de `except ValueError:` | 5.0 | `except\s+ValueError\s*:` |
| EXC-03 | Try/except en población | 4.0 | Contexto de población |
| EXC-04 | Try/except en superficie | 4.0 | Contexto de superficie |
| EXC-05 | Try/except en años (simulación) | 2.0 | Contexto de años |
| EXC-06 | Try/except en tasa (simulación) | 2.0 | Contexto de tasa |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let puntaje = 0;
let detalles = [];

// EXC-01: Uso de try
const countTry = (codigo.match(/try\s*:/g) || []).length;
if (countTry >= 4) {
  puntaje += 3;
  detalles.push(`✓ EXC-01: Uso de try (${countTry} bloques) (+3)`);
} else if (countTry >= 2) {
  puntaje += 2;
  detalles.push(`~ EXC-01: Uso parcial de try (${countTry} bloques) (+2)`);
} else if (countTry >= 1) {
  puntaje += 1;
  detalles.push(`~ EXC-01: Uso mínimo de try (${countTry} bloque) (+1)`);
} else {
  detalles.push("✗ EXC-01: No usa try (0)");
}

// EXC-02: except ValueError
const countExceptValue = (codigo.match(/except\s+ValueError\s*:/g) || []).length;
if (countExceptValue >= 4) {
  puntaje += 5;
  detalles.push(`✓ EXC-02: except ValueError (${countExceptValue} veces) (+5)`);
} else if (countExceptValue >= 2) {
  puntaje += 3;
  detalles.push(`~ EXC-02: except ValueError parcial (${countExceptValue} veces) (+3)`);
} else if (countExceptValue >= 1) {
  puntaje += 1.5;
  detalles.push(`~ EXC-02: except ValueError mínimo (+1.5)`);
} else {
  detalles.push("✗ EXC-02: No usa except ValueError (0)");
}

// EXC-03: Try/except en población
if (/try[\s\S]*?poblacion[\s\S]*?except\s+ValueError|poblacion[\s\S]*?try[\s\S]*?except\s+ValueError/m.test(codigo)) {
  puntaje += 4;
  detalles.push("✓ EXC-03: Try/except en lectura de población (+4)");
} else {
  detalles.push("✗ EXC-03: Falta try/except en población (0)");
}

// EXC-04: Try/except en superficie
if (/try[\s\S]*?superficie[\s\S]*?except\s+ValueError|superficie[\s\S]*?try[\s\S]*?except\s+ValueError/m.test(codigo)) {
  puntaje += 4;
  detalles.push("✓ EXC-04: Try/except en lectura de superficie (+4)");
} else {
  detalles.push("✗ EXC-04: Falta try/except en superficie (0)");
}

// EXC-05: Try/except en años
if (/try[\s\S]*?a[nñ][io]s?[\s\S]*?except|a[nñ][io]s?[\s\S]*?try[\s\S]*?except/im.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ EXC-05: Try/except en lectura de años (+2)");
} else {
  detalles.push("✗ EXC-05: Falta try/except en años (0)");
}

// EXC-06: Try/except en tasa
if (/try[\s\S]*?tasa[\s\S]*?except|tasa[\s\S]*?try[\s\S]*?except/im.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ EXC-06: Try/except en lectura de tasa (+2)");
} else {
  detalles.push("✗ EXC-06: Falta try/except en tasa (0)");
}

return {
  seccion: "Excepciones",
  puntaje_maximo: 20,
  puntaje_obtenido: puntaje,
  detalles: detalles
};
```

---

### 5. NODO: Análisis de Parámetros y Retornos (15 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_Parametros_Retornos` |
| **Peso** | 15% = 15 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| PAR-01 | cargar_datos_pais() retorna tupla | 4.0 | `return\s*\(` dentro de función |
| PAR-02 | mostrar_resumen() recibe 4 parámetros | 3.0 | Contar parámetros |
| PAR-03 | analizar_demografia() recibe 3 parámetros | 3.0 | Contar parámetros |
| PAR-04 | simular_crecimiento() recibe población | 2.0 | Al menos 1 parámetro |
| PAR-05 | leer_opcion_menu() retorna string | 1.5 | `return` presente |
| PAR-06 | No usa variables globales excesivas | 1.5 | Verificar `global` |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let puntaje = 0;
let detalles = [];

// PAR-01: cargar_datos_pais() retorna tupla
// Buscar la función y verificar que tenga return con tupla
const cargarMatch = codigo.match(/def\s+cargar_datos_pais[\s\S]*?(?=def\s+|$)/);
if (cargarMatch) {
  const funcionCargar = cargarMatch[0];
  if (/return\s*\(.*,.*,.*,.*\)/.test(funcionCargar)) {
    puntaje += 4;
    detalles.push("✓ PAR-01: cargar_datos_pais() retorna tupla de 4 elementos (+4)");
  } else if (/return\s*\(/.test(funcionCargar)) {
    puntaje += 2;
    detalles.push("~ PAR-01: cargar_datos_pais() retorna tupla incompleta (+2)");
  } else if (/return/.test(funcionCargar)) {
    puntaje += 1;
    detalles.push("~ PAR-01: cargar_datos_pais() tiene return (+1)");
  } else {
    detalles.push("✗ PAR-01: cargar_datos_pais() no retorna tupla (0)");
  }
} else {
  detalles.push("✗ PAR-01: Función cargar_datos_pais() no encontrada (0)");
}

// PAR-02: mostrar_resumen() recibe 4 parámetros
const resumenMatch = codigo.match(/def\s+mostrar_resumen\s*\(([^)]*)\)/);
if (resumenMatch) {
  const params = resumenMatch[1].split(',').filter(p => p.trim().length > 0);
  if (params.length >= 4) {
    puntaje += 3;
    detalles.push(`✓ PAR-02: mostrar_resumen() recibe ${params.length} parámetros (+3)`);
  } else if (params.length >= 2) {
    puntaje += 1.5;
    detalles.push(`~ PAR-02: mostrar_resumen() recibe ${params.length} parámetros (+1.5)`);
  } else {
    detalles.push("✗ PAR-02: mostrar_resumen() sin parámetros suficientes (0)");
  }
} else {
  detalles.push("✗ PAR-02: Función mostrar_resumen() no encontrada (0)");
}

// PAR-03: analizar_demografia() recibe 3 parámetros
const demografiaMatch = codigo.match(/def\s+analizar_demografia\s*\(([^)]*)\)/);
if (demografiaMatch) {
  const params = demografiaMatch[1].split(',').filter(p => p.trim().length > 0);
  if (params.length >= 3) {
    puntaje += 3;
    detalles.push(`✓ PAR-03: analizar_demografia() recibe ${params.length} parámetros (+3)`);
  } else if (params.length >= 1) {
    puntaje += 1.5;
    detalles.push(`~ PAR-03: analizar_demografia() recibe ${params.length} parámetros (+1.5)`);
  } else {
    detalles.push("✗ PAR-03: analizar_demografia() sin parámetros (0)");
  }
} else {
  detalles.push("✗ PAR-03: Función analizar_demografia() no encontrada (0)");
}

// PAR-04: simular_crecimiento() recibe población
const simularMatch = codigo.match(/def\s+simular_crecimiento\s*\(([^)]*)\)/);
if (simularMatch) {
  const params = simularMatch[1].split(',').filter(p => p.trim().length > 0);
  if (params.length >= 1) {
    puntaje += 2;
    detalles.push(`✓ PAR-04: simular_crecimiento() recibe parámetro (+2)`);
  } else {
    detalles.push("✗ PAR-04: simular_crecimiento() sin parámetros (0)");
  }
} else {
  detalles.push("✗ PAR-04: Función simular_crecimiento() no encontrada (0)");
}

// PAR-05: leer_opcion_menu() retorna
const leerMatch = codigo.match(/def\s+leer_opcion_menu[\s\S]*?(?=def\s+|$)/);
if (leerMatch) {
  if (/return/.test(leerMatch[0])) {
    puntaje += 1.5;
    detalles.push("✓ PAR-05: leer_opcion_menu() tiene return (+1.5)");
  } else {
    detalles.push("✗ PAR-05: leer_opcion_menu() no tiene return (0)");
  }
} else {
  detalles.push("✗ PAR-05: Función leer_opcion_menu() no encontrada (0)");
}

// PAR-06: Verificar uso excesivo de global
const globalCount = (codigo.match(/global\s+\w+/g) || []).length;
if (globalCount === 0) {
  puntaje += 1.5;
  detalles.push("✓ PAR-06: No usa variables globales (+1.5)");
} else if (globalCount <= 2) {
  puntaje += 0.75;
  detalles.push(`~ PAR-06: Uso moderado de global (${globalCount}) (+0.75)`);
} else {
  detalles.push(`✗ PAR-06: Uso excesivo de global (${globalCount}) (0)`);
}

return {
  seccion: "Parámetros y Retornos",
  puntaje_maximo: 15,
  puntaje_obtenido: puntaje,
  detalles: detalles
};
```

---

### 6. NODO: Conservación de Lógica Doc 1 (15 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_Logica_Doc1` |
| **Peso** | 15% = 15 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| LOG-01 | Condicional simple (población > 10M) | 2.5 | `if\s+poblacion\s*>` |
| LOG-02 | Condicional alternativa (superficie) | 2.5 | `if.*superficie.*else` |
| LOG-03 | Condicional múltiple (elif) | 3.0 | `if.*elif.*else` |
| LOG-04 | Condicionales anidadas (América) | 3.0 | if dentro de if |
| LOG-05 | Cálculo de densidad | 2.0 | `poblacion.*\/.*superficie` |
| LOG-06 | Simulación con for | 2.0 | `for.*in\s+range` |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let puntaje = 0;
let detalles = [];

// LOG-01: IF simple población > 10M
if (/if\s+poblacion\s*>\s*10000000/.test(codigo)) {
  puntaje += 2.5;
  detalles.push("✓ LOG-01: Condicional simple (población > 10M) (+2.5)");
} else if (/if\s+poblacion\s*>/.test(codigo)) {
  puntaje += 1;
  detalles.push("~ LOG-01: Condicional de población presente (+1)");
} else {
  detalles.push("✗ LOG-01: Falta condicional simple (0)");
}

// LOG-02: IF-ELSE superficie
if (/if\s+.*superficie.*:[\s\S]*?else:/m.test(codigo)) {
  puntaje += 2.5;
  detalles.push("✓ LOG-02: Condicional alternativa (superficie) (+2.5)");
} else {
  detalles.push("✗ LOG-02: Falta condicional alternativa (0)");
}

// LOG-03: IF-ELIF-ELSE
if (/if\s+.*:[\s\S]*?elif\s+.*:[\s\S]*?else:/m.test(codigo)) {
  puntaje += 3;
  detalles.push("✓ LOG-03: Condicional múltiple (elif) (+3)");
} else if (/elif/.test(codigo)) {
  puntaje += 1.5;
  detalles.push("~ LOG-03: Uso de elif presente (+1.5)");
} else {
  detalles.push("✗ LOG-03: Falta condicional múltiple (0)");
}

// LOG-04: Condicionales anidadas
const lines = codigo.split('\n');
let dentroIf = false;
let tieneAnidada = false;
let indentacionIf = 0;

for (let line of lines) {
  const match = line.match(/^(\s*)if\s+/);
  if (match) {
    const currentIndent = match[1].length;
    if (dentroIf && currentIndent > indentacionIf) {
      tieneAnidada = true;
      break;
    }
    dentroIf = true;
    indentacionIf = currentIndent;
  }
}

if (tieneAnidada) {
  puntaje += 3;
  detalles.push("✓ LOG-04: Condicionales anidadas (+3)");
} else {
  detalles.push("✗ LOG-04: Faltan condicionales anidadas (0)");
}

// LOG-05: Cálculo de densidad
if (/densidad.*=.*poblacion.*\/.*superficie|poblacion\s*\/\s*superficie/.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ LOG-05: Cálculo de densidad (+2)");
} else {
  detalles.push("✗ LOG-05: Falta cálculo de densidad (0)");
}

// LOG-06: Simulación con for
if (/for\s+\w+\s+in\s+range\s*\(/.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ LOG-06: Simulación con for (+2)");
} else {
  detalles.push("✗ LOG-06: Falta simulación con for (0)");
}

return {
  seccion: "Conservación de Lógica",
  puntaje_maximo: 15,
  puntaje_obtenido: puntaje,
  detalles: detalles
};
```

---

### 7. NODO: Análisis de Match-Case en Main (10 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_MatchCase_Main` |
| **Peso** | 10% = 10 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| MC-01 | match-case dentro de main() | 4.0 | match dentro de def main |
| MC-02 | Cases para opciones 1-4 | 3.0 | case "1" a case "4" |
| MC-03 | Case 0 con break | 1.5 | case "0" con break |
| MC-04 | Case default | 1.5 | case _ |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let puntaje = 0;
let detalles = [];

// Buscar la función main
const mainMatch = codigo.match(/def\s+main\s*\(\s*\)\s*:[\s\S]*/);

if (!mainMatch) {
  return {
    seccion: "Match-Case en Main",
    puntaje_maximo: 10,
    puntaje_obtenido: 0,
    detalles: ["✗ Función main() no encontrada - 0 puntos"],
    penalizacion: "Requisito obligatorio no cumplido"
  };
}

const funcionMain = mainMatch[0];

// MC-01: match-case dentro de main
if (/match\s+\w+\s*:/.test(funcionMain)) {
  puntaje += 4;
  detalles.push("✓ MC-01: match-case dentro de main() (+4)");
} else {
  detalles.push("✗ MC-01: match-case NO está dentro de main() (0)");
  return {
    seccion: "Match-Case en Main",
    puntaje_maximo: 10,
    puntaje_obtenido: 0,
    detalles: detalles,
    penalizacion: "match-case debe estar en main()"
  };
}

// MC-02: Cases 1-4
const cases = ['1', '2', '3', '4'];
let casesEncontrados = 0;
for (let c of cases) {
  if (new RegExp(`case\\s+["']?${c}["']?\\s*:`).test(funcionMain)) {
    casesEncontrados++;
  }
}
if (casesEncontrados === 4) {
  puntaje += 3;
  detalles.push("✓ MC-02: Todos los cases 1-4 presentes (+3)");
} else {
  puntaje += casesEncontrados * 0.75;
  detalles.push(`~ MC-02: ${casesEncontrados}/4 cases presentes (+${casesEncontrados * 0.75})`);
}

// MC-03: Case 0 con break
if (/case\s+["']?0["']?\s*:[\s\S]*?break/.test(funcionMain)) {
  puntaje += 1.5;
  detalles.push("✓ MC-03: Case 0 con break (+1.5)");
} else if (/case\s+["']?0["']?\s*:/.test(funcionMain)) {
  puntaje += 0.75;
  detalles.push("~ MC-03: Case 0 sin break (+0.75)");
} else {
  detalles.push("✗ MC-03: Falta case 0 (0)");
}

// MC-04: Case default
if (/case\s+_\s*:/.test(funcionMain)) {
  puntaje += 1.5;
  detalles.push("✓ MC-04: Case default (_) (+1.5)");
} else {
  detalles.push("✗ MC-04: Falta case default (0)");
}

return {
  seccion: "Match-Case en Main",
  puntaje_maximo: 10,
  puntaje_obtenido: puntaje,
  detalles: detalles
};
```

---

### 8. NODO: Análisis de Documentación (10 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_Documentacion` |
| **Peso** | 10% = 10 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| DOC-01 | Docstrings en funciones principales | 4.0 | `""".*"""` después de def |
| DOC-02 | Type hints en funciones | 2.0 | `-> None` o `-> str` etc. |
| DOC-03 | Comentarios explicativos | 2.0 | `#` comments |
| DOC-04 | Patrón `if __name__ == "__main__":` | 2.0 | Patrón completo |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let puntaje = 0;
let detalles = [];

// DOC-01: Docstrings
const docstrings = codigo.match(/def\s+\w+\s*\([^)]*\)\s*(?:->.*)?:\s*\n\s*"""[\s\S]*?"""/g) || [];
if (docstrings.length >= 5) {
  puntaje += 4;
  detalles.push(`✓ DOC-01: Docstrings en funciones (${docstrings.length}) (+4)`);
} else if (docstrings.length >= 3) {
  puntaje += 2.5;
  detalles.push(`~ DOC-01: Docstrings parciales (${docstrings.length}) (+2.5)`);
} else if (docstrings.length >= 1) {
  puntaje += 1;
  detalles.push(`~ DOC-01: Pocos docstrings (${docstrings.length}) (+1)`);
} else {
  detalles.push("✗ DOC-01: Sin docstrings (0)");
}

// DOC-02: Type hints
const typeHints = codigo.match(/->\s*(None|str|int|float|bool|tuple|dict|list)/g) || [];
if (typeHints.length >= 5) {
  puntaje += 2;
  detalles.push(`✓ DOC-02: Type hints presentes (${typeHints.length}) (+2)`);
} else if (typeHints.length >= 2) {
  puntaje += 1;
  detalles.push(`~ DOC-02: Type hints parciales (${typeHints.length}) (+1)`);
} else {
  detalles.push("✗ DOC-02: Sin type hints (0)");
}

// DOC-03: Comentarios
const comentarios = codigo.match(/#[^\n]+/g) || [];
if (comentarios.length >= 10) {
  puntaje += 2;
  detalles.push(`✓ DOC-03: Comentarios presentes (${comentarios.length}) (+2)`);
} else if (comentarios.length >= 5) {
  puntaje += 1;
  detalles.push(`~ DOC-03: Comentarios parciales (${comentarios.length}) (+1)`);
} else {
  detalles.push("✗ DOC-03: Pocos comentarios (0)");
}

// DOC-04: if __name__ == "__main__"
if (/if\s+__name__\s*==\s*["']__main__["']\s*:\s*\n\s*main\s*\(\s*\)/.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ DOC-04: Patrón if __name__ == '__main__' correcto (+2)");
} else if (/if\s+__name__\s*==\s*["']__main__["']/.test(codigo)) {
  puntaje += 1;
  detalles.push("~ DOC-04: Patrón presente pero incompleto (+1)");
} else {
  detalles.push("✗ DOC-04: Falta patrón if __name__ (0)");
}

return {
  seccion: "Documentación",
  puntaje_maximo: 10,
  puntaje_obtenido: puntaje,
  detalles: detalles
};
```

---

### 9. NODO: Detección de Prohibidos

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Detectar_Prohibidos` |
| **Función** | Aplicar penalizaciones |

**Elementos prohibidos:**

| Elemento | Regex | Penalización |
|----------|-------|--------------|
| Listas | `\[\s*\]|\[.*,.*\]` | -15 pts |
| Diccionarios | `\{\s*\}|\{.*:.*\}` | -15 pts |
| Import (excepto math) | `import\s+(?!math)` | -10 pts |
| Clases | `class\s+\w+` | -15 pts |
| Archivos CSV | `open\s*\(.*\.csv` | -10 pts |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let penalizaciones = [];
let totalPenalizacion = 0;

// Listas (excepto [] en type hints como -> list)
const listasMatch = codigo.match(/\[\s*\]|\[.*,.*\]/g) || [];
// Filtrar los que están en type hints
const listasSinTypeHints = listasMatch.filter(m => !/->\s*\[/.test(m));
if (listasSinTypeHints.length > 0) {
  penalizaciones.push("⚠ Uso de listas (prohibido en Doc 2): -15 pts");
  totalPenalizacion += 15;
}

// Diccionarios
if (/\{\s*\}|\{[^}]*:[^}]*\}/.test(codigo)) {
  penalizaciones.push("⚠ Uso de diccionarios (prohibido en Doc 2): -15 pts");
  totalPenalizacion += 15;
}

// Imports no permitidos
if (/import\s+(?!math)\w+/.test(codigo)) {
  penalizaciones.push("⚠ Import de librería no permitida: -10 pts");
  totalPenalizacion += 10;
}

// Clases
if (/class\s+\w+/.test(codigo)) {
  penalizaciones.push("⚠ Uso de clases (prohibido): -15 pts");
  totalPenalizacion += 15;
}

// Archivos CSV
if (/open\s*\(.*\.csv|open\s*\([^)]*csv/i.test(codigo)) {
  penalizaciones.push("⚠ Uso de archivos CSV (prohibido en Doc 2): -10 pts");
  totalPenalizacion += 10;
}

return {
  penalizaciones: penalizaciones,
  total_penalizacion: totalPenalizacion
};
```

---

### 10. NODO: Cálculo Final

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Calcular_Nota_Final` |
| **Función** | Sumar puntajes y aplicar penalizaciones |

**Código del nodo:**
```javascript
const modularizacion = $('Evaluar_Modularizacion').first().json;
const excepciones = $('Evaluar_Excepciones').first().json;
const parametros = $('Evaluar_Parametros_Retornos').first().json;
const logica = $('Evaluar_Logica_Doc1').first().json;
const matchCase = $('Evaluar_MatchCase_Main').first().json;
const documentacion = $('Evaluar_Documentacion').first().json;
const prohibidos = $('Detectar_Prohibidos').first().json;
const info = $('Validar_Archivo').first().json;

// Sumar puntajes
let puntajeTotal =
  modularizacion.puntaje_obtenido +
  excepciones.puntaje_obtenido +
  parametros.puntaje_obtenido +
  logica.puntaje_obtenido +
  matchCase.puntaje_obtenido +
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

return {
  alumno: info.alumno,
  legajo: info.legajo,
  documento: "Documento 2 - Funciones y Excepciones",
  fecha_evaluacion: new Date().toISOString(),

  resumen: {
    puntaje_bruto: puntajeTotal,
    penalizaciones: prohibidos.total_penalizacion,
    puntaje_final: puntajeFinal,
    nota: nota,
    estado: estado
  },

  detalle_secciones: {
    modularizacion: modularizacion,
    excepciones: excepciones,
    parametros_retornos: parametros,
    conservacion_logica: logica,
    match_case: matchCase,
    documentacion: documentacion
  },

  penalizaciones_aplicadas: prohibidos.penalizaciones,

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
│  Archivo        │
└────────┬────────┘
         │
    ┌────┴────┬─────────┬─────────┬─────────┬─────────┐
    ▼         ▼         ▼         ▼         ▼         ▼
┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐
│ MOD   │ │ EXC   │ │ PAR   │ │ LOG   │ │ MATCH │ │ DOC   │
│ 30pts │ │ 20pts │ │ 15pts │ │ 15pts │ │ 10pts │ │ 10pts │
└───┬───┘ └───┬───┘ └───┬───┘ └───┬───┘ └───┬───┘ └───┬───┘
    └─────────┴─────────┴─────────┴─────────┴─────────┘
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
| Modularización | 30% | 30 pts |
| Manejo de Excepciones | 20% | 20 pts |
| Parámetros y Retornos | 15% | 15 pts |
| Conservación de Lógica Doc 1 | 15% | 15 pts |
| Match-Case en Main | 10% | 10 pts |
| Documentación y Estilo | 10% | 10 pts |
| **TOTAL** | **100%** | **100 pts** |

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

*Workflow de evaluación automatizada - Documento 2*