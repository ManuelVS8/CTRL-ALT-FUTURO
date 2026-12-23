# Web tutorial Ctrl + Alt + Futuro
- `ctrl-alt-futuro.html`: la web (un solo archivo, sin conexión). Se regenera con `python3 src/build.py`; no editar a mano.
- `src/extraer.py` PDF → `datos/*.json` (bloques con página, tamaño, negrita, enlaces). Ya ejecutado.
- `src/unidades/<id>.py`: maquetación manual. Si existe, la unidad deja de mostrarse como «sin maquetar». Modelo: `m1u1.py` (toma el texto por página y bloque, nunca lo reescribe). Para las siguientes, usar `src/piezas.py` y tomar como modelo `m1u2.py`. Imágenes en `src/img/`.
- `NOTAS` en `build.py`: defectos del propio PDF que se avisan al lector.
- Identificadores de apartado (`m1u1-1.3`) y de bloque (`b1`): no cambiarlos, las notas y marcas del docente dependen de ellos.
- `build.py` avisa si se pierde algún bloque de texto. Avisos esperables: rótulos «INTRODUCCIÓN», «PASO n», «REFERENCIAS».
- En este repositorio, la web generada está en la raíz como `index.html` (la publica GitHub Pages). Tras regenerarla, copia ahí `ctrl-alt-futuro.html`.
