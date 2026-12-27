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

def validar_semantica(arbol):
    errores = []
    raiz = dict(arbol[1])
    check_obj(raiz, SCHEMA["root"], "raíz", errores)

    equipos = raiz.get("equipos", [])
    if not isinstance(equipos, list):
        errores.append("[SEMÁNTICO] 'equipos' debe ser una lista.")
        return errores
    for i, equipo in enumerate(equipos):
        path_equipo = f"equipos[{i}]"
        check_obj(equipo, SCHEMA["equipo"], path_equipo, errores)
        # La dirección es opcional
        direccion = equipo.get("dirección")
        if direccion not in (None, {}, []):
            if isinstance(direccion, dict):
                check_obj(direccion, SCHEMA["dirección"], f"{path_equipo}.dirección", errores)
            else:
                errores.append(f"[SEMÁNTICO] 'dirección' debe ser un objeto en {path_equipo}")
        integrantes = equipo.get("integrantes", [])
        if not isinstance(integrantes, list):
            errores.append(f"[SEMÁNTICO] 'integrantes' debe ser una lista en {path_equipo}")
        else:
            for j, integrante in enumerate(integrantes):
                check_obj(integrante, SCHEMA["integrante"], f"{path_equipo}.integrantes[{j}]", errores)
        proyectos = equipo.get("proyectos", [])
        if not isinstance(proyectos, list):
            errores.append(f"[SEMÁNTICO] 'proyectos' debe ser una lista en {path_equipo}")
        else:
            for k, proyecto in enumerate(proyectos):
                path_proyecto = f"{path_equipo}.proyectos[{k}]"
                check_obj(proyecto, SCHEMA["proyecto"], path_proyecto, errores)
                tareas = proyecto.get("tareas", [])
                if not isinstance(tareas, list):
                    errores.append(f"[SEMÁNTICO] 'tareas' debe ser una lista en {path_proyecto}")
                else:
                    for n, tarea in enumerate(tareas):
                        check_obj(tarea, SCHEMA["tarea"], f"{path_proyecto}.tareas[{n}]", errores)
    return errores
