# =========================
# IMPORTS Y CONFIGURACIÓN
# =========================

import ply.yacc as yacc  # Importa PLY para el análisis sintáctico (parser)
import lexer             # Importa el lexer definido en otro archivo
import sys               # Para saber si hay consola (parser.exe no tiene)
from semantica import buscar_claves_invalidas, validar_semantica
from traduccion import json_to_html, pretty_print_tree

# Tokens que usa la gramática. UNCLOSED_STRING queda afuera: es un error que
# informa el lexer y nunca llega al parser.
tokens = [t for t in lexer.tokens if t != 'UNCLOSED_STRING']

errores_sintacticos = [] # Lista global para acumular errores sintácticos

# =========================
# GRAMÁTICA Y FUNCIONES DEL PARSER (PLY)
# =========================

# Regla inicial: un JSON es un objeto entre llaves con elementos clave-valor
def p_json(p):
    'json : LBRACE elementos RBRACE'
    # Devuelve una tupla con el nombre y los elementos parseados
    p[0] = ('json', p[2])

# Un objeto JSON puede tener uno o varios pares clave-valor, separados por coma
def p_elementos(p):
    '''elementos : par
                 | elementos COMMA par'''
    if len(p) == 2:
        p[0] = [p[1]] # Un solo par
    else:
        p[1].append(p[3]) # Lista de pares
        p[0] = p[1]

# Un par es una clave seguida de dos puntos y un valor
def p_par(p):
    'par : clave COLON valor'
    p[0] = (p[1], p[3])

class Clave(str):
    """Una clave del JSON que recuerda en qué línea está, para informarla en los errores."""

# Todas las claves válidas que puede tener el JSON (palabras reservadas)
def p_clave(p):
    '''clave : EQUIPOS
             | VERSION
             | FIRMA_DIGITAL
             | NOMBRE_EQUIPO
             | IDENTIDAD_EQUIPO
             | DIRECCION
             | LINK
             | CARRERA
             | ASIGNATURA
             | UNIVERSIDAD_REGIONAL
             | ALIANZA_EQUIPO
             | INTEGRANTES
             | PROYECTOS
             | NOMBRE
             | EDAD
             | CARGO
             | FOTO
             | EMAIL_KEY
             | HABILIDADES
             | SALARIO
             | ACTIVO
             | ESTADOO
             | RESUMEN
             | TAREAS
             | FECHA_INICIO
             | FECHA_FIN
             | VIDEO
             | CONCLUSION
             | CALLE
             | CIUDAD
             | PAIS'''
    p[0] = Clave(p[1])
    p[0].linea = p.lineno(1)

# Un valor puede ser un tipo primitivo, un objeto o una lista
def p_valor(p):
    '''valor : STRING
             | INTEGER
             | FLOAT
             | BOOL
             | NULL
             | DATE
             | URL
             | EMAIL
             | TO_DO
             | IN_PROGRESS
             | CANCELED
             | DONE
             | ON_HOLD
             | PRODUCT_ANALYST
             | PROJECT_MANAGER
             | UX_DESIGNER
             | MARKETING
             | DEVELOPER
             | DEVOPS
             | DB_ADMIN
             | objeto
             | lista'''
    p[0] = p[1]

# Un objeto es un conjunto de elementos clave-valor entre llaves
def p_objeto(p):
    'objeto : LBRACE elementos RBRACE'
    # Convierte la lista de pares clave-valor en un diccionario Python
    p[0] = {k: v for k, v in p[2]}

# Una lista puede ser una secuencia de valores entre corchetes, o estar vacía
def p_lista(p):
    '''lista : LBRACKET valores RBRACKET
             | LBRACKET RBRACKET'''
    if len(p) == 4:
        p[0] = p[2] # Lista con elementos
    else:
        p[0] = [] # Lista vacía

# Una lista de valores puede ser un solo valor o varios separados por coma
def p_valores(p):
    '''valores : valor
               | valores COMMA valor'''
    if len(p) == 2:
        p[0] = [p[1]]
    else:
        p[1].append(p[3])
        p[0] = p[1]

# Manejo de errores sintácticos: muestra mensajes claros y ayuda a detectar errores comunes
def p_error(p):
    if p:
        columna = lexer.calcular_columna(p.lexer.lexdata, p)
        errores_sintacticos.append(
            f"[ERROR SINTÁCTICO] Línea {p.lineno}, Columna {columna}: token inesperado '{p.value}'"
        )
        # Recuperación: salta tokens hasta encontrar un separador seguro
        while True:
            tok = parser.token()
            if not tok or tok.type in ('COMMA', 'RBRACE', 'RBRACKET'):
                break
        parser.errok()
    else:
        errores_sintacticos.append(
            "[ERROR SINTÁCTICO] al final del archivo: estructura incompleta."
        )

# Inicializa el parser de PLY con las reglas definidas arriba.
# En parser.exe (sin consola) sys.stderr es None: si PLY escribe un aviso ahí,
# el programa se cae al iniciar. Las tablas se arman en memoria cada vez (la
# gramática es chica), así no se escriben parsetab.py ni parser.out.
parser = yacc.yacc(
    debug=False,
    write_tables=False,
    errorlog=yacc.PlyLogger(sys.stderr) if sys.stderr else yacc.NullLogger(),
)

# =========================
# ANÁLISIS COMPLETO DE UN TEXTO
# =========================

def analizar_texto(texto):
    """Analiza un texto JSON completo, igual que el botón Analizar de la app.

    Devuelve un diccionario con los tokens (tipo, valor, línea), el árbol
    sintáctico (o None si no se pudo parsear) y su versión en texto, la lista
    de errores léxicos, sintácticos y semánticos, y el HTML generado. No
    depende de la interfaz, así se puede usar desde las pruebas.
    """
    lexer.errores_lexicos.clear()
    errores_sintacticos.clear()

    # El lexer recorre el texto una sola vez: esos tokens son los que se
    # muestran y los que consume el parser.
    analizador = lexer.lexer.clone()
    analizador.lineno = 1
    analizador.input(texto)
    tokens_encontrados = list(analizador)
    pendientes = iter(tokens_encontrados)
    # El texto le sirve al parser para calcular la columna de los errores
    arbol = parser.parse(lexer=analizador, tokenfunc=lambda: next(pendientes, None))

    # Del parser se informa solo el primer error: los siguientes suelen ser
    # consecuencia de ese.
    errores = lexer.errores_lexicos + errores_sintacticos[:1]
    try:
        resultado = resultado_del_arbol(arbol, texto, errores)
    except RecursionError:
        # Un árbol con más de unos 1000 niveles no se puede recorrer
        errores.append("[ERROR SINTÁCTICO] demasiados objetos o listas uno dentro de otro.")
        resultado = resultado_del_arbol(None, texto, errores)
    return {"tokens": [(tok.type, str(tok.value), tok.lineno) for tok in tokens_encontrados], **resultado}

def resultado_del_arbol(arbol, texto, errores):
    # Lo que sale del árbol: su validación, su versión en texto y el HTML
    if arbol is not None:
        errores = errores + validar_semantica(arbol)
    else:
        # Sin árbol no hay qué validar: al menos se avisa de las claves mal escritas
        errores = errores + buscar_claves_invalidas(texto, lexer.reserved)
    return {
        "arbol": arbol,
        "arbol_texto": pretty_print_tree(arbol[1]) if arbol is not None else None,
        "errores": errores,
        "html": json_to_html(arbol, errores),
    }

# =========================
# INICIO DEL PROGRAMA
# =========================

if __name__ == "__main__":
    from interfaz import iniciar
    lexer.usar_utf8()
    lexer.print_ascii_art()  # Muestra arte ASCII en consola
    lexer.print_banner()     # Muestra banner institucional en consola
    iniciar(analizar_texto)  # Abre la ventana
