# =========================
# ANÁLISIS SEMÁNTICO
# =========================
# Controla lo que la gramática no puede: que cada objeto tenga las claves de su
# esquema, en el orden pedido y con valores permitidos. Las claves del árbol son
# objetos Clave (parser.py): saben en qué línea del texto están.

import datetime          # Para validar que una fecha exista
import re                # Expresiones regulares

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

CARGOS = [
    "product analyst", "project manager", "ux designer", "marketing",
    "developer", "devops", "db admin"
]
ESTADOS = ["to do", "in progress", "canceled", "done", "on hold"]

def buscar_claves_invalidas(texto, claves_validas):
    errores = []
    linea, contado = 1, 0  # Línea del texto, contada hasta esa posición
    # Busca todas las claves tipo "algo": en el texto
    for match in re.finditer(r'"([^"]+)"\s*:', texto):
        clave = match.group(1)
        linea += texto.count('\n', contado, match.start())
        contado = match.start()
        if clave not in claves_validas:
            errores.append(f"[ERROR SEMÁNTICO] en la línea {linea}, clave inválida o mal escrita: '{clave}'")
    return errores

# =========================
# VALIDACIÓN DE VALORES
# =========================

def es_fecha_valida(fecha_str):
    try:
        datetime.datetime.strptime(fecha_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def es_url_valida(url):
    return re.match(r'^https?://[^\s]+\.[^\s]+$', url) is not None

def es_email_valido(email):
    return re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', email) is not None

def es_entero(valor):
    # En Python, True y False también son int
    return isinstance(valor, int) and not isinstance(valor, bool)

# =========================
# VALIDACIÓN DE UN OBJETO CONTRA SU ESQUEMA
# =========================

def check_claves(obj, schema, path, errores):
    # Claves obligatorias que faltan y claves que el esquema no permite
    for key in schema["obligatorios"]:
        if obj.get(key) is None:
            linea = next(iter(obj)).linea  # La de su primera clave
            errores.append(f"[SEMÁNTICO] Falta la clave obligatoria '{key}' en {path} (línea {linea})")
    for key in obj:
        if key not in schema["obligatorios"] and key not in schema["opcionales"]:
            errores.append(f"[SEMÁNTICO] Clave no permitida '{key}' en {path} (línea {key.linea})")

def check_valores(obj, schema, path, errores):
    # Tipos, formatos y valores permitidos. Una clave en null cuenta como ausente.
    def valor_permitido(clave, permitidos):
        valor = obj.get(clave)
        if valor is not None and str(valor).strip().lower() not in permitidos:
            errores.append(f"[SEMÁNTICO] En {path}, el valor de '{clave}' debe ser uno de: {permitidos}. Se encontró: '{valor}'.")

    def formato(clave, es_valido, problema):
        valor = obj.get(clave)
        if valor is not None and not es_valido(str(valor)):
            errores.append(f"[SEMÁNTICO] En {path}, el campo '{clave}' no tiene {problema}. Se encontró: '{valor}'.")

    if schema is SCHEMA["integrante"]:
        if obj.get("edad") is not None and not es_entero(obj["edad"]):
            errores.append(f"[SEMÁNTICO] En {path}, el valor de 'edad' debe ser un entero (sin decimales).")
        valor_permitido("cargo", CARGOS)
    if schema is SCHEMA["proyecto"] or schema is SCHEMA["tarea"]:
        valor_permitido("estado", ESTADOS)
    for clave in ("fecha_inicio", "fecha_fin"):
        formato(clave, es_fecha_valida, "una fecha válida (YYYY-MM-DD)")
    for clave in ("link", "video"):
        formato(clave, es_url_valida, "una URL válida (debe empezar con http:// o https://)")
    formato("email", es_email_valido, "un email válido")

def check_orden(obj, schema, path, errores):
    if schema is SCHEMA["tarea"]:
        # Los tres primeros van en cualquier orden, pero antes de las fechas
        keys = list(obj)
        if "fecha_inicio" in keys and "fecha_fin" in keys:
            idx_inicio = keys.index("fecha_inicio")
            if idx_inicio > keys.index("fecha_fin"):
                errores.append(f"[SEMÁNTICO] En {path}, 'fecha_inicio' debe ir antes que 'fecha_fin'.")
            for k in ["nombre", "estado", "resumen"]:
                if k in keys and keys.index(k) > idx_inicio:
                    errores.append(f"[SEMÁNTICO] En {path}, '{k}' debe ir antes que 'fecha_inicio'.")
    elif schema["orden_estricto"]:
        esperadas = [k for k in schema["orden"] if k in obj]
        reales = [k for k in obj if k in schema["orden"]]
        # Alcanza con informar la primera clave fuera de lugar
        for esperada, real in zip(esperadas, reales):
            if esperada != real:
                errores.append(f"[SEMÁNTICO] El orden de las claves en {path} es incorrecto: '{real}' está fuera de lugar (línea {real.linea}). Debe ser: {schema['orden']}")
                break

def check_obj(obj, schema, path, errores):
    check_claves(obj, schema, path, errores)
    check_valores(obj, schema, path, errores)
    check_orden(obj, schema, path, errores)

# =========================
# RECORRIDO DEL ÁRBOL
# =========================

def validar_lista(padre, clave, path, validar_elemento, errores):
    # La lista de equipos está en la raíz: su path es solo el nombre de la clave
    elementos = padre.get(clave, [])
    if not isinstance(elementos, list):
        errores.append(f"[SEMÁNTICO] '{clave}' debe ser una lista" + (f" en {path}" if path else "."))
        return
    for i, elemento in enumerate(elementos):
        path_elemento = f"{path}.{clave}[{i}]" if path else f"{clave}[{i}]"
        if isinstance(elemento, dict):
            validar_elemento(elemento, path_elemento, errores)
        else:
            errores.append(f"[SEMÁNTICO] {path_elemento} debe ser un objeto")

def validar_tarea(tarea, path, errores):
    check_obj(tarea, SCHEMA["tarea"], path, errores)

def validar_proyecto(proyecto, path, errores):
    check_obj(proyecto, SCHEMA["proyecto"], path, errores)
    validar_lista(proyecto, "tareas", path, validar_tarea, errores)

def validar_integrante(integrante, path, errores):
    check_obj(integrante, SCHEMA["integrante"], path, errores)

def validar_equipo(equipo, path, errores):
    check_obj(equipo, SCHEMA["equipo"], path, errores)
    # La dirección es opcional
    direccion = equipo.get("dirección")
    if isinstance(direccion, dict):
        check_obj(direccion, SCHEMA["dirección"], f"{path}.dirección", errores)
    elif direccion not in (None, []):
        errores.append(f"[SEMÁNTICO] 'dirección' debe ser un objeto en {path}")
    validar_lista(equipo, "integrantes", path, validar_integrante, errores)
    validar_lista(equipo, "proyectos", path, validar_proyecto, errores)

def validar_semantica(arbol):
    errores = []
    raiz = dict(arbol[1])
    check_obj(raiz, SCHEMA["root"], "raíz", errores)
    validar_lista(raiz, "equipos", "", validar_equipo, errores)
    return errores
