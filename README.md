<div align="center">

<img src="docs/img/logo.svg" alt="The red hand of The Parsing Dead between braces, read piece by piece" width="130">

# TPI SSL 2025

**A JSON reader that says what is wrong, on which line, and turns the rest into a web page.**

It reads files that describe work teams: their members, projects and tasks.<br>The lexer and the parser are made with PLY. The program runs on Windows and Linux, and speaks Spanish.

<a href="https://github.com/wolkowyski/TPI-SSL-2025/releases/latest/download/analizador-json-windows-x64.zip"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/en/download-windows-dark.svg"><img src="docs/img/en/download-windows-light.svg" alt="Download for Windows" height="46"></picture></a>
<a href="https://github.com/wolkowyski/TPI-SSL-2025/releases/latest/download/analizador-json-linux-x64.tar.gz"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/en/download-linux-dark.svg"><img src="docs/img/en/download-linux-light.svg" alt="Download for Linux" height="46"></picture></a>

<a href="https://github.com/wolkowyski/TPI-SSL-2025/releases/latest"><img src="https://img.shields.io/github/v/release/wolkowyski/TPI-SSL-2025?style=flat-square&color=1565C0&label=version" alt="version"></a>
<a href="https://github.com/wolkowyski/TPI-SSL-2025/actions/workflows/tests.yml"><img src="https://img.shields.io/github/actions/workflow/status/wolkowyski/TPI-SSL-2025/tests.yml?branch=main&style=flat-square&label=tests" alt="tests"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-6e7681?style=flat-square" alt="license: MIT"></a>

<img src="https://img.shields.io/badge/Python%203.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+">
<a href="https://github.com/dabeaz/ply"><img src="https://img.shields.io/badge/PLY-lex%20%2B%20yacc-B3201B?style=flat-square" alt="PLY: lex + yacc"></a>
<img src="https://img.shields.io/badge/Tkinter-6e7681?style=flat-square" alt="Tkinter">

**English** · [Español](README.es.md)

[The problem](#-the-problem) &nbsp;·&nbsp;
[What it does](#-what-it-does) &nbsp;·&nbsp;
[Installation](#-installation) &nbsp;·&nbsp;
[Features](#-features) &nbsp;·&nbsp;
[The document](#-the-document) &nbsp;·&nbsp;
[How it works](#-how-it-works) &nbsp;·&nbsp;
[Limits](#-limits) &nbsp;·&nbsp;
[The group](#-the-group)

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/tour-phone-dark.webp">
  <source media="(max-width: 600px)" srcset="docs/img/tour-phone-light.webp">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/tour-dark.webp">
  <img src="docs/img/tour-light.webp" alt="A file is loaded and analyzed: its syntax tree, its table of tokens, its HTML and the page in the browser, with a team, its four members and its projects" width="100%">
</picture>

<sub>From the file to the page. It is a real recording. The addresses of the photos in the example are invented, so here they answer with drawings.</sub>

</div>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/problem-dark.svg"><img src="docs/img/icons/problem-light.svg" alt="" width="26" align="absmiddle"></picture> The problem

JSON is made for programs, and it is uncomfortable for people:

| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/dev-dark.svg"><img src="docs/img/icons/dev-light.svg" alt="" width="36" align="absmiddle"></picture><br>One comma stops it all | <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/check-dark.svg"><img src="docs/img/icons/check-light.svg" alt="" width="36" align="absmiddle"></picture><br>Well written is not correct | <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/window-dark.svg"><img src="docs/img/icons/window-light.svg" alt="" width="36" align="absmiddle"></picture><br>It is hard to read |
|:---:|:---:|:---:|
| One that is missing among a hundred lines leaves the whole file unread, and it is hard to see. | An email without `@` or a 31st of February are valid JSON. A common reader says that all is well. | To find out which tasks a project has, you end up counting braces. |

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/what-dark.svg"><img src="docs/img/icons/what-light.svg" alt="" width="26" align="absmiddle"></picture> What it does

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/en/way-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/en/way-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/en/way-dark.svg">
  <img src="docs/img/en/way-light.svg" alt="The way of a text: the lexer turns it into tokens, the parser into a tree, the semantic check compares it with the schema and the translation writes the HTML. Each of the first three finds its own kind of error" width="100%">
</picture>

1. **It cuts the text into tokens.** It knows 57 kinds: besides texts and numbers, it tells apart dates, URLs, emails and each key of the document.
2. **It puts the tree together** with a grammar of 8 rules.
3. **It checks what the grammar cannot:** required keys, their order, and values such as an age, a date or a position.
4. **It writes a web page** with each team, its members, its projects and a table of tasks.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/install-dark.svg"><img src="docs/img/icons/install-light.svg" alt="" width="26" align="absmiddle"></picture> Installation

<details open>
<summary><b>Windows</b></summary>

1. Download [`analizador-json-windows-x64.zip`](https://github.com/wolkowyski/TPI-SSL-2025/releases/latest/download/analizador-json-windows-x64.zip) and extract it.
2. Double click `parser.exe`, press **Cargar archivo** and choose `ejemplos/equipo_valido.json`.
3. Press **Analizar**.

There is nothing else to install. The programs are not signed, so the first time Windows may ask: *More info*, *Run anyway*.

</details>

<details>
<summary><b>Linux</b></summary>

```bash
curl -LO https://github.com/wolkowyski/TPI-SSL-2025/releases/latest/download/analizador-json-linux-x64.tar.gz
tar xzf analizador-json-linux-x64.tar.gz
cd analizador-json-linux-x64
./parser
```

It needs a 64-bit system with glibc 2.35 or newer: Ubuntu 22.04, Debian 12, Fedora 36 and later.

</details>

<details>
<summary><b>From the source code</b></summary>

With [Python](https://www.python.org/downloads/) 3.10 or newer. On Windows, write `py` instead of `python3`. On Debian and Ubuntu, Tkinter is a package of its own: `sudo apt install python3-tk`.

```bash
git clone https://github.com/wolkowyski/TPI-SSL-2025.git
cd TPI-SSL-2025
python3 -m pip install -r requirements.txt
python3 src/parser.py
```

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/features-dark.svg"><img src="docs/img/icons/features-light.svg" alt="" width="26" align="absmiddle"></picture> Features

### Which line is wrong?

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/fix-phone-dark.webp">
  <source media="(max-width: 600px)" srcset="docs/img/fix-phone-light.webp">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/fix-dark.webp">
  <img src="docs/img/fix-light.webp" alt="A comma is missing between two members. The program says «Línea 27, Columna 9: token inesperado '{'». The comma is written and the next analysis finds no errors" width="100%">
</picture>

The message gives the line, the column and what it found there. Here it did not expect a `{`, because the comma that separates it from the previous member is missing.

### It is well written, but is it right?

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/semantic-phone-dark.webp">
  <source media="(max-width: 600px)" srcset="docs/img/semantic-phone-light.webp">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/semantic-dark.webp">
  <img src="docs/img/semantic-light.webp" alt="Five mistakes in a well written JSON: a key out of order, a position that does not exist, an email without @, a missing key and the 31st of February" width="100%">
</picture>

This file opens in any JSON reader. The program compares it with the schema of the assignment and says where each problem is: `equipos[0].integrantes[2]` is the third member of the first team.

### What did the lexer see?

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/tokens-phone-dark.webp">
  <source media="(max-width: 600px)" srcset="docs/img/tokens-phone-light.webp">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/tokens-dark.webp">
  <img src="docs/img/tokens-light.webp" alt="Table of tokens with their type, value and line: LINK, COLON, URL, COMMA, CARRERA, STRING" width="100%">
</picture>

Each piece of the text, with its type and its line. `https://frre.cvg.utn.edu.ar` is a `URL` and not one more `STRING`, and `link` is the key `LINK`. It helps to understand why the parser refused something.

<details>
<summary><b>The page of the example, whole</b></summary>

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/page-phone.webp">
  <img src="docs/img/page.webp" alt="Page made from the example: the team with its logo, its four members and its two projects, each one with its table of tasks" width="100%">
</picture>

</details>

### And without the window?

<img src="docs/img/table.webp" alt="lexer in a console: the tokens of a file with their line, and at the end an unexpected character on line 9, column 28" width="620">

`lexer` does only the first step, in a console. It ends with code 0 if there are no lexical errors, 1 if there are and 2 if it could not read the file, so a script can use it. Without a file, it opens a menu to choose one or to write the text by hand.

<details>
<summary><b>Its menu</b></summary>

<img src="docs/img/menu.webp" alt="Welcome of lexer: a skull made of letters, the names of the group and a menu with three options" width="620">

</details>

### And also

<table><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/report-dark.svg"><img src="docs/img/icons/report-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Save&nbsp;it</b></td><td>The tree as text, the tokens as CSV and the page as HTML.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/themes-dark.svg"><img src="docs/img/icons/themes-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Light&nbsp;or&nbsp;dark</b></td><td>In the menu <code>Tema</code>. The pictures of this page follow the theme that you use on GitHub.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/keys-dark.svg"><img src="docs/img/icons/keys-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>With&nbsp;the&nbsp;keyboard</b></td><td><code>Ctrl+Tab</code> leaves the text and goes on to the buttons, <code>Space</code> presses them and the arrows change the tab.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/shield-dark.svg"><img src="docs/img/icons/shield-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>A&nbsp;safe&nbsp;page</b></td><td>The values of the file are shown as text: a <code><script></code> written in the JSON does not run.</td></tr></table>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/notes-dark.svg"><img src="docs/img/icons/notes-light.svg" alt="" width="26" align="absmiddle"></picture> The document

```json
{
  "equipos": [
    {
      "nombre_equipo": "The Parsing Dead",
      "identidad_equipo": "https://ejemplo.com/logo.png",
      "carrera": "Ingeniería en Sistemas de Información",
      "asignatura": "Sintaxis y Semántica de los Lenguajes",
      "universidad_regional": "UTN FRRe",
      "alianza_equipo": "Code Avengers",
      "integrantes": [],
      "proyectos": []
    }
  ],
  "version": "1.0.0"
}
```

| Object | Keys, in this order |
|---|---|
| Team | `nombre_equipo` `identidad_equipo` `dirección`? `link`? `carrera` `asignatura` `universidad_regional` `alianza_equipo` `integrantes` `proyectos` |
| `dirección` | `calle` `ciudad` `país`?, in any order |
| Member | `nombre` `edad`? `cargo` `foto` `email` `habilidades` `salario` `activo` |
| Project | `nombre` `estado` `resumen` `tareas` `fecha_inicio`? `fecha_fin`? `video` `conclusion` |
| Task | `nombre` `estado` `resumen`, in any order, and then `fecha_inicio`? `fecha_fin`? |

The ones with a question mark can be missing or be `null`. So can `version` and `firma_digital`, at the end of the document.

- **`cargo`** is one of `Product Analyst`, `Project Manager`, `UX designer`, `Marketing`, `Developer`, `Devops` or `DB admin`.
- **`estado`** is one of `To do`, `In progress`, `Canceled`, `Done` or `On hold`.
- **Dates** are `YYYY-MM-DD` and have to exist. Ages are whole numbers, and decimals have two digits at most.

[`equipo_valido.json`](tests/datos/equipo_valido.json) is a whole document that follows all of it, with invented data.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/how-dark.svg"><img src="docs/img/icons/how-light.svg" alt="" width="26" align="absmiddle"></picture> How it works

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/en/grammar-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/en/grammar-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/en/grammar-dark.svg">
  <img src="docs/img/en/grammar-light.svg" alt="The syntax tree of a small document, with the 8 rules of the grammar and the order in which the parser applies them: 13 steps, from the key up to json" width="100%">
</picture>

The rules are in [`src/parser.py`](src/parser.py), written in the comment of each function, as PLY asks. They are the rules of any JSON, except that a key has to be one of the 31 that the assignment names: a misspelled key is already a syntax error.

<details>
<summary><b>Why the schema is not in the grammar</b></summary>

The [report](doc/Documentaci%C3%B3n-Informe%20%28Segunda%20Entrega%29%202025.pdf) describes a grammar with one rule for each object: a team is its ten keys in a fixed order. It is exact, but the parser would answer «unexpected token» to any difference. With general rules, the file still becomes a tree, and the semantic check can say what is missing, where, and which order it expected. It also finds several mistakes at once. The parser cannot: what it says after the first one is often a consequence of it.

</details>

<details>
<summary><b>How the code is organized</b></summary>

| File in `src/` | What it does |
|---|---|
| [`lexer.py`](src/lexer.py) | The tokens and their regular expressions, and the console version |
| [`parser.py`](src/parser.py) | The grammar, and `analizar_texto()`, which goes through the four steps |
| [`semantica.py`](src/semantica.py) | The schema and its check |
| [`traduccion.py`](src/traduccion.py) | The tree as text and as HTML |
| [`interfaz.py`](src/interfaz.py) | The window. It only shows what `analizar_texto()` returns |
| [`parser_variante.py`](src/parser_variante.py) | A working copy that was next to what we handed in. It is not in the programs |

Each key of the tree remembers the line where the parser found it. That is how an error gives its real line, even if the same key appears a hundred times.

The code and its comments are in Spanish.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/limits-dark.svg"><img src="docs/img/icons/limits-light.svg" alt="" width="26" align="absmiddle"></picture> Limits

- **The files in `jsons/JSON correctos` give semantic errors.** We wrote them before the schema was final, with keys such as `nombre` instead of `nombre_equipo`. They are as we handed them in. `src/ejemplo.html` was made by the working copy, too.
- **It is not a full JSON reader.** An empty object `{}`, negative numbers and exponents such as `1e5` are errors, and `\n` or `\u00f1` are shown as they are written.
- **Only the first syntax error is shown.** The next ones are often a consequence of it.
- **`alianza_equipo` is checked but not shown** on the page, and `foto` and `identidad_equipo` accept any text.
- **Around 1,000 nested levels** is the most it can go through. Beyond that, it says so.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/dev-dark.svg"><img src="docs/img/icons/dev-light.svg" alt="" width="26" align="absmiddle"></picture> Contributing

```bash
python3 -m pip install -r requirements.txt
python3 -m unittest discover -s tests
```

They are 36 tests and take about a second. They use the same function as the **Analizar** button, on the group's files, on each rule of the schema and on documents of any shape, and they also press the buttons of the window. GitHub Actions runs them on Windows and Linux with each change, builds both programs and opens them.

<details>
<summary><b>Build the programs</b></summary>

```bash
python3 -m pip install -r requirements-empaquetado.txt
python3 empaquetar.py
```

It makes `parser` and `lexer` with PyInstaller and leaves the package in `dist/`. Each system builds its own.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/report-dark.svg"><img src="docs/img/icons/report-light.svg" alt="" width="26" align="absmiddle"></picture> The group

**The Parsing Dead** made it as the final project of *Sintaxis y Semántica de los Lenguajes* (Syntax and Semantics of Languages), Information Systems Engineering, UTN Facultad Regional Resistencia, 2025. We are Oriana Belén Aguilar, Gustavo Félix Fernández Calvi, Romina Alejandra Sánchez and [Braian Leonel Wolkowyski](https://github.com/wolkowyski).

What we handed in is in [version 1.0](https://github.com/wolkowyski/TPI-SSL-2025/releases/tag/v1.0), with its [report](doc/Documentaci%C3%B3n-Informe%20%28Segunda%20Entrega%29%202025.pdf), its [guide](doc/Gu%C3%ADa%20-%20Forma%20de%20ejecutar%20el%20programa.docx) and a [video](https://www.youtube.com/watch?v=rjWqTkp1tE8) that shows it working, all in Spanish.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/license-dark.svg"><img src="docs/img/icons/license-light.svg" alt="" width="26" align="absmiddle"></picture> License

[MIT](LICENSE) © 2025 the four members of The Parsing Dead. The programs include [PLY](https://github.com/dabeaz/ply), [colorama](https://github.com/tartley/colorama), Python and Tcl/Tk, whose licenses come with the download.
