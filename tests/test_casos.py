"""Runs the parser over the test cases in jsons/.

Valid files must parse without syntax errors and pass the semantic check;
files with intentional errors must report at least one syntax error.
"""
import glob
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

import parser as P  # noqa: E402  (src/parser.py, not the stdlib module)


def parse(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    P.errores_sintacticos.clear()
    tree = P.parser.parse(text, lexer=P.lexer.clone())
    return tree, list(P.errores_sintacticos)


class ValidFiles(unittest.TestCase):
    def test_valid_files_parse(self):
        files = sorted(glob.glob(os.path.join(ROOT, "jsons", "JSON correctos", "*.json")))
        self.assertTrue(files)
        for path in files:
            with self.subTest(archivo=os.path.basename(path)):
                tree, errors = parse(path)
                self.assertIsNotNone(tree)
                self.assertEqual(errors, [])


class FilesWithErrors(unittest.TestCase):
    def test_syntax_errors_are_reported(self):
        files = sorted(glob.glob(os.path.join(ROOT, "jsons", "JSON test con errores", "*.json")))
        self.assertTrue(files)
        for path in files:
            with self.subTest(archivo=os.path.basename(path)):
                _, errors = parse(path)
                self.assertGreater(len(errors), 0)


if __name__ == "__main__":
    unittest.main()
