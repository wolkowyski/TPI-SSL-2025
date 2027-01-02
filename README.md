<div align="center">

<h1 align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/name-dark.svg"><img src="docs/img/name-light.svg" alt="The Parsing Dead · TPI SSL 2025" height="165"></picture></h1>

### Where is the mistake in this JSON?

Line 27, column 9.<br>It reads files that describe work teams, says where the mistake is and turns them into a web page.

<a href="https://github.com/wolkowyski/TPI-SSL-2025/releases/latest/download/analizador-json-windows-x64.zip"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/en/get-windows-dark.svg"><img src="docs/img/en/get-windows-light.svg" alt="Download for Windows" height="46"></picture></a>
<a href="https://github.com/wolkowyski/TPI-SSL-2025/releases/latest/download/analizador-json-linux-x64.tar.gz"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/en/get-linux-dark.svg"><img src="docs/img/en/get-linux-light.svg" alt="Download for Linux" height="46"></picture></a>

Nothing to install. It knows 57 kinds of token, has a grammar of 8 rules and passes 36 tests.<br>The [report](doc/Documentaci%C3%B3n-Informe%20%28Segunda%20Entrega%29%202025.pdf) and a [video](https://www.youtube.com/watch?v=rjWqTkp1tE8) of the group are in Spanish, like the program.

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/stack/python-dark.svg"><img src="docs/img/stack/python-light.svg" alt="Python" height="34"></picture>
<a href="https://github.com/dabeaz/ply"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/stack/ply-dark.svg"><img src="docs/img/stack/ply-light.svg" alt="PLY" height="34"></picture></a>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/stack/tkinter-dark.svg"><img src="docs/img/stack/tkinter-light.svg" alt="Tkinter" height="34"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/stack/html5-dark.svg"><img src="docs/img/stack/html5-light.svg" alt="HTML" height="34"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/stack/pyinstaller-dark.svg"><img src="docs/img/stack/pyinstaller-light.svg" alt="PyInstaller" height="34"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/stack/githubactions-dark.svg"><img src="docs/img/stack/githubactions-light.svg" alt="GitHub Actions" height="34"></picture>

<a href="https://github.com/wolkowyski/TPI-SSL-2025/actions/workflows/tests.yml"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/en/tests-dark.svg"><img src="docs/img/en/tests-light.svg" alt="Tests" height="34"></picture></a>
<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/en/license-dark.svg"><img src="docs/img/en/license-light.svg" alt="MIT license" height="34"></picture></a>

**English** · [Español](README.es.md)

</div>

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/fix-phone-dark.webp">
  <source media="(max-width: 600px)" srcset="docs/img/fix-phone-light.webp">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/fix-dark.webp">
  <img src="docs/img/fix-light.webp" alt="The program says «Línea 27, Columna 9: token inesperado '{'». A mark points at that line, and another one at the comma that is missing just before. The comma is written and the next analysis finds no errors" width="100%">
</picture>

<p align="center"><sub>A real recording. The program gives the line; the blue marks were added to show where it is.</sub></p>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/problem-dark.svg"><img src="docs/img/icons/problem-light.svg" alt="" width="26" align="absmiddle"></picture> One missing comma

One comma missing among a hundred lines leaves the whole file unread, and it is hard to see. Here it is missing at the end of line 26, so the parser goes on to line 27 and finds a `{` that it did not expect. The message gives the line, the column and what was there.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/what-dark.svg"><img src="docs/img/icons/what-light.svg" alt="" width="26" align="absmiddle"></picture> From the file to the page, in four stages

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/en/stages-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/en/stages-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/en/stages-dark.svg">
  <img src="docs/img/en/stages-light.svg" alt="Line 19 of the file, a member's age, goes through the four stages of the program: lexer, parser, semantic check and translation. Each of the first three finds its own kind of error, and all of them go in one list at the beginning of the page" width="100%">
</picture>

<table><tr><td width="170"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/dev-dark.svg"><img src="docs/img/icons/dev-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Lexer</b></td><td>Cuts the text into tokens. Besides texts and numbers, it tells apart dates, URLs, emails and each key of the document.</td></tr><tr><td width="170"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/branch-dark.svg"><img src="docs/img/icons/branch-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Parser</b></td><td>Puts the tree together with the rules of the grammar.</td></tr><tr><td width="170"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/check-dark.svg"><img src="docs/img/icons/check-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Semantic&nbsp;check</b></td><td>Looks at what the grammar cannot: required keys, their order, and values such as an age, a date or a position.</td></tr><tr><td width="170"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/report-dark.svg"><img src="docs/img/icons/report-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Translation</b></td><td>Writes a page with each team, its members, its projects and a table of tasks. If there are errors, the page starts with them.</td></tr></table>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/install-dark.svg"><img src="docs/img/icons/install-light.svg" alt="" width="26" align="absmiddle"></picture> Open it on Windows or Linux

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

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/features-dark.svg"><img src="docs/img/icons/features-light.svg" alt="" width="26" align="absmiddle"></picture> Four questions about a file

### It is well written, but is it right?

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/semantic-phone-dark.webp">
  <source media="(max-width: 600px)" srcset="docs/img/semantic-phone-light.webp">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/semantic-dark.webp">
  <img src="docs/img/semantic-light.webp" alt="Five mistakes in a well written JSON: a key out of order, a position that does not exist, an email without @, a missing key and the 31st of February" width="100%">
</picture>

For any JSON reader this file is fine: an email without `@` and a 31st of February are valid JSON. The program compares it with the schema of the assignment and says where each problem is. `equipos[0].integrantes[2]` is the third member of the first team.

### And if nothing is wrong?

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/tour-phone-dark.webp">
  <source media="(max-width: 600px)" srcset="docs/img/tour-phone-light.webp">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/tour-dark.webp">
  <img src="docs/img/tour-light.webp" alt="A file is loaded and analyzed: its syntax tree, its table of tokens, its HTML and the page in the browser, with a team, its four members and its projects" width="100%">
</picture>

You get the page, so nobody has to count braces to find out which tasks a project has. This is a real recording. The addresses of the photos in the example are invented, so here they answer with drawings.

<details>
<summary><b>The whole page</b></summary>

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/page-phone.webp">
  <img src="docs/img/page.webp" alt="Page made from the example: the team with its logo, its four members and its two projects, each one with its table of tasks" width="100%">
</picture>

</details>

### What did the lexer see?

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/tokens-phone-dark.webp">
  <source media="(max-width: 600px)" srcset="docs/img/tokens-phone-light.webp">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/tokens-dark.webp">
  <img src="docs/img/tokens-light.webp" alt="Table of tokens with their type, value and line: LINK, COLON, URL, COMMA, CARRERA, STRING" width="100%">
</picture>

Each piece of the text, with its type and its line. `https://frre.cvg.utn.edu.ar` is a `URL` and not one more `STRING`, and `link` is the key `LINK`. It helps to understand why the parser refused something.

### And without the window?

<img src="docs/img/table.webp" alt="lexer in a console: the tokens of a file with their line, and at the end an unexpected character on line 9, column 28" width="620">

`lexer` does only the first step, in a console. It ends with code 0 if there are no lexical errors, 1 if there are and 2 if it could not read the file, so a script can use it. Without a file, it opens a menu to choose one or to write the text by hand.

<details>
<summary><b>Its menu</b></summary>

<img src="docs/img/menu.webp" alt="Welcome of lexer: a skull made of letters, the names of the group and a menu with three options" width="620">

</details>

### And also

<table><tr><td width="190"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/report-dark.svg"><img src="docs/img/icons/report-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Save&nbsp;it</b></td><td>The tree as text, the tokens as CSV and the page as HTML.</td></tr><tr><td width="190"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/themes-dark.svg"><img src="docs/img/icons/themes-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Light&nbsp;or&nbsp;dark</b></td><td>In the menu <code>Tema</code>. The pictures of this page follow the theme that you use on GitHub.</td></tr><tr><td width="190"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/keys-dark.svg"><img src="docs/img/icons/keys-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>With&nbsp;the&nbsp;keyboard</b></td><td><code>Ctrl+Tab</code> leaves the text and goes on to the buttons, <code>Space</code> presses them and the arrows change the tab.</td></tr><tr><td width="190"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/shield-dark.svg"><img src="docs/img/icons/shield-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>A&nbsp;safe&nbsp;page</b></td><td>The values of the file are shown as text: a <code><script></code> written in the JSON does not run.</td></tr></table>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/notes-dark.svg"><img src="docs/img/icons/notes-light.svg" alt="" width="26" align="absmiddle"></picture> How a team is written

The assignment gives 31 keys, the order of most of them and the values that some accept. [`equipo_valido.json`](tests/datos/equipo_valido.json) is a whole document that follows all of it, with invented data.

<details>
<summary><b>The keys, their order and their values</b></summary>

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

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/how-dark.svg"><img src="docs/img/icons/how-light.svg" alt="" width="26" align="absmiddle"></picture> Eight rules and a tree

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/en/grammar-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/en/grammar-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/en/grammar-dark.svg">
  <img src="docs/img/en/grammar-light.svg" alt="The syntax tree of a small document next to the 8 rules of the grammar. The parser puts it together in 13 steps, from the first key up to json. At each one, a frame marks the new node, its rule and the piece of the text that it stands for" width="100%">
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

Each key of the tree remembers the line where the parser found it. That is how an error gives its real line, even if the same key appears a hundred times.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/limits-dark.svg"><img src="docs/img/icons/limits-light.svg" alt="" width="26" align="absmiddle"></picture> Limits

- **The files in `jsons/JSON correctos` give semantic errors.** We wrote them before the schema was final, with keys such as `nombre` instead of `nombre_equipo`. They are as we handed them in.
- **It is not a full JSON reader.** An empty object `{}`, negative numbers and exponents such as `1e5` are errors, and `\n` or `\u00f1` are shown as they are written.
- **Only the first syntax error is shown.** The next ones are often a consequence of it.
- **`foto` and `identidad_equipo` accept any text.** Only `link` and `video` have to be web addresses.
- **Around 1,000 nested levels** is the most it can go through. Beyond that, it says so.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/dev-dark.svg"><img src="docs/img/icons/dev-light.svg" alt="" width="26" align="absmiddle"></picture> Contributing

The code is in Spanish, like the assignment. If you find a file that it reads badly, [open an issue](https://github.com/wolkowyski/TPI-SSL-2025/issues) with the piece that fails.

<details>
<summary><b>Run the tests and build the programs</b></summary>

```bash
python3 -m pip install -r requirements.txt
python3 -m unittest discover -s tests
```

They are 36 tests and take about a second. They use the same function as the **Analizar** button, on the group's files, on each rule of the schema and on documents of any shape, and they also press the buttons of the window. GitHub Actions runs them on Windows and Linux with each change, builds both programs and opens them.

```bash
python3 -m pip install -r requirements-empaquetado.txt
python3 empaquetar.py
```

It makes `parser` and `lexer` with PyInstaller and leaves the package in `dist/`. Each system builds its own.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/report-dark.svg"><img src="docs/img/icons/report-light.svg" alt="" width="26" align="absmiddle"></picture> The group

**The Parsing Dead** made it as the final project of *Sintaxis y Semántica de los Lenguajes* (Syntax and Semantics of Languages), Information Systems Engineering, UTN Facultad Regional Resistencia, 2025. We are Oriana Belén Aguilar, Gustavo Félix Fernández Calvi, Romina Alejandra Sánchez and [Braian Leonel Wolkowyski](https://github.com/wolkowyski).

What we handed in is in [version 1.0](https://github.com/wolkowyski/TPI-SSL-2025/releases/tag/v1.0), with its [report](doc/Documentaci%C3%B3n-Informe%20%28Segunda%20Entrega%29%202025.pdf), its [guide](doc/Gu%C3%ADa%20-%20Forma%20de%20ejecutar%20el%20programa.docx) and a [video](https://www.youtube.com/watch?v=rjWqTkp1tE8) that shows it working, all in Spanish.

[TPI-SSL-2024](https://github.com/wolkowyski/TPI-SSL-2024), from the year before and with another group, does it the other way: the order of the keys is in its grammar, so a key out of place is a syntax error. Here any order becomes a tree, and the check that comes later finds several mistakes at once.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/license-dark.svg"><img src="docs/img/icons/license-light.svg" alt="" width="26" align="absmiddle"></picture> License

[MIT](LICENSE) © 2025 the four members of The Parsing Dead. The programs include [PLY](https://github.com/dabeaz/ply), [colorama](https://github.com/tartley/colorama), Python and Tcl/Tk, whose licenses come with the download.
