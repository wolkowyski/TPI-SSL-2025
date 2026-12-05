# TPI SSL 2025 · Analizador léxico y sintáctico de JSON

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![PLY](https://img.shields.io/badge/PLY-lex%20%2F%20yacc-555)](https://github.com/dabeaz/ply)
[![Tkinter](https://img.shields.io/badge/GUI-Tkinter-informational)](https://docs.python.org/3/library/tkinter.html)
[![Tests](https://github.com/wolkowyski/TPI-SSL-2025/actions/workflows/tests.yml/badge.svg)](https://github.com/wolkowyski/TPI-SSL-2025/actions/workflows/tests.yml)
[![Release](https://github.com/wolkowyski/TPI-SSL-2025/actions/workflows/release.yml/badge.svg)](https://github.com/wolkowyski/TPI-SSL-2025/actions/workflows/release.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**[⬇ Descargar los ejecutables para Windows](https://github.com/wolkowyski/TPI-SSL-2025/releases/latest)**: `parser.exe` abre la interfaz completa y `lexer.exe` es el analizador léxico de consola. No hace falta instalar Python.

Trabajo Práctico Integrador de **Sintaxis y Semántica de los Lenguajes** (UTN FRRe, 2025).
Un intérprete para un formato JSON de *equipos de trabajo*: tokeniza el archivo, valida su gramática y su semántica, y genera una vista HTML con los datos.

**Grupo The Parsing Dead** · [Braian Wolkowyski](https://github.com/wolkowyski)

![Árbol sintáctico de un documento válido](capturas/arbol.png)

---

## Qué hace

```mermaid
flowchart LR
    A["Texto JSON<br/>(archivo o pegado)"] --> L["Lexer<br/>ply.lex<br/>src/lexer.py"]
    L -- tokens --> P["Parser LALR<br/>ply.yacc<br/>src/parser.py"]
    P -- árbol --> S["Validación semántica<br/>validar_semantica()"]
    S --> H["Traducción a HTML<br/>json_to_html()"]
    L -. errores léxicos .-> E["Lista de errores<br/>con línea y columna"]
    P -. errores sintácticos .-> E
    S -. errores semánticos .-> E
```

| Etapa | Dónde | Detalle |
|---|---|---|
| **Análisis léxico** | [`src/lexer.py`](src/lexer.py) | Lexer con `ply.lex`. Reconoce delimitadores, strings, enteros, floats, booleanos, `null` y tokens propios del dominio: **fechas, URLs, emails**, estados (`"To do"`, `"Done"`, …) y cargos (`"Developer"`, `"Devops"`, …). Informa cada carácter inesperado con línea y columna. |
| **Análisis sintáctico** | [`src/parser.py`](src/parser.py) | Parser LALR con `ply.yacc` que construye el árbol (`json → elementos → par → clave : valor`, objetos y listas). |
| **Análisis semántico** | `validar_semantica()` | Claves obligatorias y no permitidas por esquema, orden estricto de las claves, valores permitidos (`cargo`, `estado`), tipos (`edad` entera, fechas válidas). Si el archivo no llega a parsear, igual busca claves inválidas e informa su línea. |
| **Traducción a HTML** | `json_to_html()` | Genera una página con cada equipo, sus integrantes, proyectos y tareas. |

La interfaz (Tkinter) permite cargar un `.json` o pegar texto, ver el árbol, la tabla de tokens (exportable a CSV) y la vista HTML en el navegador.

| Tabla de tokens | Errores encontrados |
|---|---|
| ![Tabla de tokens](capturas/tokens.png) | ![Error sintáctico con línea y columna](capturas/errores.png) |

## Cómo ejecutarlo

### Ejecutables (Windows)

Desde [Releases](https://github.com/wolkowyski/TPI-SSL-2025/releases/latest) bajá `parser.exe` y `lexer.exe` (y `SHA256SUMS.txt` para verificarlos). Los genera GitHub Actions con PyInstaller y los ejecuta antes de publicarlos.

### Desde el código

```bash
pip install -r requirements.txt
cd src
python parser.py   # interfaz gráfica: lexer + parser + semántica + HTML
```

### Lexer por consola

`lexer.py` (y `lexer.exe`) también funciona solo. Con un archivo muestra la tabla de tokens y termina con código 0 si no hay errores léxicos o 1 si los hay; sin argumentos abre un menú para elegir un archivo o escribir el texto.

```console
$ python lexer.py "../jsons/JSON correctos/prueba1.json"
LÍNEA  TIPO               VALOR
------------------------------------------------------------
    1  LBRACE             {
    2  EQUIPOS            equipos
    2  COLON              :
    ...
    7  URL                https://www.ejemplo.com
    8  RBRACE             }
    9  RBRACKET           ]
   10  RBRACE             }

[OK] 23 tokens, sin errores léxicos.
```

### Generar los ejecutables

```bash
pip install -r requirements-empaquetado.txt
cd src
pyinstaller lexer.spec
pyinstaller parser.spec
```

Las tablas del parser se construyen en memoria al arrancar: PLY no escribe `parsetab.py` ni `parser.out`.

## Pruebas

```bash
pip install -r requirements.txt
python -m unittest discover -s tests -v
```

[`tests/test_casos.py`](tests/test_casos.py) usa la misma función que el botón *Analizar* (`analizar_texto`), así que prueba lo que ve el usuario:

- los casos del grupo en [`jsons/`](jsons): los correctos no dan errores léxicos ni sintácticos, los de `JSON test con errores` dan al menos un error sintáctico, y todos generan HTML;
- un documento que cumple todo el esquema ([`tests/datos/equipo_valido.json`](tests/datos/equipo_valido.json), con datos ficticios) no da ningún error;
- cada regla semántica por separado (clave faltante, orden, `cargo`, `edad`, clave inválida en un archivo que no parsea);
- el lexer: tokens del dominio, mensaje con línea y columna, y los códigos de salida de la consola.

GitHub Actions corre `ruff` y las pruebas en Linux y Windows (Python 3.15, y 3.10 como mínimo), y en cada PR genera los dos `.exe` y los ejecuta: `lexer.exe` sobre un archivo válido y otro con error, y `parser.exe` abriendo y cerrando la ventana.

## Estructura

```text
TPI-SSL-2025/
├── src/
│   ├── lexer.py             # Analizador léxico (ply.lex) y su versión de consola
│   ├── parser.py            # Parser LALR, validación semántica, HTML e interfaz gráfica
│   ├── parser_variante.py   # Variante de trabajo del parser (ver Límites)
│   ├── ejemplo.json         # Entrada de ejemplo
│   ├── ejemplo.html         # Salida generada a partir de ejemplo.json
│   └── *.spec, *.ico        # Configuración e íconos de PyInstaller
├── jsons/                   # Casos de prueba del grupo
├── tests/                   # Pruebas automáticas y documento válido de ejemplo
├── capturas/                # Imágenes de este README
└── doc/                     # Informe y guías
```

## Límites

- **Los casos de `jsons/JSON correctos` no cumplen el esquema final.** Se escribieron antes de que se cerrara la validación semántica: pasan el análisis léxico y sintáctico, pero la app informa errores semánticos (por ejemplo `nombre` en lugar de `nombre_equipo`, o la clave `firma_digital`, que el esquema no permite). Quedaron como se entregaron; el documento que sí cumple todo el esquema es [`tests/datos/equipo_valido.json`](tests/datos/equipo_valido.json).
- La línea de los errores semánticos es aproximada: `mapear_claves_a_lineas()` guarda la línea por nombre de clave, no por ruta (`equipos[0].nombre`), así que una clave repetida apunta a su última aparición y las *claves no permitidas* se informan con `línea ?`.
- Los ejecutables son solo para Windows y no están firmados, así que Windows SmartScreen puede advertir al abrirlos. En Linux o macOS se usa desde el código.
- **Los ejecutables de la release v1.0 no arrancaban:** `lexer.py` no tenía punto de entrada y `parser.exe` se cerraba al iniciar porque PLY escribía advertencias en una consola que no existe. La v1.1 corrige los dos y los ejecuta en CI; la v1.0 se mantiene como registro de la entrega, junto con la copia comprimida original.
- `parser_variante.py` es una versión de trabajo que quedó junto a la entrega: acepta claves sin tilde (`direccion`, `pais`), hace `país` opcional dentro de `dirección` y busca claves inválidas con expresiones regulares antes de parsear. No tiene pruebas; la versión entregada y la de los ejecutables es `parser.py`.

## Documentación

En [`doc/`](doc):

- *Documentación-Informe (Segunda Entrega) 2025*: el informe final, en PDF y Word.
- *Guía - Forma de ejecutar el programa*: cómo ejecutar el lexer y el parser, con capturas.
- *Guía - Modo de ejecución (borrador)*: una versión anterior de la misma guía.

## Licencia

[MIT](LICENSE) © 2025 The Parsing Dead.

---

Parte del portafolio de [Braian Wolkowyski](https://github.com/wolkowyski).
