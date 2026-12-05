# =========================
# IMPORTS Y CONFIGURACIÓN
# =========================

import ply.yacc as yacc  # Importa PLY para el análisis sintáctico (parser)
import lexer             # Importa el lexer definido en otro archivo
tokens = lexer.tokens    # Importa la lista de tokens reconocidos por el lexer
import tkinter as tk     # Para la interfaz gráfica
from tkinter import ttk, filedialog, scrolledtext, messagebox  # Widgets de Tkinter para la UI
import csv               # Para exportar tokens a CSV
import webbrowser        # Para abrir la vista previa HTML en el navegador
import tempfile          # Para archivos temporales (vista previa HTML)
import os                # Para manejo de rutas de archivos
import datetime          # Para validaciones de fecha y mostrar hora
import sys               # Para saber si hay consola (parser.exe no tiene)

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
        p[0] = p[1] + [p[3]] # Lista de pares

# Un par es una clave seguida de dos puntos y un valor
def p_par(p):
    'par : clave COLON valor'
    p[0] = (p[1], p[3])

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
    p[0] = p[1]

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

# =========================
# ESQUEMA DE VALIDACIÓN SEMÁNTICA Y ORDEN
# =========================

# Diccionario que define la estructura esperada de cada tipo de objeto,
# incluyendo claves obligatorias, opcionales y el orden esperado.

SCHEMA = {
    "root": {
        "obligatorios": ["equipos"],
        "opcionales": ["version", "firma_digital"],
        "orden": ["equipos", "version", "firma_digital"],
        "orden_estricto": False
    },
    "equipo": {
        "obligatorios": [
            "nombre_equipo", "identidad_equipo", "carrera", "asignatura",
            "universidad_regional", "alianza_equipo", "integrantes", "proyectos"
        ],
        "opcionales": ["direccion", "dirección", "link"],  # ambas variantes
        "orden": [
            "nombre_equipo", "identidad_equipo", "direccion", "dirección", "link", "carrera",
            "asignatura", "universidad_regional", "alianza_equipo", "integrantes", "proyectos"
        ],
        "orden_estricto": True
    },
    "direccion": {
        "obligatorios": ["calle", "ciudad"],
        "opcionales": ["pais", "país"],  # ambas variantes
        "orden": ["calle", "ciudad", "pais", "país"],
        "orden_estricto": False
    },
    "dirección": {  # igual que "direccion"
        "obligatorios": ["calle", "ciudad"],
        "opcionales": ["pais", "país"],
        "orden": ["calle", "ciudad", "pais", "país"],
        "orden_estricto": False
    },
    "integrante": {
        "obligatorios": [
            "nombre", "cargo", "foto", "email", "habilidades", "salario", "activo"
        ],
        "opcionales": ["edad"],
        "orden": [
            "nombre", "edad", "cargo", "foto", "email", "habilidades", "salario", "activo"
        ],
        "orden_estricto": True
    },
    "proyecto": {
        "obligatorios": [
            "nombre", "estado", "resumen", "tareas", "video", "conclusion"
        ],
        "opcionales": ["fecha_inicio", "fecha_fin"],
        "orden": [
            "nombre", "estado", "resumen", "tareas", "fecha_inicio", "fecha_fin", "video", "conclusion"
        ],
        "orden_estricto": True
    },
    "tarea": {
        "obligatorios": ["nombre", "estado", "resumen"],
        "opcionales": ["fecha_inicio", "fecha_fin"],
        "orden": ["nombre", "estado", "resumen", "fecha_inicio", "fecha_fin"],
        "orden_estricto": False  # Los 3 primeros pueden ir en cualquier orden
    }
}

import re

def calcular_columna(input_text, token):
    """
    Calcula la columna (posición horizontal) de un token
    """
    ultima_linea = input_text.rfind('\n', 0, token.lexpos)
    if ultima_linea < 0:
        ultima_linea = -1
    return token.lexpos - ultima_linea

def mapear_claves_a_lineas(texto):
    lineas = texto.splitlines()
    rutas_linea = {}

    clave_regex = re.compile(r'"([^"]+)"\s*:')
    stack = []

    # Preprocesar para saber en qué línea empieza cada carácter
    char_to_line = []
    for i, linea in enumerate(lineas):
        char_to_line.extend([i+1] * (len(linea)+1))

    # Recorrer el texto y mapear rutas
    pos = 0
    while pos < len(texto):
        match = clave_regex.search(texto, pos)
        if not match:
            break
        key = match.group(1)
        key_pos = match.start(1)
        linea = char_to_line[key_pos]
        # Construir la ruta actual
        ruta = ""
        for s in stack:
            ruta += s
        if ruta:
            ruta += "."
        ruta += key
        rutas_linea[ruta] = linea
        pos = match.end()
        # Actualizar stack según llaves/corchetes
        # (opcional: para casos más complejos, pero así ya funciona para tu caso)
    return rutas_linea

def buscar_claves_invalidas(texto, claves_validas):
    errores = []
    # Busca todas las claves tipo "algo": en el texto
    for match in re.finditer(r'"([^"]+)"\s*:', texto):
        clave = match.group(1)
        linea = texto[:match.start()].count('\n') + 1
        if clave not in claves_validas:
            errores.append(f"[ERROR SEMÁNTICO] en la línea {linea}, clave inválida o mal escrita: '{clave}'")
    return errores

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
        p[0] = p[1] + [p[3]]

# Manejo de errores sintácticos: muestra mensajes claros y ayuda a detectar errores comunes
errores_sintacticos = []
def p_error(p):
    global errores_sintacticos
    if p:
        columna = calcular_columna(p.lexer.lexdata, p)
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
# FUNCIONES DE PRETTY PRINT Y HTML
# =========================

# Imprime el árbol sintáctico de forma legible, con indentación
def pretty_print_tree(tree, indent=0):
    # Recorre el árbol sintáctico y lo convierte en un string con indentación
    result = ""
    if isinstance(tree, dict):
        for k, v in tree.items():
            result += '  ' * indent + f"{k}:\n"
            result += pretty_print_tree(v, indent + 1)
    elif isinstance(tree, list):
        # Si la lista es de pares clave-valor, los muestra como ramas
        if all(isinstance(item, tuple) and len(item) == 2 for item in tree):
            for k, v in tree:
                result += '  ' * indent + f"{k}:\n"
                result += pretty_print_tree(v, indent + 1)
        else:
            # Si la lista es de valores simples, los muestra con índice
            for i, item in enumerate(tree):
                result += '  ' * indent + f"- [{i}]\n"
                result += pretty_print_tree(item, indent + 1)
    else:
        result += '  ' * indent + str(tree) + "\n"
    return result

# Convierte el árbol sintáctico a HTML para mostrarlo visualmente
def json_to_html(tree, errores=None):
    # Genera una página HTML con los datos y los errores (si existen)
    html = "<html><head><meta charset='utf-8'><title>Equipos</title></head><body>"

    # Mostrar errores si existen
    if errores:
        html += (
            "<div style='color:red; border:2px solid red; padding:10px; margin-bottom:20px;'>"
            "<b>Errores detectados:</b><ul>"
        )
        for err in errores:
            html += f"<li>{err}</li>"
        html += "</ul></div>"

    def mostrar(valor):
        # Devuelve un string HTML para mostrar valores, o un mensaje si falta el dato
        if valor is None:
            return "<span style='color:gray; font-style:italic;'>(Dato no proporcionado)</span>"
        if isinstance(valor, str):
            if valor.strip() == "":
                return "<span style='color:gray; font-style:italic;'>(Dato no proporcionado)</span>"
            return valor
        return str(valor)

    html += "<h1>Equipos</h1>"

    # Si el árbol está vacío o no se pudo parsear
    if not tree:
        html += "<p>No se pudo parsear el JSON o está vacío.</p>"
        html += "</body></html>"
        return html

    # Si el árbol es una tupla ('json', ...), tomar solo los datos
    try:
        if isinstance(tree, tuple) and tree[0] == 'json':
            tree = tree[1]
        data = dict(tree)
    except Exception:
        html += "<p style='color:red;'>Error al procesar el árbol sintáctico.</p>"
        html += "</body></html>"
        return html

    equipos = data.get("equipos", [])
    version = data.get("version", "")
    firma = data.get("firma_digital", "")

    # Equipos
    if equipos:
        for equipo in equipos:
            html += "<div style='border:1px solid gray; padding:20px; margin-bottom:20px;'>"
            html += f"<h2>{mostrar(equipo.get('nombre_equipo'))}</h2>"
            html += "<p><b>Identidad:</b> "
            if equipo.get('identidad_equipo'):
                html += f"<img src='{equipo['identidad_equipo']}' width='100'>"
            else:
                html += mostrar(None)
            html += "</p>"
            html += "<p><b>Link:</b> "
            if equipo.get('link'):
                html += f"<a href='{equipo['link']}'>{equipo['link']}</a>"
            else:
                html += mostrar(None)
            html += "</p>"
            html += f"<p><b>Asignatura:</b> {mostrar(equipo.get('asignatura'))}</p>"
            html += f"<p><b>Carrera:</b> {mostrar(equipo.get('carrera'))}</p>"
            html += f"<p><b>Universidad:</b> {mostrar(equipo.get('universidad_regional'))}</p>"

            #  acepta 'dirección' y 'país' con tilde o sin tilde
            dir_ = equipo.get('direccion') or equipo.get('dirección') or {}
            if dir_ and not isinstance(dir_, dict):
                # Una dirección escrita como texto es un error semántico (ya
                # informado arriba), pero el HTML tiene que poder generarse igual.
                html += f"<p><b>Dirección:</b> {mostrar(dir_)}</p>"
            elif dir_:
                calle = mostrar(dir_.get('calle'))
                ciudad = mostrar(dir_.get('ciudad'))
                # Busca 'pais' o 'país'
                if dir_.get('pais') is not None and str(dir_.get('pais')).strip() != "":
                    pais = mostrar(dir_.get('pais'))
                elif dir_.get('país') is not None and str(dir_.get('país')).strip() != "":
                    pais = mostrar(dir_.get('país'))
                else:
                    pais = "<span style='color:gray; font-style:italic;'>(Dato no proporcionado)</span>"
                html += f"<p><b>Dirección:</b> {calle}, {ciudad}, {pais}</p>"
            else:
                html += f"<p><b>Dirección:</b> {mostrar(None)}</p>"

            # Integrantes
            html += "<h3>Integrantes</h3><ul>"
            integrantes = equipo.get('integrantes', [])
            if integrantes:
                for integrante in integrantes:
                    html += "<li>"
                    nombre = mostrar(integrante.get('nombre'))
                    cargo = integrante.get('cargo')
                    if cargo is not None and (not isinstance(cargo, str) or cargo.strip() != ""):
                        html += f"<b>{nombre}</b> ({mostrar(cargo)})<br>"
                    else:
                        html += f"<b>{nombre}</b><br>"
                    html += f"Edad: {mostrar(integrante.get('edad'))}<br>"
                    html += f"Email: {mostrar(integrante.get('email'))}<br>"
                    html += f"Habilidades: {mostrar(integrante.get('habilidades'))}<br>"
                    html += f"Salario: {mostrar(integrante.get('salario'))}<br>"
                    if 'activo' in integrante:
                        html += f"Activo: {'Sí' if integrante.get('activo') else 'No'}<br>"
                    else:
                        html += f"Activo: {mostrar(None)}<br>"
                    if integrante.get('foto'):
                        html += f"<img src='{integrante['foto']}' width='60'><br>"
                    else:
                        html += mostrar(None) + "<br>"
                    html += "</li>"
            else:
                html += f"<li>{mostrar(None)}</li>"
            html += "</ul>"

            # Proyectos
            html += "<h3>Proyectos</h3><ul>"
            proyectos = equipo.get('proyectos', [])
            if proyectos:
                for proyecto in proyectos:
                    html += "<li>"
                    html += f"<b>{mostrar(proyecto.get('nombre'))}</b> - Estado: {mostrar(proyecto.get('estado'))}<br>"
                    html += f"Resumen: {mostrar(proyecto.get('resumen'))}<br>"
                    html += f"Fecha inicio: {mostrar(proyecto.get('fecha_inicio'))} - Fecha fin: {mostrar(proyecto.get('fecha_fin'))}<br>"
                    if proyecto.get('video'):
                        html += f"Video: <a href='{proyecto['video']}'>{proyecto['video']}</a><br>"
                    else:
                        html += f"Video: {mostrar(None)}<br>"
                    html += f"Conclusión: {mostrar(proyecto.get('conclusion'))}<br>"

                    # Tareas
                    tareas = proyecto.get('tareas', [])
                    html += "<b>Tareas:</b>"
                    if tareas:
                        html += "<table border='1' style='border-collapse:collapse;'><tr><th>Nombre</th><th>Estado</th><th>Resumen</th><th>Fecha inicio</th><th>Fecha fin</th></tr>"
                        for tarea in tareas:
                            html += "<tr>"
                            html += f"<td>{mostrar(tarea.get('nombre'))}</td>"
                            html += f"<td>{mostrar(tarea.get('estado'))}</td>"
                            html += f"<td>{mostrar(tarea.get('resumen'))}</td>"
                            html += f"<td>{mostrar(tarea.get('fecha_inicio'))}</td>"
                            html += f"<td>{mostrar(tarea.get('fecha_fin'))}</td>"
                            html += "</tr>"
                        html += "</table>"
                    else:
                        html += f" {mostrar(None)}"
                    html += "</li>"
            else:
                html += f"<li>{mostrar(None)}</li>"
            html += "</ul>"
            html += "</div>"
    else:
        html += "<p>No hay equipos para mostrar.</p>"

    # Pie de página con versión y firma digital
    html += f"<hr><b>Versión:</b> {mostrar(version)}<br>"
    html += f"<b>Firma digital:</b> {mostrar(firma)}<br>"
    html += "</body></html>"
    return html

# =========================
# TEMAS Y COLORES PARA LA INTERFAZ
# =========================

THEMES = {
    "claro": {
        "bg": "#f5f6fa",      # Fondo general de la ventana
        "fg": "#222831",      # Color del texto principal
        "btn": "#1976d2",     # Color de los botones
        "btn_hover": "#1565c0", # Color de los botones al pasar el mouse
        "tab_bg": "white",    # Fondo de las pestañas
        "tab_fg": "#222831",  # Texto de las pestañas
        "entry_bg": "white",  # Fondo de la entrada de texto
        "entry_fg": "#222831" # Texto de la entrada de texto
    },
    "oscuro": {
        "bg": "#23272f",      # Fondo general en modo oscuro
        "fg": "#f5f6fa",      # Texto principal en modo oscuro
        "btn": "#3949ab",     # Botones en modo oscuro
        "btn_hover": "#283593", # Botón hover en modo oscuro
        "tab_bg": "#2c313c",  # Fondo de pestañas en modo oscuro
        "tab_fg": "#f5f6fa",  # Texto de pestañas en modo oscuro
        "entry_bg": "#23272f",# Fondo de entrada en modo oscuro
        "entry_fg": "#f5f6fa" # Texto de entrada en modo oscuro
    }
}

# =========================
# CLASE PRINCIPAL DE LA APP (INTERFAZ GRÁFICA)
# =========================

def es_fecha_valida(fecha_str):
    try:
        datetime.datetime.strptime(fecha_str, "%Y-%m-%d")
        return True
    except Exception:
        return False

def es_url_valida(url):
    return re.match(r'^https?://[^\s]+\.[^\s]+$', url) is not None

def es_email_valido(email):
    return re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', email) is not None

def get_linea_objeto(path, obj, claves_linea):
    for key in obj:
        ruta_completa = f"{path}.{key}" if path else key
        linea = claves_linea.get(ruta_completa)
        if linea is None:
            linea = claves_linea.get(key)
        if linea is not None:
            return linea
    return "?"

def check_obj(obj, schema, path, errores, claves_linea):
    # 1. Chequear claves obligatorias
    # 2. Valida un objeto JSON contra un esquema:
    # 3. Chequea claves obligatorias y opcionales.
    # 4. Detecta claves no permitidas.
    # 5. Realiza validaciones de tipo, formato y valores permitidos.
    # 6. Chequea el orden de las claves si corresponde.
    # 7. Agrega mensajes descriptivos a la lista de errores.
    for key in schema["obligatorios"]:
        if key not in obj or obj[key] is None:
            # Buscar la línea de la primera clave del objeto donde falta la obligatoria
            linea_objeto = get_linea_objeto(path, obj, claves_linea)
            errores.append(f"[SEMÁNTICO] Falta la clave obligatoria '{key}' en {path} (línea {linea_objeto})")

    # 2. Chequear claves no permitidas
    for key in obj:
        if key not in schema["obligatorios"] and key not in schema["opcionales"]:
            ruta_completa = f"{path}.{key}" if path else key
            linea = claves_linea.get(ruta_completa, "?")
            errores.append(f"[SEMÁNTICO] Clave no permitida '{key}' en {path} (línea {linea})")

    # 4. Validación especial para edad en integrante
    if schema is SCHEMA["integrante"]:
        # Edad debe ser un entero (no float ni string)
        if "edad" in obj and obj["edad"] is not None:
            edad_val = obj["edad"]
            if isinstance(edad_val, tuple):
                edad_val = edad_val[0]
            if not (isinstance(edad_val, int) and not isinstance(edad_val, bool)):
                errores.append(f"[SEMÁNTICO] En {path}, el valor de 'edad' debe ser un entero (sin decimales).")

        # 4b. Validación de valores permitidos para "cargo" (case-insensitive)
        cargo_val = obj.get("cargo")
        if cargo_val is not None:
            if isinstance(cargo_val, tuple):
                cargo_val = cargo_val[0]
            valores_permitidos = [
                "product analyst", "project manager", "ux designer", "marketing",
                "developer", "devops", "db admin"
            ]
            if str(cargo_val).strip().lower() not in valores_permitidos:
                errores.append(
                    f"[SEMÁNTICO] En {path}, el valor de 'cargo' debe ser uno de: {valores_permitidos}. Se encontró: '{cargo_val}'."
                )

    # 5. Validación de valores permitidos para "estado" en proyecto/tarea (case-insensitive)
    if schema is SCHEMA["proyecto"] or schema is SCHEMA["tarea"]:
        estado_val = obj.get("estado")
        if estado_val is not None:
            if isinstance(estado_val, tuple):
                estado_val = estado_val[0]
            valores_permitidos = [
                "to do", "in progress", "canceled", "done", "on hold"
            ]
            if str(estado_val).strip().lower() not in valores_permitidos:
                errores.append(
                    f"[SEMÁNTICO] En {path}, el valor de 'estado' debe ser uno de: {valores_permitidos}. Se encontró: '{estado_val}'."
                )

    # 6. Validación de formato y valores de fecha (YYYY-MM-DD, fecha real)
    for campo_fecha in ["fecha_inicio", "fecha_fin"]:
        if campo_fecha in obj and obj[campo_fecha] is not None:
            fecha_val = obj[campo_fecha]
            if isinstance(fecha_val, tuple):
                fecha_val = fecha_val[0]
            if not es_fecha_valida(str(fecha_val)):
                errores.append(
                    f"[SEMÁNTICO] En {path}, el campo '{campo_fecha}' no tiene una fecha válida (YYYY-MM-DD). Se encontró: '{fecha_val}'."
                )

    # 6b. Validación de URL en los campos que correspondan
    for campo_url in ["link", "video"]:
        if campo_url in obj and obj[campo_url] is not None:
            url_val = obj[campo_url]
            if isinstance(url_val, tuple):
                url_val = url_val[0]
            if not es_url_valida(str(url_val)):
                errores.append(
                    f"[SEMÁNTICO] En {path}, el campo '{campo_url}' no tiene una URL válida (debe empezar con http:// o https://). Se encontró: '{url_val}'."
                )

    # 6c. Validación de email
    if "email" in obj and obj["email"] is not None:
        email_val = obj["email"]
        if isinstance(email_val, tuple):
            email_val = email_val[0]
        if not es_email_valido(str(email_val)):
            errores.append(
                f"[SEMÁNTICO] En {path}, el campo 'email' no tiene un email válido. Se encontró: '{email_val}'."
            )

    # 7. Chequear orden si corresponde
    # --- Validación especial para tarea ---
    if schema is SCHEMA["tarea"]:
        keys = list(obj.keys())
        # Si hay fechas, 'fecha_inicio' debe ir antes que 'fecha_fin'
        if "fecha_inicio" in keys and "fecha_fin" in keys:
            idx_inicio = keys.index("fecha_inicio")
            idx_fin = keys.index("fecha_fin")
            if idx_inicio > idx_fin:
                errores.append(f"[SEMÁNTICO] En {path}, 'fecha_inicio' debe ir antes que 'fecha_fin'.")
            # Las claves principales deben ir antes que 'fecha_inicio'
            for k in ["nombre", "estado", "resumen"]:
                if k in keys and keys.index(k) > idx_inicio:
                    errores.append(f"[SEMÁNTICO] En {path}, '{k}' debe ir antes que 'fecha_inicio'.")
    # --- Validación normal de orden estricto ---
    elif schema.get("orden_estricto", False):
        keys_presentes = [k for k in schema["orden"] if k in obj]
        keys_obj = [k for k in obj.keys() if k in schema["orden"]]
        if keys_presentes != keys_obj:
            # Buscar la primera clave fuera de lugar
            for idx, (esperada, real) in enumerate(zip(keys_presentes, keys_obj)):
                if esperada != real:
                    ruta_fuera_de_orden = f"{path}.{real}" if path else real
                    linea = claves_linea.get(ruta_fuera_de_orden)
                    if linea is None:
                        linea = claves_linea.get(real, "?")
                    errores.append(f"[SEMÁNTICO] El orden de las claves en {path} es incorrecto: '{real}' está fuera de lugar (línea {linea}). Debe ser: {schema['orden']}")
                    break
            else:
                # Si la diferencia es por cantidad, no por orden
                linea = get_linea_objeto(path, obj, claves_linea)
                errores.append(f"[SEMÁNTICO] El orden de las claves en {path} es incorrecto (línea {linea}). Debe ser: {schema['orden']}")

def validar_semantica(arbol, claves_linea):
    errores = []

    # 1. Validar la raíz del JSON
    if isinstance(arbol, tuple) and arbol[0] == "json":
        arbol = dict(arbol[1])
    check_obj(arbol, SCHEMA["root"], "raíz", errores, claves_linea)

    # 2. Validar la lista de equipos
    equipos = arbol.get("equipos", [])
    if not isinstance(equipos, list):
        errores.append("[SEMÁNTICO] 'equipos' debe ser una lista.")
        return errores
    for i, equipo in enumerate(equipos):
        path_equipo = f"equipos[{i}]"
        check_obj(equipo, SCHEMA["equipo"], path_equipo, errores, claves_linea)
        # Validar dirección (opcional)
        if "dirección" in equipo and equipo["dirección"] not in (None, {}, []):
            direccion = equipo["dirección"]
            if isinstance(direccion, dict):
                check_obj(direccion, SCHEMA["dirección"], f"{path_equipo}.dirección", errores, claves_linea)
            else:
                errores.append(f"[SEMÁNTICO] 'dirección' debe ser un objeto en {path_equipo}")
        # Validar integrantes
        integrantes = equipo.get("integrantes", [])
        if not isinstance(integrantes, list):
            errores.append(f"[SEMÁNTICO] 'integrantes' debe ser una lista en {path_equipo}")
        else:
            for j, integrante in enumerate(integrantes):
                path_integrante = f"{path_equipo}.integrantes[{j}]"
                check_obj(integrante, SCHEMA["integrante"], path_integrante, errores, claves_linea)
        # Validar proyectos
        proyectos = equipo.get("proyectos", [])
        if not isinstance(proyectos, list):
            errores.append(f"[SEMÁNTICO] 'proyectos' debe ser una lista en {path_equipo}")
        else:
            for k, proyecto in enumerate(proyectos):
                path_proyecto = f"{path_equipo}.proyectos[{k}]"
                check_obj(proyecto, SCHEMA["proyecto"], path_proyecto, errores, claves_linea)
                # Validar tareas
                tareas = proyecto.get("tareas", [])
                if not isinstance(tareas, list):
                    errores.append(f"[SEMÁNTICO] 'tareas' debe ser una lista en {path_proyecto}")
                else:
                    for indice_tarea, tarea in enumerate(tareas):
                        path_tarea = f"{path_proyecto}.tareas[{indice_tarea}]"
                        check_obj(tarea, SCHEMA["tarea"], path_tarea, errores, claves_linea)
    return errores

def analizar_texto(texto):
    """Analiza un texto JSON completo, igual que el botón Analizar de la app.

    Devuelve un diccionario con los tokens (tipo, valor, línea), el árbol
    sintáctico (o None si no se pudo parsear), la lista de errores léxicos,
    sintácticos y semánticos, y el HTML generado. No depende de la interfaz,
    así se puede usar desde las pruebas.
    """
    global errores_sintacticos
    lexer.errores_lexicos.clear()
    errores_sintacticos.clear()

    claves_linea = mapear_claves_a_lineas(texto)
    tokens_list = []

    # PRIMERA pasada: tokens y errores léxicos
    lexer.acumular_errores_lexicos = True
    lexer.lexer.lineno = 1
    lexer.lexer.input(texto)
    for tok in lexer.lexer:
        tokens_list.append((tok.type, str(tok.value), tok.lineno))

    # SEGUNDA pasada: parser, pero SIN acumular errores léxicos
    lexer.acumular_errores_lexicos = False
    nuevo_lexer = lexer.lex.lex(module=lexer)
    nuevo_lexer.lineno = 1
    parser.input_text = texto
    resultado = parser.parse(texto, lexer=nuevo_lexer)

    # Validación semántica o búsqueda de claves inválidas
    errores_semantica = []
    if resultado is not None:
        errores_semantica = validar_semantica(resultado, claves_linea)
    else:
        claves_validas = set(lexer.reserved.keys())
        errores_semantica = buscar_claves_invalidas(texto, claves_validas)

    # --- FILTRADO DE ERRORES SINTÁCTICOS ---
    errores_sintacticos_filtrados = []
    ya_hubo_error_grave = False
    for err in errores_sintacticos:
        if not ya_hubo_error_grave:
            errores_sintacticos_filtrados.append(err)
            if "token inesperado" in err or "estructura incompleta" in err:
                ya_hubo_error_grave = True

    errores = []
    if lexer.errores_lexicos:
        errores.extend(lexer.errores_lexicos)
    if errores_sintacticos_filtrados:
        errores.extend(errores_sintacticos_filtrados)
    if errores_semantica:
        errores.extend(errores_semantica)

    if resultado is not None:
        html = json_to_html(resultado, errores)
    else:
        html = json_to_html(None, errores)
    return {"tokens": tokens_list, "arbol": resultado, "errores": errores, "html": html}

class ModernParserApp:
    def __init__(self, root):
        self.root = root
        self.theme = "claro"  # Tema por defecto
        self.tokens_list = []  # Lista de tokens reconocidos
        self.setup_ui()        # Inicializa la interfaz gráfica
        self.apply_theme()     # Aplica el tema visual seleccionado

    def setup_ui(self):
        # Configuración de la ventana principal
        self.root.title("Analizador JSON - The Parsing Dead")
        self.root.geometry("1100x800")
        self.root.configure(bg=THEMES[self.theme]["bg"])

        # Menú para cambiar el tema (claro/oscuro)
        menubar = tk.Menu(self.root)
        tema_menu = tk.Menu(menubar, tearoff=0)
        tema_menu.add_command(label="Modo Claro", command=lambda: self.set_theme("claro"))
        tema_menu.add_command(label="Modo Oscuro", command=lambda: self.set_theme("oscuro"))
        menubar.add_cascade(label="Tema", menu=tema_menu)
        self.root.config(menu=menubar)

        # --- TÍTULO, SUBTÍTULO Y LEYENDA TPI ---
        title_frame = tk.Frame(self.root, bg=THEMES[self.theme]["bg"])
        title_frame.pack(pady=(10, 0))

        title = tk.Label(title_frame, text="🧩 Analizador JSON", font=("Segoe UI", 22, "bold"), bg=THEMES[self.theme]["bg"], fg=THEMES[self.theme]["fg"])
        title.pack(anchor="w")
        subtitle = tk.Label(title_frame, text="Sintaxis y Semántica de los Lenguajes", font=("Segoe UI", 13), bg=THEMES[self.theme]["bg"], fg=THEMES[self.theme]["fg"])
        subtitle.pack(anchor="center", pady=(0, 0), fill="x")

        grupo_label = tk.Label(
            title_frame,
            text="The Parsing Dead",
            font=("Segoe UI", 16, "bold", "italic"),
            bg=THEMES[self.theme]["bg"],
            fg="#1976d2"
        )
        grupo_label.pack(anchor="center", pady=(5, 15), fill="x")

        # Entrada de texto para el JSON
        entry_frame = tk.Frame(self.root)
        entry_frame.pack(pady=5, fill="x", padx=20)
        tk.Label(entry_frame, text="Entrada JSON:", font=("Segoe UI", 11, "bold")).pack(anchor="w")
        self.text_input = scrolledtext.ScrolledText(entry_frame, width=120, height=10, font=("Consolas", 11))
        self.text_input.pack(fill="x", pady=5)

        # Botones principales (analizar, limpiar, cargar archivo, exportar HTML)
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=5)
        self.analyze_btn = tk.Button(btn_frame, text="🔍 Analizar", font=("Segoe UI", 11, "bold"), command=self.analizar, width=12)
        self.analyze_btn.pack(side=tk.LEFT, padx=5)
        self.clear_btn = tk.Button(btn_frame, text="🧹 Limpiar", font=("Segoe UI", 11, "bold"), command=self.limpiar, width=12)
        self.clear_btn.pack(side=tk.LEFT, padx=5)
        self.file_btn = tk.Button(btn_frame, text="📂 Cargar archivo", font=("Segoe UI", 11, "bold"), command=self.cargar_archivo, width=15)
        self.file_btn.pack(side=tk.LEFT, padx=5)
        self.export_btn = tk.Button(btn_frame, text="💾 Exportar HTML", font=("Segoe UI", 11, "bold"), command=self.exportar_html, width=15)
        self.export_btn.pack(side=tk.LEFT, padx=5)

        # Efecto hover en los botones
        for btn in [self.analyze_btn, self.clear_btn, self.file_btn, self.export_btn]:
            btn.bind("<Enter>", self.on_btn_hover)
            btn.bind("<Leave>", self.on_btn_leave)

        # Pestañas para mostrar resultados (árbol, tokens, HTML)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(expand=1, fill="both", padx=20, pady=10)

        # Pestaña: Árbol sintáctico
        self.tab_arbol = tk.Frame(self.notebook)
        self.export_tree_btn = tk.Button(self.tab_arbol, text="⬇️ Exportar árbol a TXT", command=self.exportar_arbol_txt, font=("Segoe UI", 10, "bold"), bg="#1976d2", fg="white", activebackground="#1565c0")
        self.export_tree_btn.pack(pady=5, anchor="e")
        self.result_output = scrolledtext.ScrolledText(self.tab_arbol, width=120, height=20, font=("Consolas", 11), state='disabled')
        self.result_output.pack(fill="both", expand=1, padx=10, pady=10)
        self.notebook.add(self.tab_arbol, text="🌳 Árbol Sintáctico")

        # Pestaña: Tokens léxicos
        self.tab_tokens = tk.Frame(self.notebook)
        self.export_tokens_btn = tk.Button(self.tab_tokens, text="⬇️ Exportar tokens a CSV", command=self.exportar_tokens_csv, font=("Segoe UI", 10, "bold"), bg="#1976d2", fg="white", activebackground="#1565c0")
        self.export_tokens_btn.pack(pady=5, anchor="e")
        self.tokens_tree = ttk.Treeview(self.tab_tokens, columns=("Tipo", "Valor", "Línea"), show="headings", height=18)
        self.tokens_tree.heading("Tipo", text="Tipo de Token")
        self.tokens_tree.heading("Valor", text="Valor")
        self.tokens_tree.heading("Línea", text="Línea")
        self.tokens_tree.column("Tipo", width=150)
        self.tokens_tree.column("Valor", width=400)
        self.tokens_tree.column("Línea", width=60)
        self.tokens_tree.pack(fill="both", expand=1, padx=10, pady=10)
        self.notebook.add(self.tab_tokens, text="🔤 Tokens Léxicos")

        # Pestaña: HTML generado
        self.tab_html = tk.Frame(self.notebook)
        self.preview_html_btn = tk.Button(self.tab_html, text="🌐 Vista previa en navegador", command=self.vista_previa_html, font=("Segoe UI", 10, "bold"), bg="#1976d2", fg="white", activebackground="#1565c0")
        self.preview_html_btn.pack(pady=5, anchor="e")
        self.html_output = scrolledtext.ScrolledText(self.tab_html, width=120, height=20, font=("Consolas", 11), state='disabled')
        self.html_output.pack(fill="both", expand=1, padx=10, pady=10)
        self.notebook.add(self.tab_html, text="🖥️ HTML Generado")

    # Aplica el tema visual seleccionado a todos los widgets
    def apply_theme(self):
        t = THEMES[self.theme]
        self.root.configure(bg=t["bg"])
        for widget in self.root.winfo_children():
            if isinstance(widget, tk.Label):
                widget.configure(bg=t["bg"], fg=t["fg"])
        # Entrada
        self.text_input.configure(bg=t["entry_bg"], fg=t["entry_fg"], insertbackground=t["fg"])
        # Botones
        for btn in [self.analyze_btn, self.clear_btn, self.file_btn, self.export_btn]:
            btn.configure(bg=t["btn"], fg="white", activebackground=t["btn_hover"])
        # Tabs
        style = ttk.Style()
        style.theme_use('default')
        style.configure('TNotebook', background=t["bg"])
        style.configure('TNotebook.Tab', background=t["tab_bg"], foreground=t["tab_fg"], font=("Segoe UI", 11, "bold"))
        # Salidas
        self.result_output.configure(bg=t["tab_bg"], fg=t["tab_fg"], insertbackground=t["tab_fg"])
        self.html_output.configure(bg=t["tab_bg"], fg=t["tab_fg"], insertbackground=t["tab_fg"])
        # Tokens
        self.tokens_tree.tag_configure('evenrow', background=t["tab_bg"])
        self.tokens_tree.tag_configure('oddrow', background="#e3e3e3" if self.theme == "claro" else "#23272f")

    # Cambia el tema (claro/oscuro)
    def set_theme(self, theme):
        self.theme = theme
        self.apply_theme()

    # Efecto hover en los botones
    def on_btn_hover(self, event):
        event.widget.configure(bg=THEMES[self.theme]["btn_hover"])

    def on_btn_leave(self, event):
        event.widget.configure(bg=THEMES[self.theme]["btn"])

    # Analiza el texto ingresado: primero léxico, luego sintáctico, y muestra resultados
    import lexer as lexer_module

    def analizar(self):
        texto = self.text_input.get("1.0", tk.END)
        analisis = analizar_texto(texto)
        self.tokens_list = analisis["tokens"]
        self.mostrar_tokens(self.tokens_list)
        resultado = analisis["arbol"]
        errores = analisis["errores"]
        html = analisis["html"]
        if resultado is not None:
            bonito = pretty_print_tree(resultado[1] if isinstance(resultado, tuple) and resultado[0] == 'json' else resultado)
        else:
            bonito = "[NO SE PUDO PARSEAR]"

        # Mostrar mensaje de éxito o de error según corresponda
        if errores:
            self.mostrar_arbol("[ERRORES ENCONTRADOS]\n" + "\n".join(errores))
        else:
            self.mostrar_arbol("[OK] Análisis exitoso. No se encontraron errores.\n\n" + bonito)
        self.mostrar_html(html)

    # Muestra el árbol sintáctico en la pestaña correspondiente
    def mostrar_arbol(self, texto):
        self.result_output.config(state='normal')
        self.result_output.delete("1.0", tk.END)
        self.result_output.insert(tk.END, texto)
        self.result_output.config(state='disabled')

    # Muestra la lista de tokens en la pestaña correspondiente
    def mostrar_tokens(self, tokens):
        for row in self.tokens_tree.get_children():
            self.tokens_tree.delete(row)
        for i, (tipo, valor, linea) in enumerate(tokens):
            tag = 'evenrow' if i % 2 == 0 else 'oddrow'
            self.tokens_tree.insert("", "end", values=(tipo, valor, linea), tags=(tag,))

    # Muestra el HTML generado en la pestaña correspondiente
    def mostrar_html(self, html):
        self.html_output.config(state='normal')
        self.html_output.delete("1.0", tk.END)
        self.html_output.insert(tk.END, html)
        self.html_output.config(state='disabled')

    # Limpia todas las salidas y la entrada de texto
    def limpiar(self):
        self.text_input.delete("1.0", tk.END)
        self.mostrar_arbol("")
        self.mostrar_tokens([])
        self.mostrar_html("")

    # Permite cargar un archivo JSON desde el disco
    def cargar_archivo(self):
        file_path = filedialog.askopenfilename(filetypes=[("JSON files", "*.json")])
        if file_path:
            try:
                with open(file_path, encoding="utf-8") as f:
                    data = f.read()
                self.text_input.delete("1.0", tk.END)
                self.text_input.insert(tk.END, data)
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo leer el archivo:\n{e}")

    # Exporta el HTML generado a un archivo .html
    def exportar_html(self):
        html = self.html_output.get("1.0", tk.END)
        file_path = filedialog.asksaveasfilename(defaultextension=".html", filetypes=[("HTML files", "*.html")])
        if file_path:
            try:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(html)
                messagebox.showinfo("Éxito", f"Archivo HTML guardado en:\n{file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo exportar a HTML:\n{e}")

    # Exporta la lista de tokens a un archivo CSV
    def exportar_tokens_csv(self):
        if not self.tokens_list:
            messagebox.showwarning("Sin datos", "No hay tokens para exportar.")
            return
        file_path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV files", "*.csv")])
        if file_path:
            try:
                with open(file_path, "w", newline='', encoding="utf-8") as f:
                    writer = csv.writer(f)
                    writer.writerow(["Tipo de Token", "Valor", "Línea"])
                    for row in self.tokens_list:
                        writer.writerow(row)
                messagebox.showinfo("Éxito", f"Tokens exportados a:\n{file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo exportar tokens:\n{e}")

    # Exporta el árbol sintáctico a un archivo de texto
    def exportar_arbol_txt(self):
        texto = self.result_output.get("1.0", tk.END)
        if not texto.strip():
            messagebox.showwarning("Sin datos", "No hay árbol sintáctico para exportar.")
            return
        file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
        if file_path:
            try:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(texto)
                messagebox.showinfo("Éxito", f"Árbol exportado a:\n{file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo exportar árbol:\n{e}")

    # Abre una vista previa del HTML generado en el navegador
    def vista_previa_html(self):
        html = self.html_output.get("1.0", tk.END)
        if not html.strip():
            messagebox.showwarning("Sin datos", "No hay HTML para previsualizar.")
            return
        with tempfile.NamedTemporaryFile("w", delete=False, suffix=".html", encoding="utf-8") as f:
            f.write(html)
            temp_path = f.name
        webbrowser.open(f"file://{os.path.abspath(temp_path)}")

# =========================
# INICIO DEL PROGRAMA
# =========================

if __name__ == "__main__":
    from lexer import print_ascii_art, print_banner
    print_ascii_art()  # Muestra arte ASCII en consola
    print_banner()     # Muestra banner institucional en consola
    root = tk.Tk()     # Crea la ventana principal de Tkinter
    app = ModernParserApp(root)  # Inicializa la app
    # Prueba de humo del ejecutable en CI: con TPI_CERRAR_EN_MS la ventana se
    # cierra sola, así se comprueba que parser.exe arranca sin errores.
    if os.environ.get("TPI_CERRAR_EN_MS"):
        root.after(int(os.environ["TPI_CERRAR_EN_MS"]), root.destroy)
    root.mainloop()    # Ejecuta el loop principal de la interfaz
