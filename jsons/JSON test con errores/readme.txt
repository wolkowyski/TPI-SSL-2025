============================
JSON MAL FORMADOS (Errores de sintaxis)
============================

1. prueba 1 (error sintaxis).json
- Falta una coma entre los objetos del array "integrantes".
- El lexer encontrara un caracter ilegal '{' donde espera una coma.

2. prueba 2 (error sintaxis).json
- Falta comillas en la clave nombre_equipo.
- Hay una coma extra despues de "activo": true, (antes de cerrar el objeto).
- El lexer encontrara un caracter ilegal o no reconocera la clave.

3. prueba 3 (error sintaxis).json
- Falta la llave de cierre final del objeto raiz.
- El lexer llegara al final del archivo esperando una llave '}'.

4. prueba 4 (error sintaxis).json
- Comillas mal cerradas en "nombre_equipo": "DB Admins, (falta la comilla de cierre).
- Falta el corchete de cierre del array y la llave final.
- El lexer encontrara un caracter ilegal o final inesperado.
