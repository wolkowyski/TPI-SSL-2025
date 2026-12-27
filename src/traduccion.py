# =========================
# SALIDAS: ÁRBOL EN TEXTO Y TRADUCCIÓN A HTML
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

FALTA_DATO = "<span style='color:gray; font-style:italic;'>(Dato no proporcionado)</span>"

def mostrar(valor):
    # Devuelve un string HTML para mostrar valores, o un mensaje si falta el dato
    texto = "" if valor is None else str(valor)
    return texto if texto.strip() else FALTA_DATO

def enlace(url):
    return f"<a href='{url}'>{url}</a>" if url else FALTA_DATO

def imagen(url, ancho):
    return f"<img src='{url}' width='{ancho}'>" if url else FALTA_DATO

def direccion_a_html(direccion):
    if not isinstance(direccion, dict):
        # Una dirección escrita como texto es un error semántico (ya
        # informado arriba), pero el HTML tiene que poder generarse igual.
        return mostrar(direccion)
    # Acepta 'pais' con tilde o sin tilde
    pais = direccion.get('pais')
    if mostrar(pais) == FALTA_DATO:
        pais = direccion.get('país')
    return f"{mostrar(direccion.get('calle'))}, {mostrar(direccion.get('ciudad'))}, {mostrar(pais)}"

def integrante_a_html(integrante):
    cargo = mostrar(integrante.get('cargo'))
    html = f"<li><b>{mostrar(integrante.get('nombre'))}</b>"
    html += f" ({cargo})<br>" if cargo != FALTA_DATO else "<br>"
    html += f"Edad: {mostrar(integrante.get('edad'))}<br>"
    html += f"Email: {mostrar(integrante.get('email'))}<br>"
    html += f"Habilidades: {mostrar(integrante.get('habilidades'))}<br>"
    html += f"Salario: {mostrar(integrante.get('salario'))}<br>"
    if 'activo' in integrante:
        html += f"Activo: {'Sí' if integrante['activo'] else 'No'}<br>"
    else:
        html += f"Activo: {FALTA_DATO}<br>"
    return html + imagen(integrante.get('foto'), 60) + "<br></li>"

def tareas_a_html(tareas):
    if not tareas:
        return f" {FALTA_DATO}"
    html = "<table border='1' style='border-collapse:collapse;'><tr><th>Nombre</th><th>Estado</th><th>Resumen</th><th>Fecha inicio</th><th>Fecha fin</th></tr>"
    for tarea in tareas:
        celdas = [mostrar(tarea.get(clave)) for clave in ("nombre", "estado", "resumen", "fecha_inicio", "fecha_fin")]
        html += "<tr><td>" + "</td><td>".join(celdas) + "</td></tr>"
    return html + "</table>"

def proyecto_a_html(proyecto):
    html = f"<li><b>{mostrar(proyecto.get('nombre'))}</b> - Estado: {mostrar(proyecto.get('estado'))}<br>"
    html += f"Resumen: {mostrar(proyecto.get('resumen'))}<br>"
    html += f"Fecha inicio: {mostrar(proyecto.get('fecha_inicio'))} - Fecha fin: {mostrar(proyecto.get('fecha_fin'))}<br>"
    html += f"Video: {enlace(proyecto.get('video'))}<br>"
    html += f"Conclusión: {mostrar(proyecto.get('conclusion'))}<br>"
    return html + "<b>Tareas:</b>" + tareas_a_html(proyecto.get('tareas')) + "</li>"

def lista_a_html(titulo, elementos, elemento_a_html):
    items = "".join(elemento_a_html(e) for e in elementos) if elementos else f"<li>{FALTA_DATO}</li>"
    return f"<h3>{titulo}</h3><ul>{items}</ul>"

def equipo_a_html(equipo):
    html = "<div style='border:1px solid gray; padding:20px; margin-bottom:20px;'>"
    html += f"<h2>{mostrar(equipo.get('nombre_equipo'))}</h2>"
    html += f"<p><b>Identidad:</b> {imagen(equipo.get('identidad_equipo'), 100)}</p>"
    html += f"<p><b>Link:</b> {enlace(equipo.get('link'))}</p>"
    html += f"<p><b>Asignatura:</b> {mostrar(equipo.get('asignatura'))}</p>"
    html += f"<p><b>Carrera:</b> {mostrar(equipo.get('carrera'))}</p>"
    html += f"<p><b>Universidad:</b> {mostrar(equipo.get('universidad_regional'))}</p>"
    # Acepta 'dirección' con tilde o sin tilde
    html += f"<p><b>Dirección:</b> {direccion_a_html(equipo.get('direccion') or equipo.get('dirección') or None)}</p>"
    html += lista_a_html("Integrantes", equipo.get('integrantes'), integrante_a_html)
    html += lista_a_html("Proyectos", equipo.get('proyectos'), proyecto_a_html)
    return html + "</div>"

# Convierte el árbol sintáctico a HTML para mostrarlo visualmente
def json_to_html(tree, errores=None):
    # Genera una página HTML con los datos y los errores (si existen)
    html = "<html><head><meta charset='utf-8'><title>Equipos</title></head><body>"
    if errores:
        html += (
            "<div style='color:red; border:2px solid red; padding:10px; margin-bottom:20px;'>"
            "<b>Errores detectados:</b><ul>"
        )
        html += "".join(f"<li>{err}</li>" for err in errores)
        html += "</ul></div>"
    html += "<h1>Equipos</h1>"
    if not tree:
        return html + "<p>No se pudo parsear el JSON o está vacío.</p></body></html>"

    data = dict(tree[1])  # El árbol es una tupla ('json', pares)
    html += "".join(map(equipo_a_html, data.get("equipos") or [])) or "<p>No hay equipos para mostrar.</p>"

    # Pie de página con versión y firma digital
    html += f"<hr><b>Versión:</b> {mostrar(data.get('version'))}<br>"
    html += f"<b>Firma digital:</b> {mostrar(data.get('firma_digital'))}<br>"
    return html + "</body></html>"
