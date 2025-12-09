# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a **Programming 1 course assignment** (Trabajo Práctico Integrador) for teaching fundamental Python programming concepts. The project has three progressive iterations:

| Document | File | Focus |
|----------|------|-------|
| **Doc 1** | `integrador_doc1.py` | Monolithic code - variables, conditionals, loops |
| **Doc 2** | `gestor_pais_funciones.py` | Functions + exception handling |
| **Doc 3** | `gestor_paises_listas.py` | Lists, CSV files, bubble sort, dictionaries |

**Important**: This is an educational project with strict restrictions per document. The goal is to demonstrate mastery of specific programming structures progressively.

## Running the Programs

```bash
# Activate virtual environment (Windows)
.venv\Scripts\activate

# Run any document
python integrador_doc1.py
python gestor_pais_funciones.py
python gestor_paises_listas.py
```

Requires **Python 3.10+** (for `match-case` syntax).

## Code Restrictions by Document

### Document 1 - PROHIBITED
- Lists, Dictionaries, Functions (`def`), Files, `try/except`

### Document 2 - PROHIBITED
- Lists, Dictionaries, Classes, Files

### Document 2 - REQUIRED
- 7 functions: `mostrar_menu()`, `leer_opcion_menu()`, `cargar_datos_pais()`, `mostrar_resumen()`, `analizar_demografia()`, `simular_crecimiento()`, `main()`
- `try/except ValueError` for all numeric inputs
- `if __name__ == "__main__": main()` pattern
- Docstrings for all functions

### Document 3 - PROHIBITED
- Classes, `lambda`, list comprehensions, `sorted()` with key, external libraries

### Document 3 - REQUIRED
- **Parallel lists** (4 synchronized global lists): `nombres`, `poblaciones`, `superficies`, `continentes`
- **Dictionary accumulator** for counting by continent (manual `if key in dict` pattern)
- **CSV file reading** with `with open()`, `strip()`, `split(",")`
- **Bubble sort** with synchronized swap across ALL lists
- Use `global` keyword when modifying lists inside functions

## Architecture

### Document 1
Single-file, module-level variables, `while True` + `match-case` menu.

### Document 2
```
main()
├── mostrar_menu()           # Display only
├── leer_opcion_menu()       # Returns str
├── cargar_datos_pais()      # Returns tuple (4 values)
├── mostrar_resumen()        # 4 params, validates None
├── analizar_demografia()    # 3 params, validates None
└── simular_crecimiento()    # 1 param, validates None
```

### Document 3
```
Global parallel lists: nombres[], poblaciones[], superficies[], continentes[]

main()
├── cargar_csv(ruta)              # Populates all 4 lists
├── agregar_pais()                # append() to ALL lists
├── mostrar_todos_los_paises()    # for i in range(len(nombres))
├── buscar_pais(texto)            # Case-insensitive search
├── filtrar_por_continente()      # Filter with for loop
├── ordenar_por_poblacion()       # Bubble sort - swap ALL lists
├── contar_paises_por_continente() # Returns dict accumulator
└── mostrar_estadisticas()        # Max/min/avg using for loops
```

**Critical**: Bubble sort MUST swap in ALL parallel lists to maintain synchronization.

## Key Implementation Requirements

### Menu (All Documents)
- MUST use `match-case` (not `if-elif-else`)
- Include `case _:` for invalid options

### Demographic Analysis (Doc 1 & 2, Option 3)
MUST demonstrate ALL four conditional types:
1. `if` simple: population > 10M
2. `if-else`: surface > 1M km²
3. `if-elif-else`: population classification (>50M, >=10M, else)
4. Nested: if continent == "América", check population > 30M

### Dictionary Accumulator Pattern (Doc 3)
```python
conteo = {}
for i in range(len(continentes)):
    if continentes[i] in conteo:
        conteo[continentes[i]] = conteo[continentes[i]] + 1
    else:
        conteo[continentes[i]] = 1
```
Do NOT use `.get()` or `defaultdict`.

### Bubble Sort with Parallel Lists (Doc 3)
```python
for i in range(n - 1):
    for j in range(n - 1 - i):
        if poblaciones[j] > poblaciones[j + 1]:
            # MUST swap in ALL lists
            aux = nombres[j]; nombres[j] = nombres[j+1]; nombres[j+1] = aux
            aux = poblaciones[j]; poblaciones[j] = poblaciones[j+1]; poblaciones[j+1] = aux
            aux = superficies[j]; superficies[j] = superficies[j+1]; superficies[j+1] = aux
            aux = continentes[j]; continentes[j] = continentes[j+1]; continentes[j+1] = aux
```

## Evaluation Resources

| Type | Doc 1 | Doc 2 | Doc 3 |
|------|-------|-------|-------|
| Requirements | `README.md` | `README2.md` | `README3.md` |
| Rubric (MD) | `rubricaEvaluacion1.md` | `rubricaEvaluacion2.md` | `rubricaEvaluacion3.md` |
| Rubric (JSON) | `rubrica_doc1.json` | `rubrica_doc2.json` | `rubrica_doc3.json` |
| Defense Questions | `preguntasDefensaOral.md` | `defensaOral2.md` | In rubric |

## Evaluation Context

Students must defend their code orally:
- Explain every line and justify decisions
- Perform live modifications
- Define concepts: function, parameter, argument, return, exception, tuple unpacking, parallel lists, dictionary, bubble sort