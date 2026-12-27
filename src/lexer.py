# =========================
# IMPORTS Y CONFIGURACIÓN
# =========================

import ply.lex as lex # Importa PLY para el análisis léxico
import getpass  # Para obtener el usuario del sistema (solo para los banners)
from datetime import datetime  # Para mostrar la hora en los banners
from colorama import init, Fore, Style  # Para colorear la salida en consola
import sys  # Argumentos de la versión de consola

# Inicializar colorama (importante para Windows)
init(autoreset=True)

# Python no convierte números de más de 4300 cifras si no se le saca el límite
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

errores_lexicos = []
acumular_errores_lexicos = True  # parser_variante.py lo apaga en su segunda pasada
# =========================
# DATOS INSTITUCIONALES Y BANNERS
# =========================

# Datos de la facultad, regional y grupo (para mostrar en los banners)
FACULTAD = "Universidad Tecnológica Nacional"
REGIONAL = "Facultad Regional Resistencia"
GRUPO = "The Parsing Dead"
INTEGRANTES = [
    "✓ Wolkowyski, Braian Leonel (líder)",
    "✓ Aguilar, Oriana Belén",
    "✓ Sánchez, Romina Alejandra",
    "✓ Fernández Calvi, Gustavo Félix"
]

# Función para imprimir arte ASCII de bienvenida (solo para la consola)
def print_ascii_art():
    print(Fore.GREEN + Style.BRIGHT + r"""
          .                                                      .
        .n                   .                 .                  n.
  .   .dP                  dP                   9b                 9b.    .
 4    qXb         .       dX                     Xb       .        dXp     t
dX.    9Xb      .dXb    __                         __    dXb.     dXP     .Xb
9XXb._       _.dXXXXb dXXXXbo.                 .odXXXXb dXXXXb._       _.dXXP
 9XXXXXXXXXXXXXXXXXXXVXXXXXXXXOo.           .oOXXXXXXXXVXXXXXXXXXXXXXXXXXXXP
  `9XXXXXXXXXXXXXXXXXXXXX'~   ~`OOO8b   d8OOO'~   ~`XXXXXXXXXXXXXXXXXXXXXP'
    `9XXXXXXXXXXXP' `9XX'   DIE    `98v8P'  HUMAN   `XXP' `9XXXXXXXXXXXP'
        ~~~~~~~       9X.          .db|db.          .XP       ~~~~~~~
                        )b.  .dbo.dP'`v'`9b.odb.  .dX(
                      ,dXXXXXXXXXXXb     dXXXXXXXXXXXb.
                     dXXXXXXXXXXXP'   .   `9XXXXXXXXXXXb
                    dXXXXXXXXXXXXb   d|b   dXXXXXXXXXXXXb
                    9XXb'   `XXXXXb.dX|Xb.dXXXXX'   `dXXP
                     `'      9XXXXXX(   )XXXXXXP      `'
                              XXXX X.`v'.X XXXX
                              XP^X'`b   d'`X^XX
                              X. 9  `   '  P )X
                              `b  `       '  d'
                               `             '
""" + Style.RESET_ALL)
    print_hacker_status()

# Muestra un mensaje de acceso y la hora (solo para la consola)
def print_hacker_status():
    usuario = getpass.getuser()
    hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ancho = 100
    print(
        (Fore.GREEN + Style.BRIGHT + f"[ACCESS GRANTED] ({hora})  " +
        Fore.CYAN + f"[SYSTEM READY] - Bienvenido, {usuario}" + Style.RESET_ALL).center(ancho)
    )

# Banner institucional con integrantes (solo para la consola)
def print_banner():
    ancho = 54
    print(Fore.CYAN + "╔" + "═" * (ancho - 2) + "╗")
    print(Fore.CYAN + "║" + Style.BRIGHT + f"{'Analizador Léxico - ' + GRUPO:^52}" + Style.RESET_ALL + Fore.CYAN + "║")
    print(Fore.CYAN + "║" + f"{FACULTAD:^52}" + "║")
    print(Fore.CYAN + "║" + f"{REGIONAL:^52}" + "║")
    print(Fore.CYAN + "╠" + "═" * (ancho - 2) + "╣")
    print(Fore.CYAN + "║" + Style.BRIGHT + "  Integrantes:".ljust(52) + Style.RESET_ALL + Fore.CYAN + "║")
    for nombre in INTEGRANTES:
        print(Fore.CYAN + "║" + f"    {nombre}".ljust(52) + "║")
    print(Fore.CYAN + "╚" + "═" * (ancho - 2) + "╝" + Style.RESET_ALL)
    print()

# Menú principal para la versión consola
def print_menu():
    print(Fore.BLUE + "┌" + "─" * 36 + "┐")
    print(Fore.BLUE + "│" + Style.BRIGHT + "    MENÚ PRINCIPAL".center(36) + Style.RESET_ALL + Fore.BLUE + "│")
    print(Fore.BLUE + "├" + "─" * 36 + "┤")
    print(Fore.BLUE + "│" + " 1. Analizar archivo .json".ljust(36) + "│")
    print(Fore.BLUE + "│" + " 2. Analizar texto manualmente".ljust(36) + "│")
    print(Fore.BLUE + "│" + " 3. Salir".ljust(36) + "│")
    print(Fore.BLUE + "└" + "─" * 36 + "┘" + Style.RESET_ALL)

# Funciones para mostrar mensajes de error, éxito y advertencia en consola
def print_error(msg):
    print(Fore.RED + Style.BRIGHT + "[ERROR] " + Style.RESET_ALL + Fore.RED + msg + Style.RESET_ALL)

def print_success(msg):
    print(Fore.GREEN + Style.BRIGHT + "[OK] " + Style.RESET_ALL + Fore.GREEN + msg + Style.RESET_ALL)

def print_warning(msg):
    print(Fore.YELLOW + Style.BRIGHT + "[ADVERTENCIA] " + Style.RESET_ALL + Fore.YELLOW + msg + Style.RESET_ALL)

# Mensaje de despedida para la consola
def print_despedida():
    print()
    print(Fore.CYAN + "╔" + "═" * 54 + "╗")
    print(Fore.CYAN + "║" + Style.BRIGHT + f"{'Gracias por usar el Analizador Léxico':^54}" + Style.RESET_ALL + Fore.CYAN + "║")
    print(Fore.CYAN + "║" + f"{'¡Éxitos en tu camino como parser!':^54}" + "║")
    print(Fore.CYAN + "╚" + "═" * 54 + "╝" + Style.RESET_ALL)
    print(Fore.WHITE + Style.DIM + "Desarrollado por The Parsing Dead - UTN FRRe" + Style.RESET_ALL)
    print()

# =========================
# DEFINICIÓN DE TOKENS Y PALABRAS RESERVADAS
# =========================

# Diccionario de palabras reservadas (claves del JSON que se reconocen como tokens especiales)
reserved = {
    # Equipo
    "nombre_equipo": "NOMBRE_EQUIPO",
    "identidad_equipo": "IDENTIDAD_EQUIPO",
    "direccion": "DIRECCION",
    "dirección": "DIRECCION",
    "link": "LINK",
    "carrera": "CARRERA",
    "asignatura": "ASIGNATURA",
    "universidad_regional": "UNIVERSIDAD_REGIONAL",
    "alianza_equipo": "ALIANZA_EQUIPO",
    "integrantes": "INTEGRANTES",
    "proyectos": "PROYECTOS",

    # Integrante
    "nombre": "NOMBRE",
    "edad": "EDAD",
    "cargo": "CARGO",
    "foto": "FOTO",
    "email": "EMAIL_KEY",
    "habilidades": "HABILIDADES",
    "salario": "SALARIO",
    "activo": "ACTIVO",

    # Proyecto
    "estado": "ESTADOO",
    "resumen": "RESUMEN",
    "tareas": "TAREAS",
    "fecha_inicio": "FECHA_INICIO",
    "fecha_fin": "FECHA_FIN",
    "video": "VIDEO",
    "conclusion": "CONCLUSION",

    # Dirección
    "calle": "CALLE",
    "ciudad": "CIUDAD",
    "pais": "PAIS",
    "país": "PAIS",

    # Raíz
    "equipos": "EQUIPOS",
    "version": "VERSION",
    "firma_digital": "FIRMA_DIGITAL"
}

# Diccionario de valores especiales (valores de estado y cargo que se reconocen como tokens únicos)
special_values = {
    'To do': 'TO_DO',
    'In progress': 'IN_PROGRESS',
    'Canceled': 'CANCELED',
    'Done': 'DONE',
    'On hold': 'ON_HOLD',
    'Product Analyst': 'PRODUCT_ANALYST',
    'Project Manager': 'PROJECT_MANAGER',
    'UX designer': 'UX_DESIGNER',
    'Marketing': 'MARKETING',
    'Developer': 'DEVELOPER',
    'Devops': 'DEVOPS',
    'DB admin': 'DB_ADMIN'
}

# Lista de todos los tokens que reconoce el lexer
tokens = [
    'LBRACE', 'RBRACE', 'LBRACKET', 'RBRACKET', 'COLON', 'COMMA',
    'STRING', 'INTEGER', 'FLOAT', 'BOOL', 'NULL', 'DATE', 'URL', 'EMAIL',
    'UNCLOSED_STRING'
] + list(set(reserved.values())) + list(set(special_values.values()))


# =========================
# EXPRESIONES REGULARES PARA TOKENS SIMPLES
# =========================

# Tokens para símbolos de JSON
t_LBRACE    = r'\{'
t_RBRACE    = r'\}'
t_LBRACKET  = r'\['
t_RBRACKET  = r'\]'
t_COLON     = r':'
t_COMMA     = r','

# =========================
# FUNCIONES PARA TOKENS COMPLEJOS
# =========================

# Reconoce URLs entre comillas dobles
def t_URL(t):
    r'"(https?|ftp)://[^\s"\\]+"'
    t.value = t.value.strip('"')
    return t

# Reconoce emails entre comillas dobles
def t_EMAIL(t):
    r'"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*\.[a-zA-Z]{2,4}"'
    t.value = t.value.strip('"')
    return t

# Reconoce fechas en formato "YYYY-MM-DD"
def t_DATE(t):
    r'"(19[0-9]{2}|20[0-9]{2})-(0[1-9]|1[0-2])-(0[1-9]|[1-2][0-9]|3[0-1])"'
    t.value = t.value.strip('"')
    return t

# Reconoce números flotantes
def t_FLOAT(t):
    r'\d+\.\d{1,2}'
    t.value = float(t.value)
    return t

# Reconoce números enteros
def t_INTEGER(t):
    r'\d+'
    t.value = int(t.value)
    return t

# Reconoce valores booleanos (true/false)
def t_BOOL(t):
    r'true|false'
    t.value = (t.value == 'true')
    return t

# Reconoce el valor null
def t_NULL(t):
    r'null'
    t.value = None
    return t

# =========================
# TOKENS PARA VALORES ESPECIALES (ESTADO Y CARGO)
# =========================

# Cada valor especial tiene su propio token (por ejemplo, "To do", "In progress", etc.)
# PLY ignora los espacios sueltos de una expresión regular: van entre corchetes
def t_TO_DO(t): r'"To[ ]do"'; t.value = "To do"; return t
def t_IN_PROGRESS(t): r'"In[ ]progress"'; t.value = "In progress"; return t
def t_CANCELED(t): r'"Canceled"'; t.value = "Canceled"; return t
def t_DONE(t): r'"Done"'; t.value = "Done"; return t
def t_ON_HOLD(t): r'"On[ ]hold"'; t.value = "On hold"; return t
def t_PRODUCT_ANALYST(t): r'"Product[ ]Analyst"'; t.value = "Product Analyst"; return t
def t_PROJECT_MANAGER(t): r'"Project[ ]Manager"'; t.value = "Project Manager"; return t
def t_UX_DESIGNER(t): r'"UX[ ]designer"'; t.value = "UX designer"; return t
def t_MARKETING(t): r'"Marketing"'; t.value = "Marketing"; return t
def t_DEVELOPER(t): r'"Developer"'; t.value = "Developer"; return t
def t_DEVOPS(t): r'"Devops"'; t.value = "Devops"; return t
def t_DB_ADMIN(t): r'"DB[ ]admin"'; t.value = "DB admin"; return t


# =========================
# TOKEN PARA STRINGS GENERALES Y PALABRAS RESERVADAS
# =========================

def t_STRING(t):
    r'"([^"\\]|\\.)*"'
    # Un texto puede ocupar varias líneas: sin contarlas, las siguientes quedan corridas
    t.lexer.lineno += t.value.count('\n')
    value = t.value[1:-1]
    # Chequea si es un valor especial (case-insensitive)
    for k, v in special_values.items():
        if value.lower() == k.lower():
            t.type = v
            break
    else:
        # Si es una clave reservada, usa el token correspondiente
        if value in reserved:
            t.type = reserved[value]
    t.value = value
    return t

def calcular_columna(input_text, token):
    """
    Calcula la columna (posición horizontal) de un token
    """
    ultima_linea = input_text.rfind('\n', 0, token.lexpos)
    if ultima_linea < 0:
        ultima_linea = -1
    return token.lexpos - ultima_linea

# =========================
# CONTROL DE ERRORES Y CASOS ESPECIALES
# =========================

def registrar_error(t, problema):
    if acumular_errores_lexicos:
        columna = calcular_columna(t.lexer.lexdata, t)
        errores_lexicos.append(f"[ERROR LÉXICO] Línea {t.lineno}, Columna {columna}: {problema}")

# Detecta strings sin cerrar (comillas abiertas)
def t_UNCLOSED_STRING(t):
    r'\"([^\\\n]|(\\.))*$'
    registrar_error(t, "comilla sin cerrar")

# Ignora espacios, tabs y retornos de carro
t_ignore = ' \t\r'

# Actualiza el número de línea al encontrar saltos de línea
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

# Maneja caracteres ilegales (no reconocidos por ningún token)
def t_error(t):
    registrar_error(t, f"carácter inesperado '{t.value[0]}'")
    t.lexer.skip(1)

# =========================
# INICIALIZACIÓN DEL LEXER
# =========================

# Crea el analizador léxico con todas las reglas definidas
lexer = lex.lex()


# =========================
# VERSIÓN DE CONSOLA (lexer.exe)
# =========================

def tokenizar(texto):
    """Devuelve los tokens (tipo, valor, línea) y los errores léxicos de un texto."""
    errores_lexicos.clear()
    analizador = lexer.clone()
    analizador.lineno = 1
    analizador.input(texto)
    tokens_encontrados = [(tok.type, str(tok.value), tok.lineno) for tok in analizador]
    return tokens_encontrados, list(errores_lexicos)


def mostrar_tokens(texto):
    """Imprime la tabla de tokens y los errores léxicos. Devuelve 1 si hubo errores."""
    tokens_encontrados, errores = tokenizar(texto)
    print(f"{'LÍNEA':>5}  {'TIPO':<18} VALOR")
    print("-" * 60)
    for tipo, valor, linea in tokens_encontrados:
        print(f"{linea:>5}  {tipo:<18} {valor}")
    print()
    for error in errores:
        print_error(error)
    if errores:
        print_warning(f"{len(tokens_encontrados)} tokens, {len(errores)} errores léxicos.")
        return 1
    print_success(f"{len(tokens_encontrados)} tokens, sin errores léxicos.")
    return 0


def leer_archivo(ruta):
    # utf-8-sig: el Bloc de notas puede guardar una marca invisible al principio
    with open(ruta, encoding="utf-8-sig") as archivo:
        return archivo.read()


def menu_consola():
    """Menú interactivo: analizar un archivo, analizar texto escrito a mano o salir."""
    print_ascii_art()
    print_banner()
    while True:
        print_menu()
        opcion = input("Opción: ").strip()
        if opcion == "1":
            ruta = input("Ruta del archivo .json: ").strip().strip('"')
            try:
                mostrar_tokens(leer_archivo(ruta))
            except (OSError, UnicodeError) as error:
                print_error(f"No se pudo leer el archivo: {error}")
        elif opcion == "2":
            print("Escribí el texto. Una línea vacía termina la entrada.")
            lineas = []
            while True:
                try:
                    linea = input()
                except EOFError:  # Ctrl+D (Ctrl+Z en Windows) también la termina
                    break
                if not linea:
                    break
                lineas.append(linea)
            mostrar_tokens("\n".join(lineas))
        elif opcion == "3":
            print_despedida()
            return 0
        else:
            print_warning("Opción no válida.")


def usar_utf8():
    """Los recuadros del banner no existen en la codificación que usa Windows al redirigir la salida."""
    for flujo in (sys.stdout, sys.stderr):
        if flujo:  # parser.exe no tiene consola
            flujo.reconfigure(encoding="utf-8")


def main(argumentos):
    """``lexer.py archivo.json`` muestra los tokens del archivo; sin argumentos abre el menú."""
    if argumentos:
        codigo = 0
        for ruta in argumentos:
            try:
                codigo |= mostrar_tokens(leer_archivo(ruta))
            except (OSError, UnicodeError) as error:
                print_error(f"No se pudo leer el archivo: {error}")
                codigo = 2
        return codigo
    try:
        return menu_consola()
    except (EOFError, KeyboardInterrupt):
        print()
        return 0


if __name__ == "__main__":
    usar_utf8()
    sys.exit(main(sys.argv[1:]))
