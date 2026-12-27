<div align="center">

<img src="docs/img/logo.svg" alt="La mano roja de The Parsing Dead entre llaves, leída pedazo por pedazo" width="130">

# TPI SSL 2025

**Un lector de JSON que dice qué está mal, en qué línea, y convierte el resto en una página web.**

Lee archivos que describen equipos de trabajo: sus integrantes, proyectos y tareas.<br>El lexer y el parser están hechos con PLY. Funciona en Windows y en Linux.

<a href="https://github.com/wolkowyski/TPI-SSL-2025/releases/latest/download/analizador-json-windows-x64.zip"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/es/download-windows-dark.svg"><img src="docs/img/es/download-windows-light.svg" alt="Descargar para Windows" height="46"></picture></a>
<a href="https://github.com/wolkowyski/TPI-SSL-2025/releases/latest/download/analizador-json-linux-x64.tar.gz"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/es/download-linux-dark.svg"><img src="docs/img/es/download-linux-light.svg" alt="Descargar para Linux" height="46"></picture></a>

<a href="https://github.com/wolkowyski/TPI-SSL-2025/releases/latest"><img src="https://img.shields.io/github/v/release/wolkowyski/TPI-SSL-2025?style=flat-square&color=1565C0&label=versi%C3%B3n" alt="versión"></a>
<a href="https://github.com/wolkowyski/TPI-SSL-2025/actions/workflows/tests.yml"><img src="https://img.shields.io/github/actions/workflow/status/wolkowyski/TPI-SSL-2025/tests.yml?branch=main&style=flat-square&label=tests" alt="tests"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/licencia-MIT-6e7681?style=flat-square" alt="licencia: MIT"></a>

<img src="https://img.shields.io/badge/Python%203.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+">
<a href="https://github.com/dabeaz/ply"><img src="https://img.shields.io/badge/PLY-lex%20%2B%20yacc-B3201B?style=flat-square" alt="PLY: lex + yacc"></a>
<img src="https://img.shields.io/badge/Tkinter-6e7681?style=flat-square" alt="Tkinter">

[English](README.md) · **Español**

[El problema](#-el-problema) &nbsp;·&nbsp;
[Qué hace](#-qué-hace) &nbsp;·&nbsp;
[Instalación](#-instalación) &nbsp;·&nbsp;
[Funciones](#-funciones) &nbsp;·&nbsp;
[El documento](#-el-documento) &nbsp;·&nbsp;
[Cómo funciona](#-cómo-funciona) &nbsp;·&nbsp;
[Límites](#-límites) &nbsp;·&nbsp;
[El grupo](#-el-grupo)

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/tour-phone-dark.webp">
  <source media="(max-width: 600px)" srcset="docs/img/tour-phone-light.webp">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/tour-dark.webp">
  <img src="docs/img/tour-light.webp" alt="Se carga un archivo y se analiza: su árbol sintáctico, su tabla de tokens, su HTML y la página en el navegador, con un equipo, sus cuatro integrantes y sus proyectos" width="100%">
</picture>

<sub>Del archivo a la página. Es una grabación real. Las direcciones de las fotos del ejemplo son inventadas, así que acá responden con dibujos.</sub>

</div>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/problem-dark.svg"><img src="docs/img/icons/problem-light.svg" alt="" width="26" align="absmiddle"></picture> El problema

JSON está hecho para los programas, y para las personas es incómodo:

| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/dev-dark.svg"><img src="docs/img/icons/dev-light.svg" alt="" width="36" align="absmiddle"></picture><br>Una coma frena todo | <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/check-dark.svg"><img src="docs/img/icons/check-light.svg" alt="" width="36" align="absmiddle"></picture><br>Bien escrito no es correcto | <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/window-dark.svg"><img src="docs/img/icons/window-light.svg" alt="" width="36" align="absmiddle"></picture><br>Cuesta leerlo |
|:---:|:---:|:---:|
| Si falta una entre cien líneas, el archivo entero queda sin leer, y cuesta verla. | Un email sin `@` o un 31 de febrero son JSON válido. Un lector común dice que está todo bien. | Para saber qué tareas tiene un proyecto, terminás contando llaves. |

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/what-dark.svg"><img src="docs/img/icons/what-light.svg" alt="" width="26" align="absmiddle"></picture> Qué hace

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/es/way-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/es/way-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/es/way-dark.svg">
  <img src="docs/img/es/way-light.svg" alt="El camino de un texto: el lexer lo convierte en tokens, el parser en un árbol, la semántica lo compara con el esquema y la traducción escribe el HTML. Cada una de las tres primeras encuentra su propio tipo de error" width="100%">
</picture>

1. **Corta el texto en tokens.** Conoce 57 tipos: además de textos y números, distingue fechas, URLs, emails y cada clave del documento.
2. **Arma el árbol** con una gramática de 8 reglas.
3. **Controla lo que la gramática no puede:** claves obligatorias, su orden, y valores como una edad, una fecha o un cargo.
4. **Escribe una página web** con cada equipo, sus integrantes, sus proyectos y una tabla de tareas.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/install-dark.svg"><img src="docs/img/icons/install-light.svg" alt="" width="26" align="absmiddle"></picture> Instalación

<details open>
<summary><b>Windows</b></summary>

1. Descargá [`analizador-json-windows-x64.zip`](https://github.com/wolkowyski/TPI-SSL-2025/releases/latest/download/analizador-json-windows-x64.zip) y descomprimilo.
2. Hacé doble clic en `parser.exe`, tocá **Cargar archivo** y elegí `ejemplos/equipo_valido.json`.
3. Tocá **Analizar**.

No hay que instalar nada más. Los programas no están firmados, así que la primera vez Windows puede preguntar: *Más información*, *Ejecutar de todas formas*.

</details>

<details>
<summary><b>Linux</b></summary>

```bash
curl -LO https://github.com/wolkowyski/TPI-SSL-2025/releases/latest/download/analizador-json-linux-x64.tar.gz
tar xzf analizador-json-linux-x64.tar.gz
cd analizador-json-linux-x64
./parser
```

Necesita un sistema de 64 bits con glibc 2.35 o más nueva: Ubuntu 22.04, Debian 12, Fedora 36 en adelante.

</details>

<details>
<summary><b>Desde el código fuente</b></summary>

Con [Python](https://www.python.org/downloads/) 3.10 o más nuevo. En Windows, escribí `py` en lugar de `python3`. En Debian y Ubuntu, Tkinter es un paquete aparte: `sudo apt install python3-tk`.

```bash
git clone https://github.com/wolkowyski/TPI-SSL-2025.git
cd TPI-SSL-2025
python3 -m pip install -r requirements.txt
python3 src/parser.py
```

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/features-dark.svg"><img src="docs/img/icons/features-light.svg" alt="" width="26" align="absmiddle"></picture> Funciones

### ¿Qué línea está mal?

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/fix-phone-dark.webp">
  <source media="(max-width: 600px)" srcset="docs/img/fix-phone-light.webp">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/fix-dark.webp">
  <img src="docs/img/fix-light.webp" alt="Falta una coma entre dos integrantes. El programa dice «Línea 27, Columna 9: token inesperado '{'». Se escribe la coma y el análisis siguiente no encuentra errores" width="100%">
</picture>

El mensaje da la línea, la columna y lo que encontró ahí. Acá no esperaba una `{`, porque falta la coma que la separa del integrante anterior.

### Está bien escrito, pero ¿está bien?

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/semantic-phone-dark.webp">
  <source media="(max-width: 600px)" srcset="docs/img/semantic-phone-light.webp">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/semantic-dark.webp">
  <img src="docs/img/semantic-light.webp" alt="Cinco errores en un JSON bien escrito: una clave fuera de orden, un cargo que no existe, un email sin @, una clave que falta y el 31 de febrero" width="100%">
</picture>

Este archivo se abre en cualquier lector de JSON. El programa lo compara con el esquema de la consigna y dice dónde está cada problema: `equipos[0].integrantes[2]` es el tercer integrante del primer equipo.

### ¿Qué vio el lexer?

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/tokens-phone-dark.webp">
  <source media="(max-width: 600px)" srcset="docs/img/tokens-phone-light.webp">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/tokens-dark.webp">
  <img src="docs/img/tokens-light.webp" alt="Tabla de tokens con su tipo, su valor y su línea: LINK, COLON, URL, COMMA, CARRERA, STRING" width="100%">
</picture>

Cada pedazo del texto, con su tipo y su línea. `https://frre.cvg.utn.edu.ar` es una `URL` y no un `STRING` más, y `link` es la clave `LINK`. Sirve para entender por qué el parser rechazó algo.

<details>
<summary><b>La página del ejemplo, entera</b></summary>

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/page-phone.webp">
  <img src="docs/img/page.webp" alt="Página hecha a partir del ejemplo: el equipo con su logo, sus cuatro integrantes y sus dos proyectos, cada uno con su tabla de tareas" width="100%">
</picture>

</details>

### ¿Y sin la ventana?

<img src="docs/img/table.webp" alt="lexer en una consola: los tokens de un archivo con su línea, y al final un carácter inesperado en la línea 9, columna 28" width="620">

`lexer` hace solo el primer paso, en una consola. Termina con código 0 si no hay errores léxicos, 1 si los hay y 2 si no pudo leer el archivo, así que un script lo puede usar. Sin un archivo, abre un menú para elegir uno o escribir el texto a mano.

<details>
<summary><b>Su menú</b></summary>

<img src="docs/img/menu.webp" alt="Bienvenida de lexer: una calavera hecha con letras, los nombres del grupo y un menú con tres opciones" width="620">

</details>

### Y además

<table><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/report-dark.svg"><img src="docs/img/icons/report-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Guardarlo</b></td><td>El árbol como texto, los tokens como CSV y la página como HTML.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/themes-dark.svg"><img src="docs/img/icons/themes-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Claro&nbsp;u&nbsp;oscuro</b></td><td>En el menú <code>Tema</code>. Las imágenes de esta página siguen el tema que usás en GitHub.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/keys-dark.svg"><img src="docs/img/icons/keys-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Con&nbsp;el&nbsp;teclado</b></td><td><code>Ctrl+Tab</code> sale del texto y pasa a los botones, <code>Espacio</code> los aprieta y las flechas cambian la pestaña.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/shield-dark.svg"><img src="docs/img/icons/shield-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Una&nbsp;página&nbsp;segura</b></td><td>Los valores del archivo se muestran como texto: un <code><script></code> escrito en el JSON no se ejecuta.</td></tr></table>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/notes-dark.svg"><img src="docs/img/icons/notes-light.svg" alt="" width="26" align="absmiddle"></picture> El documento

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

| Objeto | Claves, en este orden |
|---|---|
| Equipo | `nombre_equipo` `identidad_equipo` `dirección`? `link`? `carrera` `asignatura` `universidad_regional` `alianza_equipo` `integrantes` `proyectos` |
| `dirección` | `calle` `ciudad` `país`?, en cualquier orden |
| Integrante | `nombre` `edad`? `cargo` `foto` `email` `habilidades` `salario` `activo` |
| Proyecto | `nombre` `estado` `resumen` `tareas` `fecha_inicio`? `fecha_fin`? `video` `conclusion` |
| Tarea | `nombre` `estado` `resumen`, en cualquier orden, y después `fecha_inicio`? `fecha_fin`? |

Las que tienen un signo de pregunta pueden faltar o ser `null`. También `version` y `firma_digital`, al final del documento.

- **`cargo`** es uno de `Product Analyst`, `Project Manager`, `UX designer`, `Marketing`, `Developer`, `Devops` o `DB admin`.
- **`estado`** es uno de `To do`, `In progress`, `Canceled`, `Done` u `On hold`.
- **Las fechas** son `AAAA-MM-DD` y tienen que existir. Las edades son números enteros, y los decimales tienen dos cifras como máximo.

[`equipo_valido.json`](tests/datos/equipo_valido.json) es un documento entero que cumple todo, con datos inventados.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/how-dark.svg"><img src="docs/img/icons/how-light.svg" alt="" width="26" align="absmiddle"></picture> Cómo funciona

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/es/grammar-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/es/grammar-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/es/grammar-dark.svg">
  <img src="docs/img/es/grammar-light.svg" alt="El árbol sintáctico de un documento chico, con las 8 reglas de la gramática y el orden en que las aplica el parser: 13 pasos, de la clave hasta json" width="100%">
</picture>

Las reglas están en [`src/parser.py`](src/parser.py), escritas en el comentario de cada función, como pide PLY. Son las de cualquier JSON, salvo que una clave tiene que ser una de las 31 que nombra la consigna: una clave mal escrita ya es un error sintáctico.

<details>
<summary><b>Por qué el esquema no está en la gramática</b></summary>

El [informe](doc/Documentaci%C3%B3n-Informe%20%28Segunda%20Entrega%29%202025.pdf) describe una gramática con una regla por objeto: un equipo son sus diez claves en un orden fijo. Es exacta, pero ante cualquier diferencia el parser contestaría «token inesperado». Con reglas generales, el archivo igual se convierte en un árbol, y la semántica puede decir qué falta, dónde, y qué orden esperaba. Además encuentra varios errores juntos. El parser no puede: lo que dice después del primero suele ser consecuencia de ese.

</details>

<details>
<summary><b>Cómo está organizado el código</b></summary>

| Archivo en `src/` | Qué hace |
|---|---|
| [`lexer.py`](src/lexer.py) | Los tokens y sus expresiones regulares, y la versión de consola |
| [`parser.py`](src/parser.py) | La gramática, y `analizar_texto()`, que recorre los cuatro pasos |
| [`semantica.py`](src/semantica.py) | El esquema y su control |
| [`traduccion.py`](src/traduccion.py) | El árbol como texto y como HTML |
| [`interfaz.py`](src/interfaz.py) | La ventana. Solo muestra lo que devuelve `analizar_texto()` |
| [`parser_variante.py`](src/parser_variante.py) | Una copia de trabajo que quedó junto a la entrega. No está en los programas |

Cada clave del árbol recuerda la línea en la que la encontró el parser. Por eso un error da su línea real, aunque la misma clave aparezca cien veces.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/limits-dark.svg"><img src="docs/img/icons/limits-light.svg" alt="" width="26" align="absmiddle"></picture> Límites

- **Los archivos de `jsons/JSON correctos` dan errores semánticos.** Los escribimos antes de cerrar el esquema, con claves como `nombre` en lugar de `nombre_equipo`. Están como los entregamos. También `src/ejemplo.html`, que se hizo con la copia de trabajo.
- **No es un lector de JSON completo.** Un objeto vacío `{}`, los números negativos y los exponentes como `1e5` son errores, y `\n` o `\u00f1` se muestran como están escritos.
- **Solo se muestra el primer error sintáctico.** Los siguientes suelen ser consecuencia de ese.
- **`alianza_equipo` se controla pero no se muestra** en la página, y `foto` e `identidad_equipo` aceptan cualquier texto.
- **Unos 1.000 niveles anidados** es lo máximo que puede recorrer. Si hay más, lo dice.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/dev-dark.svg"><img src="docs/img/icons/dev-light.svg" alt="" width="26" align="absmiddle"></picture> Contribuir

```bash
python3 -m pip install -r requirements.txt
python3 -m unittest discover -s tests
```

Son 36 pruebas y tardan un segundo. Usan la misma función que el botón **Analizar**, con los archivos del grupo, con cada regla del esquema y con documentos de cualquier forma, y también aprietan los botones de la ventana. GitHub Actions las corre en Windows y en Linux con cada cambio, arma los dos programas y los abre.

<details>
<summary><b>Armar los programas</b></summary>

```bash
python3 -m pip install -r requirements-empaquetado.txt
python3 empaquetar.py
```

Arma `parser` y `lexer` con PyInstaller y deja el paquete en `dist/`. Cada sistema arma el suyo.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/report-dark.svg"><img src="docs/img/icons/report-light.svg" alt="" width="26" align="absmiddle"></picture> El grupo

**The Parsing Dead** lo hizo como trabajo integrador de *Sintaxis y Semántica de los Lenguajes*, Ingeniería en Sistemas de Información, UTN Facultad Regional Resistencia, 2025. Somos Oriana Belén Aguilar, Gustavo Félix Fernández Calvi, Romina Alejandra Sánchez y [Braian Leonel Wolkowyski](https://github.com/wolkowyski).

Lo que entregamos está en la [versión 1.0](https://github.com/wolkowyski/TPI-SSL-2025/releases/tag/v1.0), con su [informe](doc/Documentaci%C3%B3n-Informe%20%28Segunda%20Entrega%29%202025.pdf), su [guía](doc/Gu%C3%ADa%20-%20Forma%20de%20ejecutar%20el%20programa.docx) y un [video](https://www.youtube.com/watch?v=rjWqTkp1tE8) que lo muestra funcionando.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/license-dark.svg"><img src="docs/img/icons/license-light.svg" alt="" width="26" align="absmiddle"></picture> Licencia

[MIT](LICENSE) © 2025 los cuatro integrantes de The Parsing Dead. Los programas incluyen [PLY](https://github.com/dabeaz/ply), [colorama](https://github.com/tartley/colorama), Python y Tcl/Tk, y sus licencias vienen con la descarga.
