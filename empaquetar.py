"""Arma el paquete que se descarga de Releases, para el sistema en el que corre.

    python -m pip install -r requirements-empaquetado.txt
    python empaquetar.py          (queda en dist/)

PyInstaller no compila para otro sistema: el de Windows se arma en Windows y el
de Linux en Linux. El nombre no lleva la versión, así el botón del README baja
siempre la última:

    analizador-json-windows-x64/      (.zip; el de Linux, .tar.gz)
    |-- parser(.exe)      la ventana
    |-- lexer(.exe)       el analizador léxico de consola
    |-- ejemplos/         un JSON válido y otro con errores, para probar
    `-- LEEME.txt, LICENSE.txt, TERCEROS.txt
"""
import shutil
import subprocess
import sys
import sysconfig
from importlib import metadata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
WINDOWS = sys.platform == "win32"
EXE = ".exe" if WINDOWS else ""
NOMBRE = f"analizador-json-{'windows' if WINDOWS else 'linux'}-x64"
EJEMPLOS = {
    "tests/datos/equipo_valido.json": "equipo_valido.json",
    "jsons/JSON test con errores/prueba 1 (error sintaxis).json": "falta_una_coma.json",
}
PAQUETES_DE_LINUX = (
    "libtcl8.6", "libtk8.6", "libx11-6", "libxau6", "libxdmcp6", "libxext6", "libxft2", "libxrender1", "libxss1",
    "libfontconfig1", "libfreetype6", "libpng16-16", "libexpat1", "libbrotli1", "libbsd0", "libmd0", "libbz2-1.0",
    "libffi8", "liblzma5", "libssl3", "libuuid1", "libzstd1", "zlib1g",
)
LEEME = f"""ANALIZADOR JSON - THE PARSING DEAD
Trabajo Práctico Integrador de Sintaxis y Semántica de los Lenguajes, UTN FRRe 2025

parser{EXE}   La ventana: cargá un .json (hay dos en ejemplos/) y tocá Analizar.
lexer{EXE}    El analizador léxico de consola. Solo, abre un menú; con un archivo,
{' ' * len(EXE)}          muestra sus tokens:   {'' if WINDOWS else './'}lexer{EXE} ejemplos/equipo_valido.json

No hace falta instalar nada.{' No están firmados: Windows puede avisar al abrirlos.' if WINDOWS else ''}

https://github.com/wolkowyski/TPI-SSL-2025
"""


def licencia_de_ply():
    """PLY trae su licencia solo en el comentario del principio de sus archivos."""
    import ply.lex
    lineas = Path(ply.lex.__file__).read_text(encoding="utf-8").splitlines()
    fin = next(i for i, linea in enumerate(lineas) if not linea.startswith("#"))
    return "\n".join(linea.lstrip("# ") for linea in lineas[:fin])


def terceros():
    """Las licencias de lo que va adentro de los ejecutables, que piden viajar con él."""
    python = [Path(sys.base_prefix) / "LICENSE.txt", Path(sysconfig.get_path("stdlib")) / "LICENSE.txt"]
    partes = [
        ("Python " + sys.version.split()[0], next(p for p in python if p.is_file()).read_text(encoding="utf-8")),
        ("PLY " + metadata.version("ply"), licencia_de_ply()),
    ]
    colorama = next(f for f in metadata.files("colorama") if f.name.startswith("LICENSE"))
    partes.append(("colorama " + metadata.version("colorama"), colorama.locate().read_text(encoding="utf-8")))
    # En Windows, la de Tcl/Tk ya está dentro de la de Python. En Linux se suman
    # las bibliotecas del sistema que PyInstaller copia
    for paquete in () if WINDOWS else PAQUETES_DE_LINUX:
        texto = Path(f"/usr/share/doc/{paquete}/copyright")
        if texto.is_file():
            partes.append((paquete, texto.read_text(encoding="utf-8")))
    linea = "=" * 78
    return "\n\n".join(f"{linea}\n{titulo}\n{linea}\n\n{texto.strip()}" for titulo, texto in partes) + "\n"


def main():
    for programa in ("parser", "lexer"):
        subprocess.run([sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", "--log-level=WARN", f"{programa}.spec"],
                       cwd=RAIZ / "src", check=True)
    carpeta = RAIZ / "dist" / NOMBRE
    shutil.rmtree(carpeta, ignore_errors=True)
    (carpeta / "ejemplos").mkdir(parents=True)
    for programa in ("parser", "lexer"):
        shutil.copy2(RAIZ / "src" / "dist" / f"{programa}{EXE}", carpeta)
    for origen, destino in EJEMPLOS.items():
        shutil.copy(RAIZ / origen, carpeta / "ejemplos" / destino)
    # utf-8-sig: así el Bloc de notas muestra bien los acentos
    (carpeta / "LEEME.txt").write_text(LEEME, encoding="utf-8-sig" if WINDOWS else "utf-8")
    shutil.copy(RAIZ / "LICENSE", carpeta / "LICENSE.txt")
    (carpeta / "TERCEROS.txt").write_text(terceros(), encoding="utf-8")
    paquete = Path(shutil.make_archive(str(carpeta), "zip" if WINDOWS else "gztar", carpeta.parent, NOMBRE))
    print(f"{paquete.name}: {paquete.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
