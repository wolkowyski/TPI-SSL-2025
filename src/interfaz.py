# =========================
# INTERFAZ GRÁFICA (TKINTER)
# =========================
# Solo muestra resultados: el análisis lo hace la función que recibe la ventana.

import csv               # Para exportar tokens a CSV
import os                # Para las variables de entorno
import pathlib           # Para la dirección del archivo de la vista previa
import sys               # Para saber si es un ejecutable
import tempfile          # Para archivos temporales (vista previa HTML)
import tkinter as tk     # Para la interfaz gráfica
import webbrowser        # Para abrir la vista previa HTML en el navegador
from tkinter import ttk, filedialog, scrolledtext, messagebox  # Widgets de Tkinter para la UI
from lexer import leer_archivo  # Para abrir un .json igual que la versión de consola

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
        "tab_sel": "#d9d9d9", # Pestaña elegida y encabezado de la tabla
        "tab_hover": "#ececec", # Encabezado de la tabla al pasar el mouse
        "row": "#e3e3e3",     # Filas impares de la tabla
        "panel": "#f0f0f0",   # Fondo de la entrada, los botones y las pestañas
        "panel_fg": "black",  # Texto sobre ese fondo y en la tabla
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
        "tab_sel": "#3a404d", # Pestaña elegida y encabezado de la tabla en modo oscuro
        "tab_hover": "#4a5162", # Encabezado de la tabla al pasar el mouse en modo oscuro
        "row": "#23272f",     # Filas impares de la tabla en modo oscuro
        "panel": "#23272f",   # Fondo de la entrada, los botones y las pestañas en modo oscuro
        "panel_fg": "#f5f6fa", # Texto sobre ese fondo y en la tabla en modo oscuro
        "entry_bg": "#23272f",# Fondo de entrada en modo oscuro
        "entry_fg": "#f5f6fa" # Texto de entrada en modo oscuro
    }
}

# =========================
# CLASE PRINCIPAL DE LA APP
# =========================

class ModernParserApp:
    def __init__(self, root, analizar_texto):
        self.root = root
        self.analizar_texto = analizar_texto  # Función que analiza un texto (parser.py)
        self.theme = "claro"  # Tema por defecto
        self.tokens_list = []  # Lista de tokens reconocidos
        self.setup_ui()        # Inicializa la interfaz gráfica
        self.apply_theme()     # Aplica el tema visual seleccionado

    def setup_ui(self):
        # Configuración de la ventana principal
        self.root.title("Analizador JSON - The Parsing Dead")
        # Si la pantalla es más chica, se achica con ella: son 80 píxeles de
        # título, menú y barra de tareas
        ancho = min(1100, self.root.winfo_screenwidth())
        alto = min(800, self.root.winfo_screenheight() - 80)
        entra = (ancho, alto) == (1100, 800)
        self.root.geometry(f"{ancho}x{alto}" + ("" if entra else "+0+0"))

        # Menú para cambiar el tema (claro/oscuro)
        menubar = tk.Menu(self.root)
        tema_menu = tk.Menu(menubar, tearoff=0)
        tema_menu.add_command(label="Modo Claro", command=lambda: self.set_theme("claro"))
        tema_menu.add_command(label="Modo Oscuro", command=lambda: self.set_theme("oscuro"))
        menubar.add_cascade(label="Tema", menu=tema_menu)
        self.root.config(menu=menubar)

        # --- TÍTULO, SUBTÍTULO Y LEYENDA TPI ---
        title_frame = tk.Frame(self.root)
        title_frame.pack(pady=(10, 0))

        title = tk.Label(title_frame, text="🧩 Analizador JSON", font=("Segoe UI", 22, "bold"))
        title.pack(anchor="w")
        subtitle = tk.Label(title_frame, text="Sintaxis y Semántica de los Lenguajes", font=("Segoe UI", 13))
        subtitle.pack(anchor="center", pady=(0, 0), fill="x")

        grupo_label = tk.Label(title_frame, text="The Parsing Dead", font=("Segoe UI", 16, "bold", "italic"), fg="#1976d2")
        grupo_label.pack(anchor="center", pady=(5, 15), fill="x")

        # Entrada de texto para el JSON
        entry_frame = tk.Frame(self.root)
        entry_frame.pack(pady=5, fill="x", padx=20)
        self.entry_label = tk.Label(entry_frame, text="Entrada JSON:", font=("Segoe UI", 11, "bold"))
        self.entry_label.pack(anchor="w")
        self.text_input = scrolledtext.ScrolledText(entry_frame, width=120, height=10 if alto >= 640 else 4, font=("Consolas", 11))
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

        # Lo que cambia de color con el tema, además de los textos y los botones
        self.titulos = [title, subtitle]
        self.fondos = [self.root, title_frame, title, subtitle, grupo_label]
        self.paneles = [entry_frame, self.entry_label, btn_frame, self.tab_arbol, self.tab_tokens, self.tab_html]
        self.paneles += [texto.frame for texto in (self.text_input, self.result_output, self.html_output)]

    # Aplica el tema visual seleccionado a todos los widgets
    def apply_theme(self):
        t = THEMES[self.theme]
        for widget in self.fondos:
            widget.configure(bg=t["bg"])
        for widget in self.titulos:
            widget.configure(fg=t["fg"])
        for widget in self.paneles:
            widget.configure(bg=t["panel"])
        self.entry_label.configure(fg=t["panel_fg"])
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
        style.map('TNotebook.Tab', background=[("selected", t["tab_sel"])])
        style.configure('Treeview', background=t["tab_bg"], fieldbackground=t["tab_bg"], foreground=t["panel_fg"])
        style.configure('Treeview.Heading', background=t["tab_sel"], foreground=t["panel_fg"])
        style.map('Treeview.Heading', background=[("active", t["tab_hover"])])
        # Salidas
        self.result_output.configure(bg=t["tab_bg"], fg=t["tab_fg"], insertbackground=t["tab_fg"])
        self.html_output.configure(bg=t["tab_bg"], fg=t["tab_fg"], insertbackground=t["tab_fg"])
        # Tokens
        self.tokens_tree.tag_configure('evenrow', background=t["tab_bg"])
        self.tokens_tree.tag_configure('oddrow', background=t["row"])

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
    def analizar(self):
        analisis = self.analizar_texto(self.text_input.get("1.0", tk.END))
        self.tokens_list = analisis["tokens"]
        self.mostrar_tokens(self.tokens_list)
        # Mostrar mensaje de éxito o de error según corresponda
        if analisis["errores"]:
            self.mostrar_arbol("[ERRORES ENCONTRADOS]\n" + "\n".join(analisis["errores"]))
        else:
            self.mostrar_arbol("[OK] Análisis exitoso. No se encontraron errores.\n\n" + analisis["arbol_texto"])
        self.mostrar_html(analisis["html"])

    # Muestra el árbol sintáctico en la pestaña correspondiente
    def mostrar_arbol(self, texto):
        self.result_output.config(state='normal')
        self.result_output.delete("1.0", tk.END)
        self.result_output.insert(tk.END, texto)
        self.result_output.config(state='disabled')

    # Muestra la lista de tokens en la pestaña correspondiente
    def mostrar_tokens(self, tokens):
        self.tokens_tree.delete(*self.tokens_tree.get_children())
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
                data = leer_archivo(file_path)
                self.text_input.delete("1.0", tk.END)
                self.text_input.insert(tk.END, data)
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo leer el archivo:\n{e}")

    # Exporta el HTML generado a un archivo .html
    def exportar_html(self):
        html = self.html_output.get("1.0", tk.END)
        if not html.strip():
            messagebox.showwarning("Sin datos", "No hay HTML para exportar.")
            return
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
        webbrowser.open(pathlib.Path(temp_path).as_uri())

def iniciar(analizar_texto):
    # El ejecutable de Linux trae sus bibliotecas: el navegador de la vista
    # previa tiene que abrir con las del sistema
    if getattr(sys, "frozen", False):
        original = os.environ.pop("LD_LIBRARY_PATH_ORIG", None)
        os.environ.pop("LD_LIBRARY_PATH", None)
        if original:
            os.environ["LD_LIBRARY_PATH"] = original
    root = tk.Tk()     # Crea la ventana principal de Tkinter
    ModernParserApp(root, analizar_texto)  # Inicializa la app
    # Prueba de humo del ejecutable en CI: con TPI_CERRAR_EN_MS la ventana se
    # cierra sola, así se comprueba que parser.exe arranca sin errores.
    if os.environ.get("TPI_CERRAR_EN_MS"):
        root.after(int(os.environ["TPI_CERRAR_EN_MS"]), root.destroy)
    root.mainloop()    # Ejecuta el loop principal de la interfaz
