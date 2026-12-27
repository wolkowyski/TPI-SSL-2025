"""Tests of the lexer, the parser, the semantic check and the HTML output.

They use the same entry point as the app's Analizar button
(parser.analizar_texto), so they check what the user sees.
"""
import glob
import io
import json
import os
import re
import sys
import tempfile
import tkinter as tk
import unittest
from contextlib import redirect_stdout
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

import interfaz  # noqa: E402
import lexer as L  # noqa: E402
import parser as P  # noqa: E402  (src/parser.py, not the stdlib module)

VALID = os.path.join(ROOT, "tests", "datos", "equipo_valido.json")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def analyze(text):
    return P.analizar_texto(text)


def of_kind(errors, kind):
    return [e for e in errors if kind in e]


def valid_data():
    with open(VALID, encoding="utf-8") as f:
        return json.load(f)


def as_text(data):
    return json.dumps(data, ensure_ascii=False, indent=2)


class GroupTestFiles(unittest.TestCase):
    """The group's own cases in jsons/."""

    def test_correct_files_have_no_lexical_or_syntax_errors(self):
        files = sorted(glob.glob(os.path.join(ROOT, "jsons", "JSON correctos", "*.json")))
        self.assertTrue(files)
        for path in files:
            with self.subTest(archivo=os.path.basename(path)):
                result = analyze(read(path))
                self.assertIsNotNone(result["arbol"])
                self.assertEqual(of_kind(result["errores"], "LÉXICO"), [])
                self.assertEqual(of_kind(result["errores"], "SINTÁCTICO"), [])

    def test_files_with_errors_report_a_syntax_error(self):
        files = sorted(glob.glob(os.path.join(ROOT, "jsons", "JSON test con errores", "*.json")))
        self.assertTrue(files)
        for path in files:
            with self.subTest(archivo=os.path.basename(path)):
                self.assertGreater(len(of_kind(analyze(read(path))["errores"], "SINTÁCTICO")), 0)

    def test_html_is_generated_for_every_file(self):
        # prueba2.json has "direccion" as plain text: building the HTML used to
        # raise AttributeError, so the app showed nothing.
        for path in sorted(glob.glob(os.path.join(ROOT, "jsons", "*", "*.json"))):
            with self.subTest(archivo=os.path.basename(path)):
                html = analyze(read(path))["html"]
                self.assertTrue(html.startswith("<html>"))
                self.assertTrue(html.endswith("</html>"))


class ValidDocument(unittest.TestCase):
    def test_valid_document_has_no_errors(self):
        result = analyze(read(VALID))
        self.assertEqual(result["errores"], [])
        self.assertIsNotNone(result["arbol"])

    def test_html_shows_the_team_and_its_projects(self):
        html = analyze(read(VALID))["html"]
        self.assertIn("The Parsing Dead", html)
        self.assertIn("<p><b>Alianza equipo:</b> Code Avengers</p>", html)
        self.assertIn("Analizador JSON", html)
        self.assertIn("Integrante 1", html)
        self.assertNotIn("Errores detectados", html)

    def test_text_direccion_is_shown_and_reported(self):
        data = valid_data()
        data["equipos"][0]["dirección"] = "French 414"
        result = analyze(as_text(data))
        self.assertIn("French 414", result["html"])
        self.assertTrue(of_kind(result["errores"], "SEMÁNTICO"))


class AnyDocument(unittest.TestCase):
    """Whatever the text has, the app answers: an exception left the window as it was, without a word."""

    PLACES = {
        "equipos[0]": ("equipos", 0),
        "equipos[0].integrantes[0]": ("equipos", 0, "integrantes", 0),
        "equipos[0].proyectos[0]": ("equipos", 0, "proyectos", 0),
        "equipos[0].proyectos[0].tareas[0]": ("equipos", 0, "proyectos", 0, "tareas", 0),
    }

    def analyze_with(self, path, value):
        data = target = valid_data()
        for step in path[:-1]:
            target = target[step]
        target[path[-1]] = value
        return analyze(as_text(data))

    def test_element_that_is_not_an_object(self):
        for name, path in self.PLACES.items():
            for value in (5, "texto", None, True, [1], [[]]):
                with self.subTest(lugar=name, valor=value):
                    result = self.analyze_with(path, value)
                    self.assertEqual(result["errores"], [f"[SEMÁNTICO] {name} debe ser un objeto"])
                    self.assertTrue(result["html"].endswith("</html>"))

    def test_text_instead_of_a_list(self):
        for *path, name in (p[:-1] for p in self.PLACES.values()):
            with self.subTest(lugar=name):
                result = self.analyze_with((*path, name), "un texto suelto")
                self.assertEqual(len(result["errores"]), 1, result["errores"])
                self.assertIn(f"'{name}' debe ser una lista", result["errores"][0])
                self.assertIn("un texto suelto", result["html"])

    def test_too_many_levels(self):
        text = read(VALID).replace('"Python, PLY, Liderazgo"', "[" * 5000 + "]" * 5000)
        self.assertEqual(analyze(text)["errores"], ["[ERROR SINTÁCTICO] demasiados objetos o listas uno dentro de otro."])


class SafeHtml(unittest.TestCase):
    """The page shows what the JSON says, and nothing of it runs in the browser."""

    def html_with(self, **values):
        data = valid_data()
        data["equipos"][0].update(values)
        return analyze(as_text(data))["html"]

    def test_marks_are_shown_as_text(self):
        html = self.html_with(carrera="<script>alert(1)</script> A & B")
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt; A &amp; B", html)
        self.assertNotIn("<script>", html)

    def test_quote_does_not_close_an_attribute(self):
        html = self.html_with(identidad_equipo="https://a.com/x.png' onerror='alert(1)")
        self.assertIn("<img src='https://a.com/x.png&#x27; onerror=&#x27;alert(1)' width='100'>", html)

    def test_only_a_web_address_is_a_link(self):
        self.assertIn("<a href='https://a.com/?b=1&amp;c=2'>", self.html_with(link="https://a.com/?b=1&c=2"))
        html = self.html_with(link="javascript:alert(1)")
        self.assertIn("<b>Link:</b> javascript:alert(1)</p>", html)

    def test_errors_are_shown_as_text(self):
        self.assertIn("inesperado '&lt;img src=x&gt;'", analyze('{"<img src=x>": 1}')["html"])


class SemanticErrors(unittest.TestCase):
    def assert_semantic(self, data, fragment):
        errors = of_kind(analyze(as_text(data))["errores"], "SEMÁNTICO")
        self.assertTrue(any(fragment in e for e in errors), errors)

    def test_missing_required_key(self):
        data = valid_data()
        del data["equipos"][0]["carrera"]
        self.assert_semantic(data, "Falta la clave obligatoria 'carrera'")

    def test_key_out_of_order(self):
        data = valid_data()
        integrante = data["equipos"][0]["integrantes"][0]
        data["equipos"][0]["integrantes"][0] = {"cargo": integrante.pop("cargo"), **integrante}
        self.assert_semantic(data, "orden de las claves en equipos[0].integrantes[0]")

    def test_cargo_outside_the_allowed_values(self):
        data = valid_data()
        data["equipos"][0]["integrantes"][0]["cargo"] = "Astronauta"
        self.assert_semantic(data, "el valor de 'cargo' debe ser uno de")

    def test_edad_must_be_an_integer(self):
        data = valid_data()
        data["equipos"][0]["integrantes"][0]["edad"] = 20.5
        self.assert_semantic(data, "'edad' debe ser un entero")

    def test_invalid_key_is_reported_when_the_file_does_not_parse(self):
        text = '{\n  "equipos": [\n    {\n      "clave_rara": 1,\n'
        errors = of_kind(analyze(text)["errores"], "clave inválida")
        self.assertTrue(any("'clave_rara'" in e and "línea 4" in e for e in errors), errors)


class ErrorLines(unittest.TestCase):
    """The line of an error is the real one, also when the same key appears many times."""

    def line_of(self, text, fragment):
        """Line that the app gives for the error that has the fragment."""
        errors = [e for e in analyze(text)["errores"] if fragment in e]
        self.assertEqual(len(errors), 1, errors)
        return int(re.search(r"línea (\d+)", errors[0])[1])

    def lines_with(self, text, start):
        return [n for n, line in enumerate(text.split("\n"), 1) if line.startswith(start)]

    def test_missing_key_gives_the_first_line_of_its_own_object(self):
        data = valid_data()
        del data["equipos"][0]["integrantes"][1]["cargo"]
        text = as_text(data)
        expected = self.lines_with(text, ' ' * 10 + '"nombre": "Integrante 2"')
        self.assertEqual([self.line_of(text, "'cargo' en equipos[0].integrantes[1]")], expected)

    def test_key_that_is_not_allowed(self):
        data = valid_data()
        for person in data["equipos"][0]["integrantes"]:
            person["version"] = "1"
        text = as_text(data)
        found = [self.line_of(text, f"'version' en equipos[0].integrantes[{n}]") for n in range(4)]
        self.assertEqual(found, self.lines_with(text, ' ' * 10 + '"version"'))

    def test_key_out_of_order(self):
        # The two projects of this file have their dates before the tasks
        text = read(os.path.join(ROOT, "src", "ejemplo.json"))
        found = [self.line_of(text, f"equipos[0].proyectos[{n}] es incorrecto") for n in range(2)]
        self.assertEqual(found, self.lines_with(text, ' ' * 10 + '"fecha_inicio"'))

    def test_lines_after_a_text_with_line_breaks(self):
        # An unclosed quote takes the next lines as part of the text
        text = '{\n  "version": "uno,\n  "firma_digital": "dos"\n  #'
        errors = analyze(text)["errores"]
        self.assertIn("[ERROR LÉXICO] Línea 3, Columna 4: carácter inesperado 'f'", errors)
        self.assertIn("[ERROR LÉXICO] Línea 4, Columna 3: carácter inesperado '#'", errors)


class Lexer(unittest.TestCase):
    def test_domain_tokens(self):
        tokens, errors = L.tokenizar(
            '{"email": "a@b.com", "link": "https://utn.edu.ar", "fecha_inicio": "2025-07-05",'
            ' "estado": "Done", "cargo": "Developer", "salario": 10.5, "activo": true}'
        )
        self.assertEqual(errors, [])
        types = [t[0] for t in tokens]
        for expected in ("EMAIL", "URL", "DATE", "DONE", "DEVELOPER", "FLOAT", "BOOL"):
            self.assertIn(expected, types)

    def test_unexpected_character_reports_line_and_column(self):
        _, errors = L.tokenizar('{\n  "version": 1,\n  #\n}')
        self.assertEqual(errors, ["[ERROR LÉXICO] Línea 3, Columna 3: carácter inesperado '#'"])

    def test_value_without_its_space_is_not_a_special_value(self):
        # PLY ignores the plain spaces of a regular expression, so "Todo" passed as "To do"
        for text in ("Todo", "Inprogress", "Onhold", "ProductAnalyst", "ProjectManager", "UXdesigner", "DBadmin"):
            self.assertEqual(L.tokenizar(f'"{text}"')[0], [("STRING", text, 1)])
        for text, token in L.special_values.items():
            self.assertEqual(L.tokenizar(f'"{text}"'), ([(token, text, 1)], []))

    def test_unclosed_quote_is_an_error(self):
        _, errors = L.tokenizar('{\n  "version": "1.0')
        self.assertEqual(errors, ["[ERROR LÉXICO] Línea 2, Columna 14: comilla sin cerrar"])

    def test_very_long_number(self):
        digits = "9" * 5000
        self.assertEqual(L.tokenizar(digits), ([("INTEGER", digits, 1)], []))

    def console(self, content, *keys):
        """What the console version answers for a file with that content, or for those keys in its menu."""
        output = io.StringIO()
        with tempfile.TemporaryDirectory() as folder, redirect_stdout(output):
            path = os.path.join(folder, "archivo.json")
            with open(path, "wb") as f:
                f.write(content)
            with mock.patch("builtins.input", side_effect=[k.replace("{}", path) for k in keys] + [EOFError] * 2):
                code = L.main([] if keys else [path])
        return code, output.getvalue()

    def test_file_with_a_byte_order_mark(self):
        code, output = self.console(b'\xef\xbb\xbf{"version": "1"}')
        self.assertEqual(code, 0)
        self.assertIn("5 tokens, sin errores léxicos", output)

    def test_file_that_is_not_utf8(self):
        content = '{"dirección": 1}'.encode("cp1252")
        self.assertEqual(self.console(content)[0], 2)
        self.assertIn("No se pudo leer el archivo", self.console(content, "1", "{}")[1])

    def test_menu_analyzes_what_was_written_when_the_input_ends(self):
        self.assertIn("3 tokens, sin errores léxicos", self.console(b"", "2", '{"equipos":')[1])

    def test_console_version_returns_an_exit_code(self):
        output = io.StringIO()
        with redirect_stdout(output):
            ok = L.main([os.path.join(ROOT, "jsons", "JSON correctos", "prueba1.json")])
            with_errors = L.main([os.path.join(ROOT, "jsons", "JSON test con errores", "prueba 2 (error sintaxis).json")])
            missing = L.main([os.path.join(ROOT, "no-existe.json")])
        self.assertEqual((ok, with_errors, missing), (0, 1, 2))
        self.assertIn("23 tokens, sin errores léxicos", output.getvalue())


def contrast(a, b):
    """Contrast ratio of two colors (WCAG): 4.5 is the least for a text, 3 for a big one."""
    def luminance(color):
        channels = [c / 65535 for c in color]
        r, g, b = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    light, dark = sorted((luminance(a), luminance(b)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


class Window(unittest.TestCase):
    def setUp(self):
        try:
            self.root = tk.Tk()
        except tk.TclError as error:
            self.skipTest(f"no screen: {error}")
        self.addCleanup(self.root.destroy)
        self.root.withdraw()
        self.app = interfaz.ModernParserApp(self.root, P.analizar_texto)

    def shown(self, widget):
        return widget.get("1.0", "end-1c")

    def analyze(self, text):
        self.app.text_input.insert("1.0", text)
        self.app.analyze_btn.invoke()

    def test_analyze_and_clear(self):
        self.analyze(read(VALID))
        self.assertTrue(self.shown(self.app.result_output).startswith("[OK] Análisis exitoso."))
        self.assertEqual(self.app.tokens_tree.item(self.app.tokens_tree.get_children()[1])["values"], ["EQUIPOS", "equipos", 2])
        self.app.clear_btn.invoke()
        for widget in (self.app.text_input, self.app.result_output, self.app.html_output):
            self.assertEqual(self.shown(widget), "")
        self.assertEqual(self.app.tokens_tree.get_children(), ())
        self.analyze('{"equipos": [5]}')
        self.assertEqual(self.shown(self.app.result_output), "[ERRORES ENCONTRADOS]\n[SEMÁNTICO] equipos[0] debe ser un objeto")

    def test_load_and_export(self):
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(interfaz, "messagebox"), \
                mock.patch.object(interfaz, "filedialog") as dialog:
            path = os.path.join(folder, "archivo")
            with open(path, "w", encoding="utf-8-sig") as f:
                f.write(read(VALID))
            dialog.askopenfilename.return_value = dialog.asksaveasfilename.return_value = path
            self.app.file_btn.invoke()
            self.assertEqual(self.shown(self.app.text_input), read(VALID))
            self.app.analyze_btn.invoke()
            for button, start in ((self.app.export_btn, "<html>"), (self.app.export_tree_btn, "[OK]"),
                                  (self.app.export_tokens_btn, "Tipo de Token,Valor,Línea")):
                button.invoke()
                self.assertTrue(read(path).startswith(start))

    def test_nothing_to_export(self):
        with mock.patch.object(interfaz, "messagebox") as message, mock.patch.object(interfaz, "filedialog") as dialog:
            for button in (self.app.export_btn, self.app.export_tree_btn, self.app.export_tokens_btn, self.app.preview_html_btn):
                button.invoke()
        self.assertEqual(message.showwarning.call_count, 4)
        dialog.asksaveasfilename.assert_not_called()

    def test_every_text_can_be_read_in_both_themes(self):
        style = interfaz.ttk.Style()
        for theme in interfaz.THEMES:
            self.app.set_theme(theme)
            tab, table = "TNotebook.Tab", "Treeview.Heading"
            pairs = [(style.lookup(name, "foreground"), style.lookup(name, "background", state))
                     for name, state in ((tab, []), (tab, ["selected"]), (table, []), (table, ["active"]), ("Treeview", []))]
            pairs += [(style.lookup("Treeview", "foreground"), self.app.tokens_tree.tag_configure(row, "background")) for row in ("evenrow", "oddrow")]
            pending = [self.root]
            while pending:
                widget = pending.pop()
                pending += widget.winfo_children()
                if isinstance(widget, (tk.Label, tk.Button, tk.Text)):
                    pairs.append((widget["fg"], widget["bg"]))
            for text, background in pairs:
                with self.subTest(tema=theme, texto=str(text), fondo=str(background)):
                    # The blue of the group's name is on a big text
                    least = 3 if str(text) == "#1976d2" else 4.5
                    self.assertGreaterEqual(contrast(self.root.winfo_rgb(text), self.root.winfo_rgb(background)), least)

    def test_window_fits_in_a_small_screen(self):
        for width, height in ((1366, 768), (1280, 720), (1024, 600)):
            with self.subTest(pantalla=(width, height)), mock.patch.object(tk.Misc, "winfo_screenwidth", return_value=width), \
                    mock.patch.object(tk.Misc, "winfo_screenheight", return_value=height):
                root = tk.Toplevel(self.root)
                interfaz.ModernParserApp(root, P.analizar_texto)
                root.update_idletasks()
                size, x, y = root.geometry().split("+")
                self.assertLessEqual(int(size.split("x")[0]), width)
                self.assertLess(int(size.split("x")[1]), height - 60)
                root.destroy()


if __name__ == "__main__":
    unittest.main()
