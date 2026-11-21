# TPI SSL 2025 · Analizador léxico y sintáctico de JSON

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![PLY](https://img.shields.io/badge/PLY-lex%20%2F%20yacc-555)](https://www.dabeaz.com/ply/)
[![Tkinter](https://img.shields.io/badge/GUI-Tkinter-informational)](https://docs.python.org/3/library/tkinter.html)

Trabajo Práctico Integrador de **Sintaxis y Semántica de los Lenguajes** (UTN FRRe, 2025).
Un intérprete para un formato JSON de *equipos de trabajo*: tokeniza el archivo, valida su gramática y su semántica, y genera una vista HTML con los datos.

**Grupo The Parsing Dead:** Braian Leonel Wolkowyski (líder) · Oriana Belén Aguilar · Romina Alejandra Sánchez · Gustavo Félix Fernández Calvi

---

## Qué hace

| Etapa | Archivo | Detalle |
|---|---|---|
| **Análisis léxico** | [`src/lexer.py`](src/lexer.py) | Lexer con `ply.lex`. Reconoce delimitadores, strings, enteros, floats, booleanos, `null` y tokens específicos del dominio: **fechas, URLs, emails**, estados (`"To do"`, `"Done"`, …) y cargos (`"Developer"`, `"Devops"`, …). Detecta strings sin cerrar y claves inválidas. |
| **Análisis sintáctico** | [`src/parser.py`](src/parser.py) | Parser LALR con `ply.yacc` que construye el árbol sintáctico (`json → elementos → par → clave : valor`, objetos y listas). |
| **Análisis semántico** | `validar_semantica()` | Chequea claves obligatorias y no permitidas por esquema, y el orden estricto de claves donde corresponde, informando la línea del error. |
| **Traducción a HTML** | `json_to_html()` | Recorre el árbol y genera una página con cada equipo, sus integrantes, proyectos y tareas. |

La app gráfica (Tkinter) permite cargar un `.json` o pegar texto, ver el árbol, la tabla de tokens (exportable a CSV) y la vista previa HTML en el navegador.

## Cómo ejecutarlo

### Desde el código

```bash
pip install ply colorama
cd src
python parser.py   # abre la interfaz gráfica (lexer + parser + HTML)
```

`lexer.py` es un módulo: lo importa `parser.py` y no se ejecuta por separado.

### Ejecutables (Windows)

En la raíz están [`lexer.exe`](lexer.exe) y [`parser.exe`](parser.exe), generados con PyInstaller (no requieren Python).

## Casos de prueba

- [`jsons/JSON correctos/`](jsons/JSON%20correctos): 5 archivos válidos.
- [`jsons/JSON test con errores/`](jsons/JSON%20test%20con%20errores): 4 archivos con errores de sintaxis intencionales (comas faltantes o de más, comillas sin cerrar, llaves sin cerrar), descritos en su `readme.txt`.

## Documentación

En [`doc/`](doc) están el informe de la segunda entrega (PDF y Word), la guía de ejecución y el documento de limitaciones.

**Limitaciones conocidas:**
- El análisis se detiene en el primer error de sintaxis.
- En la versión de consola, las rutas de archivo no pueden contener espacios.
