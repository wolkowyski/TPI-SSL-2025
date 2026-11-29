# TPI SSL 2025 · Analizador léxico y sintáctico de JSON

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![PLY](https://img.shields.io/badge/PLY-lex%20%2F%20yacc-555)](https://github.com/dabeaz/ply)
[![Tkinter](https://img.shields.io/badge/GUI-Tkinter-informational)](https://docs.python.org/3/library/tkinter.html)
[![Tests](https://github.com/wolkowyski/TPI-SSL-2025/actions/workflows/tests.yml/badge.svg)](https://github.com/wolkowyski/TPI-SSL-2025/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**[⬇ Descargar los ejecutables para Windows](https://github.com/wolkowyski/TPI-SSL-2025/releases/latest)**: `parser.exe` abre la interfaz completa, sin instalar Python.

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

`parser.exe` y `lexer.exe` están en [Releases](https://github.com/wolkowyski/TPI-SSL-2025/releases/latest), generados con PyInstaller (no requieren Python). Ahí también está la copia comprimida de la entrega original. Para volver a generarlos:

```bash
pip install pyinstaller
cd src
pyinstaller parser.spec
pyinstaller lexer.spec
```

PLY genera las tablas del parser (`parsetab.py` y `parser.out`) la primera vez que se ejecuta, por eso no están en el repositorio.

## Estructura

```text
TPI-SSL-2025/
├── src/
│   ├── lexer.py             # Analizador léxico (ply.lex)
│   ├── parser.py            # Parser LALR, validación semántica, HTML e interfaz gráfica
│   ├── parser_variante.py   # Variante de trabajo del parser (ver abajo)
│   ├── ejemplo.json         # Entrada de ejemplo
│   ├── ejemplo.html         # Salida generada a partir de ejemplo.json
│   └── *.spec, *.ico        # Configuración e íconos de PyInstaller
├── jsons/                   # Casos de prueba válidos y con errores
└── doc/                     # Informe, guías y limitaciones
```

`parser_variante.py` es una versión de trabajo que quedó junto a la entrega: acepta claves sin tilde (`direccion`, `pais`), hace `país` opcional dentro de `dirección` y busca claves inválidas con expresiones regulares antes de parsear. La versión entregada y la de los ejecutables es `parser.py`.

## Casos de prueba

- [`jsons/JSON correctos/`](jsons/JSON%20correctos): 5 archivos válidos.
- [`jsons/JSON test con errores/`](jsons/JSON%20test%20con%20errores): 4 archivos con errores de sintaxis intencionales (comas faltantes o de más, comillas sin cerrar, llaves sin cerrar), descritos en su `readme.txt`.

## Pruebas

```bash
pip install ply colorama
python -m unittest discover -s tests -v
```

[`tests/test_casos.py`](tests/test_casos.py) pasa todos los archivos de `jsons/` por el parser: los correctos no deben dar errores y los de `JSON test con errores` deben dar al menos uno. GitHub Actions las corre en cada push.

## Documentación

En [`doc/`](doc):

- *Documentación-Informe (Segunda Entrega) 2025*: el informe final, en PDF y Word.
- *Guía - Forma de ejecutar el programa*: cómo ejecutar el lexer y el parser, con capturas.
- *Guía - Modo de ejecución (borrador)*: una versión anterior de la misma guía.
- *Limitaciones y Consideraciones*: los defectos conocidos y su impacto.

**Limitaciones conocidas:**
- El análisis se detiene en el primer error de sintaxis.
- En la versión de consola, las rutas de archivo no pueden contener espacios.

## Licencia

[MIT](LICENSE) © 2025 The Parsing Dead.

---

Parte del portafolio de [Braian Wolkowyski](https://github.com/wolkowyski).
