# Rúbrica de Evaluación n8n - Documento 1

## Trabajo Práctico Integrador - Fundamentos de Programación

---

## Información del Workflow

| Campo | Valor |
|-------|-------|
| **Materia** | Programación 1 |
| **Documento** | Documento 1 - Fundamentos |
| **Sistema** | n8n (Herramienta de Evaluación Automatizada) |
| **Puntaje Total** | 100 puntos |
| **Nota de Aprobación** | 60 puntos mínimo |

---

## Descripción del Workflow n8n

Este workflow automatiza la corrección del Documento 1, verificando:
- Presencia y uso correcto de estructuras de control
- Validación de sintaxis Python
- Verificación de elementos obligatorios
- Detección de elementos prohibidos

---

## Nodos del Workflow

### 1. NODO TRIGGER: Recepción de Archivo

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Webhook / Form Trigger |
| **Nombre** | `Recibir_Entrega_Doc1` |
| **Método** | POST |
| **Campos** | `archivo_py`, `legajo`, `nombre_alumno` |

```json
{
  "webhook_path": "/evaluacion/doc1",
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
// Validar que sea archivo .py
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

### 3. NODO: Análisis de Variables (10 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_Variables` |
| **Peso** | 10% = 10 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| VAR-01 | Variable `nombre_pais` declarada | 2.0 | `nombre_pais\s*=` |
| VAR-02 | Variable `poblacion` declarada | 2.0 | `poblacion\s*=` |
| VAR-03 | Variable `superficie` declarada | 2.0 | `superficie\s*=` |
| VAR-04 | Variable `continente` declarada | 2.0 | `continente\s*=` |
| VAR-05 | Uso de snake_case en nombres | 2.0 | Verificación manual |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let puntaje = 0;
let detalles = [];

// VAR-01: nombre_pais
if (/nombre_pais\s*=/.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ VAR-01: Variable nombre_pais declarada (+2)");
} else {
  detalles.push("✗ VAR-01: Falta variable nombre_pais (0)");
}

// VAR-02: poblacion
if (/poblacion\s*=/.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ VAR-02: Variable poblacion declarada (+2)");
} else {
  detalles.push("✗ VAR-02: Falta variable poblacion (0)");
}

// VAR-03: superficie
if (/superficie\s*=/.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ VAR-03: Variable superficie declarada (+2)");
} else {
  detalles.push("✗ VAR-03: Falta variable superficie (0)");
}

// VAR-04: continente
if (/continente\s*=/.test(codigo)) {
  puntaje += 2;
  detalles.push("✓ VAR-04: Variable continente declarada (+2)");
} else {
  detalles.push("✗ VAR-04: Falta variable continente (0)");
}

// VAR-05: snake_case (verificar que no hay camelCase)
if (!/[a-z][A-Z]/.test(codigo.match(/^\s*\w+\s*=/gm)?.join(' ') || '')) {
  puntaje += 2;
  detalles.push("✓ VAR-05: Uso de snake_case (+2)");
} else {
  detalles.push("✗ VAR-05: Se detectó camelCase (0)");
}

return {
  seccion: "Variables",
  puntaje_maximo: 10,
  puntaje_obtenido: puntaje,
  detalles: detalles
};
```

---

### 4. NODO: Análisis de Secuenciales (15 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_Secuenciales` |
| **Peso** | 15% = 15 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| SEQ-01 | Uso de `input()` para entrada | 3.0 | `input\s*\(` |
| SEQ-02 | Uso de `print()` para salida | 3.0 | `print\s*\(` |
| SEQ-03 | Cálculo de densidad poblacional | 4.0 | `densidad.*=.*poblacion.*\/.*superficie` |
| SEQ-04 | Conversión con `int()` | 2.5 | `int\s*\(` |
| SEQ-05 | Uso de f-strings | 2.5 | `f["'].*\{.*\}.*["']` |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let puntaje = 0;
let detalles = [];

// SEQ-01: input()
const countInput = (codigo.match(/input\s*\(/g) || []).length;
if (countInput >= 4) {
  puntaje += 3;
  detalles.push(`✓ SEQ-01: Uso de input() (${countInput} veces) (+3)`);
} else if (countInput > 0) {
  puntaje += 1.5;
  detalles.push(`~ SEQ-01: Uso limitado de input() (${countInput} veces) (+1.5)`);
} else {
  detalles.push("✗ SEQ-01: No se usa input() (0)");
}

// SEQ-02: print()
const countPrint = (codigo.match(/print\s*\(/g) || []).length;
if (countPrint >= 5) {
  puntaje += 3;
  detalles.push(`✓ SEQ-02: Uso de print() (${countPrint} veces) (+3)`);
} else if (countPrint > 0) {
  puntaje += 1.5;
  detalles.push(`~ SEQ-02: Uso limitado de print() (+1.5)`);
} else {
  detalles.push("✗ SEQ-02: No se usa print() (0)");
}

// SEQ-03: Cálculo de densidad
if (/densidad.*=.*poblacion.*\/.*superficie|poblacion\s*\/\s*superficie/i.test(codigo)) {
  puntaje += 4;
  detalles.push("✓ SEQ-03: Cálculo de densidad presente (+4)");
} else {
  detalles.push("✗ SEQ-03: Falta cálculo de densidad (0)");
}

// SEQ-04: int()
if (/int\s*\(/.test(codigo)) {
  puntaje += 2.5;
  detalles.push("✓ SEQ-04: Conversión con int() (+2.5)");
} else {
  detalles.push("✗ SEQ-04: No se usa int() (0)");
}

// SEQ-05: f-strings
if (/f["'].*\{.*\}.*["']/.test(codigo)) {
  puntaje += 2.5;
  detalles.push("✓ SEQ-05: Uso de f-strings (+2.5)");
} else {
  detalles.push("✗ SEQ-05: No se usan f-strings (0)");
}

return {
  seccion: "Secuenciales",
  puntaje_maximo: 15,
  puntaje_obtenido: puntaje,
  detalles: detalles
};
```

---

### 5. NODO: Análisis de Condicionales (25 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_Condicionales` |
| **Peso** | 25% = 25 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| COND-01 | IF simple (población > 10M) | 5.0 | `if\s+poblacion\s*>\s*10000000` |
| COND-02 | IF-ELSE (superficie) | 5.0 | `if.*superficie.*:[\s\S]*?else:` |
| COND-03 | IF-ELIF-ELSE (clasificación) | 7.0 | `if.*:[\s\S]*?elif.*:[\s\S]*?else:` |
| COND-04 | Condicionales anidadas | 8.0 | `if.*:[\s\S]*?if.*:` (dentro de otro if) |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let puntaje = 0;
let detalles = [];

// COND-01: IF simple (población > 10M)
if (/if\s+poblacion\s*>\s*10000000/.test(codigo)) {
  puntaje += 5;
  detalles.push("✓ COND-01: IF simple (población > 10M) (+5)");
} else if (/if\s+poblacion\s*>/.test(codigo)) {
  puntaje += 2.5;
  detalles.push("~ COND-01: IF simple presente pero umbral incorrecto (+2.5)");
} else {
  detalles.push("✗ COND-01: Falta IF simple (0)");
}

// COND-02: IF-ELSE (superficie)
if (/if\s+.*superficie.*:[\s\S]*?else:/m.test(codigo)) {
  puntaje += 5;
  detalles.push("✓ COND-02: IF-ELSE (superficie) (+5)");
} else {
  detalles.push("✗ COND-02: Falta IF-ELSE para superficie (0)");
}

// COND-03: IF-ELIF-ELSE (clasificación poblacional)
if (/if\s+.*poblacion.*:[\s\S]*?elif\s+.*poblacion.*:[\s\S]*?else:/m.test(codigo)) {
  puntaje += 7;
  detalles.push("✓ COND-03: IF-ELIF-ELSE (clasificación) (+7)");
} else if (/elif/.test(codigo)) {
  puntaje += 3.5;
  detalles.push("~ COND-03: Uso de elif pero no para clasificación (+3.5)");
} else {
  detalles.push("✗ COND-03: Falta IF-ELIF-ELSE (0)");
}

// COND-04: Condicionales anidadas (América + población)
// Buscar un if dentro de otro if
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

if (tieneAnidada && /continente.*[Aa]m[eé]rica|[Aa]m[eé]rica.*continente/i.test(codigo)) {
  puntaje += 8;
  detalles.push("✓ COND-04: Condicionales anidadas (América) (+8)");
} else if (tieneAnidada) {
  puntaje += 4;
  detalles.push("~ COND-04: Condicionales anidadas presentes (+4)");
} else {
  detalles.push("✗ COND-04: Faltan condicionales anidadas (0)");
}

return {
  seccion: "Condicionales",
  puntaje_maximo: 25,
  puntaje_obtenido: puntaje,
  detalles: detalles
};
```

---

### 6. NODO: Análisis de Match-Case (10 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_MatchCase` |
| **Peso** | 10% = 10 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| MC-01 | Uso de `match` | 3.0 | `match\s+\w+\s*:` |
| MC-02 | Cases para opciones 1-4 | 4.0 | `case\s+["']?[1234]["']?\s*:` |
| MC-03 | Case para opción 0 (salir) | 1.5 | `case\s+["']?0["']?\s*:` |
| MC-04 | Case default `case _:` | 1.5 | `case\s+_\s*:` |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let puntaje = 0;
let detalles = [];

// MC-01: Uso de match
if (/match\s+\w+\s*:/.test(codigo)) {
  puntaje += 3;
  detalles.push("✓ MC-01: Uso de match (+3)");
} else {
  detalles.push("✗ MC-01: No usa match-case (0)");
  // Si no usa match, no evaluar el resto
  return {
    seccion: "Match-Case",
    puntaje_maximo: 10,
    puntaje_obtenido: 0,
    detalles: ["✗ No se usa match-case (OBLIGATORIO) - 0 puntos"],
    penalizacion: "No cumple requisito obligatorio"
  };
}

// MC-02: Cases para opciones 1-4
const cases = ['1', '2', '3', '4'];
let casesEncontrados = 0;
for (let c of cases) {
  if (new RegExp(`case\\s+["']?${c}["']?\\s*:`).test(codigo)) {
    casesEncontrados++;
  }
}
if (casesEncontrados === 4) {
  puntaje += 4;
  detalles.push("✓ MC-02: Todos los cases 1-4 presentes (+4)");
} else {
  puntaje += casesEncontrados;
  detalles.push(`~ MC-02: ${casesEncontrados}/4 cases presentes (+${casesEncontrados})`);
}

// MC-03: Case 0
if (/case\s+["']?0["']?\s*:/.test(codigo)) {
  puntaje += 1.5;
  detalles.push("✓ MC-03: Case 0 (salir) presente (+1.5)");
} else {
  detalles.push("✗ MC-03: Falta case 0 (0)");
}

// MC-04: Case default
if (/case\s+_\s*:/.test(codigo)) {
  puntaje += 1.5;
  detalles.push("✓ MC-04: Case default (_) presente (+1.5)");
} else {
  detalles.push("✗ MC-04: Falta case default (0)");
}

return {
  seccion: "Match-Case",
  puntaje_maximo: 10,
  puntaje_obtenido: puntaje,
  detalles: detalles
};
```

---

### 7. NODO: Análisis de Repetitivas (20 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_Repetitivas` |
| **Peso** | 20% = 20 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| REP-01 | While para menú principal | 5.0 | `while\s+True\s*:` |
| REP-02 | While para validación | 5.0 | `while\s+.*<=\s*0` o similar |
| REP-03 | For con range() para simulación | 5.0 | `for\s+\w+\s+in\s+range\s*\(` |
| REP-04 | Uso de break en menú | 2.5 | `break` dentro de case "0" |
| REP-05 | Crecimiento acumulativo | 2.5 | Multiplicación dentro de for |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let puntaje = 0;
let detalles = [];

// REP-01: While True para menú
if (/while\s+True\s*:/.test(codigo)) {
  puntaje += 5;
  detalles.push("✓ REP-01: While True para menú (+5)");
} else if (/while\s+/.test(codigo)) {
  puntaje += 2.5;
  detalles.push("~ REP-01: While presente pero no 'while True' (+2.5)");
} else {
  detalles.push("✗ REP-01: Falta while para menú (0)");
}

// REP-02: While para validación
if (/while\s+.*<=\s*0|while\s+.*<\s*1/.test(codigo)) {
  puntaje += 5;
  detalles.push("✓ REP-02: While para validación de positivos (+5)");
} else {
  // Buscar patrón alternativo
  const countWhile = (codigo.match(/while\s+/g) || []).length;
  if (countWhile >= 2) {
    puntaje += 2.5;
    detalles.push("~ REP-02: Múltiples while detectados (+2.5)");
  } else {
    detalles.push("✗ REP-02: Falta while para validación (0)");
  }
}

// REP-03: For con range()
if (/for\s+\w+\s+in\s+range\s*\(/.test(codigo)) {
  puntaje += 5;
  detalles.push("✓ REP-03: For con range() para simulación (+5)");
} else {
  detalles.push("✗ REP-03: Falta for con range() (0)");
}

// REP-04: break
if (/break/.test(codigo)) {
  puntaje += 2.5;
  detalles.push("✓ REP-04: Uso de break (+2.5)");
} else {
  detalles.push("✗ REP-04: Falta break (0)");
}

// REP-05: Crecimiento acumulativo en for
if (/poblacion.*\*.*\(1\s*\+|poblacion.*=.*poblacion\s*\*/.test(codigo)) {
  puntaje += 2.5;
  detalles.push("✓ REP-05: Crecimiento acumulativo (+2.5)");
} else {
  detalles.push("✗ REP-05: Falta crecimiento acumulativo (0)");
}

return {
  seccion: "Repetitivas",
  puntaje_maximo: 20,
  puntaje_obtenido: puntaje,
  detalles: detalles
};
```

---

### 8. NODO: Análisis de Menú (15 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_Menu` |
| **Peso** | 15% = 15 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Regex/Patrón |
|----|----------|--------|--------------|
| MENU-01 | Menú muestra opciones | 5.0 | print con 1-4 y 0 |
| MENU-02 | Lectura de opción | 3.0 | `input.*opci[oó]n` |
| MENU-03 | Mensaje de despedida | 2.0 | `print.*[Hh]asta|[Gg]racias` |
| MENU-04 | Mensaje de error para inválidas | 2.5 | `print.*inv[aá]lid` |
| MENU-05 | Verificación de datos cargados | 2.5 | `if.*None|if.*==""` |

---

### 9. NODO: Análisis de Estilo (5 puntos)

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Evaluar_Estilo` |
| **Peso** | 5% = 5 puntos |

**Criterios evaluados:**

| ID | Criterio | Puntos | Verificación |
|----|----------|--------|--------------|
| EST-01 | Indentación consistente (4 espacios) | 2.0 | Regex para tabs o inconsistencia |
| EST-02 | Comentarios presentes | 1.5 | `#.*` al menos 3 |
| EST-03 | Encabezado del programa | 1.5 | Comentario inicial con descripción |

---

### 10. NODO: Detección de Prohibidos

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
| Funciones def | `def\s+\w+\s*\(` | -15 pts |
| Import (excepto math) | `import\s+(?!math)` | -10 pts |
| Clases | `class\s+\w+` | -15 pts |

**Código del nodo:**
```javascript
const codigo = $input.first().json.contenido_archivo;
let penalizaciones = [];
let totalPenalizacion = 0;

// Listas
if (/\[\s*\]|\[.*,.*\]/.test(codigo)) {
  penalizaciones.push("⚠ Uso de listas (prohibido en Doc 1): -15 pts");
  totalPenalizacion += 15;
}

// Diccionarios
if (/\{\s*\}|\{.*:.*\}/.test(codigo)) {
  penalizaciones.push("⚠ Uso de diccionarios (prohibido en Doc 1): -15 pts");
  totalPenalizacion += 15;
}

// Funciones def
if (/def\s+\w+\s*\(/.test(codigo)) {
  penalizaciones.push("⚠ Uso de funciones def (prohibido en Doc 1): -15 pts");
  totalPenalizacion += 15;
}

// Imports (excepto math)
if (/import\s+(?!math)\w+/.test(codigo)) {
  penalizaciones.push("⚠ Import de librería no permitida: -10 pts");
  totalPenalizacion += 10;
}

// Clases
if (/class\s+\w+/.test(codigo)) {
  penalizaciones.push("⚠ Uso de clases (prohibido): -15 pts");
  totalPenalizacion += 15;
}

return {
  penalizaciones: penalizaciones,
  total_penalizacion: totalPenalizacion
};
```

---

### 11. NODO: Cálculo Final

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Calcular_Nota_Final` |
| **Función** | Sumar puntajes y aplicar penalizaciones |

**Código del nodo:**
```javascript
const variables = $('Evaluar_Variables').first().json;
const secuenciales = $('Evaluar_Secuenciales').first().json;
const condicionales = $('Evaluar_Condicionales').first().json;
const matchCase = $('Evaluar_MatchCase').first().json;
const repetitivas = $('Evaluar_Repetitivas').first().json;
const menu = $('Evaluar_Menu').first().json;
const estilo = $('Evaluar_Estilo').first().json;
const prohibidos = $('Detectar_Prohibidos').first().json;
const info = $('Validar_Archivo').first().json;

// Sumar puntajes
let puntajeTotal =
  variables.puntaje_obtenido +
  secuenciales.puntaje_obtenido +
  condicionales.puntaje_obtenido +
  matchCase.puntaje_obtenido +
  repetitivas.puntaje_obtenido +
  menu.puntaje_obtenido +
  estilo.puntaje_obtenido;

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
  documento: "Documento 1 - Fundamentos",
  fecha_evaluacion: new Date().toISOString(),

  resumen: {
    puntaje_bruto: puntajeTotal,
    penalizaciones: prohibidos.total_penalizacion,
    puntaje_final: puntajeFinal,
    nota: nota,
    estado: estado
  },

  detalle_secciones: {
    variables: variables,
    secuenciales: secuenciales,
    condicionales: condicionales,
    match_case: matchCase,
    repetitivas: repetitivas,
    menu: menu,
    estilo: estilo
  },

  penalizaciones_aplicadas: prohibidos.penalizaciones,

  requiere_defensa_oral: true,
  mensaje: estado === "APROBADO"
    ? "Trabajo aprobado. Pendiente defensa oral obligatoria."
    : "Trabajo desaprobado. Debe corregir y volver a entregar."
};
```

---

### 12. NODO: Generar Reporte

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Code |
| **Nombre** | `Generar_Reporte_PDF` |
| **Función** | Crear reporte formateado |

---

### 13. NODO: Enviar Resultado

| Configuración | Valor |
|---------------|-------|
| **Tipo** | Email / HTTP Request |
| **Nombre** | `Enviar_Resultado` |
| **Función** | Notificar al alumno y docente |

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
    ┌────┴────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    ▼         ▼         ▼         ▼         ▼         ▼         ▼
┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐
│ VAR   │ │ SEQ   │ │ COND  │ │ MATCH │ │ REP   │ │ MENU  │ │ ESTILO│
│ 10pts │ │ 15pts │ │ 25pts │ │ 10pts │ │ 20pts │ │ 15pts │ │ 5pts  │
└───┬───┘ └───┬───┘ └───┬───┘ └───┬───┘ └───┬───┘ └───┬───┘ └───┬───┘
    └─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘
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

*Workflow de evaluación automatizada - Documento 1*