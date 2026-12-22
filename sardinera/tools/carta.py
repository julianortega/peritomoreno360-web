"""Carta de La Sardinera (Majadahonda).

Sale de `fd_carta_maj.tsv`: la carta de sala tal cual está en el TPV de Flight Director (marca «La Sardinera»,
productos activos que se venden en Majadahonda, con su precio de sala). Para actualizarla, vuelve a sacar ese
listado de Flight Director y ejecuta `python3 sardinera/tools/build.py`.

CARTA = [(id de sección, título, subtítulo, [(grupo, [(nombre, descripción, (precio, id en FD)), …]), …]), …]
Pedidos online (/pedir): cada plato manda su id de Flight Director (`fd_ids_maj.tsv`), que vuelve a calcular el
precio con su carta y cobra con el mismo TPV virtual (Redsys) que Bestial. Lo que se sirve en copa o en vaso en la
barra (cañas, copas, combinados, chupitos) no se pide online.
"""
import pathlib
import re

# Secciones de la web en este orden: (id, título, subtítulo, categoría en el TPV)
SECCIONES = [
    ("pinchos", "Pinchos y tortillas", "La tortilla de Santander, jugosa y poco hecha. Y montados sobre pan marinera.", "Pinchos y tortillas"),
    ("para-empezar", "Para empezar", "Gildas, pan y el primer bocado del norte.", "Para empezar"),
    ("lata", "Te damos la lata", "Conservas del Cantábrico y de las rías, servidas en su lata.", "Te damos la lata"),
    ("raciones", "Nuestras raciones", "Para compartir en la mesa.", "Nuestras raciones"),
    ("desayunos", "Desayunos", "Café de especialidad, tostadas y sobao pasiego.", "Desayunos"),
    ("bebidas", "Bebidas", "Caña bien tirada, vermut y vinos por copa o botella.", "Bebidas"),
    ("postres", "Postres", "", "Postres"),
]
# Los cafés, tés y zumos están en Bebidas en el TPV; en la web van con los desayunos.
A_DESAYUNOS = "Desayunos & meriendas"
# Los descafeinados (Julián 22/12/2026) van con los desayunos, en su propio grupo, después de los cafés.
A_DESAYUNOS_TAMBIEN = {"Descafeinados"}
NOMBRE_GRUPO = {A_DESAYUNOS: "Cafés, tés y zumos", "Pescado": "Del mar", "": "Y además"}
# Nombres del TPV que en la web se leen mejor de otra forma.
NOMBRE_WEB = {"Normal con cebolla": "Tortilla con cebolla", "Con bonito y mayonesa": "Tortilla con bonito y mayonesa",
              "Con jamón y queso": "Tortilla con jamón y queso"}
# Descripciones del TPV que no dicen nada en la web.
SIN_DESCRIPCION = {"Pincho.", "Ración.", "Bocatín.", "Tortilla entera.", "1 ración.", "1 porción.", "1 unidad.", "1 lata.", "Tercio"}

# Se sirven en la barra: se ven en la carta pero no se piden online.
NO_ONLINE = re.compile(r"^(Caña|Clara|Doble|Tinto de verano|Copa |Chupito |Gin tonic|Ron |Whisky |Vodka |Pacharán|Pedro Ximénez|Vermut )")

def _ids():
    ids = {}
    for linea in (pathlib.Path(__file__).parent / "fd_ids_maj.tsv").read_text().splitlines():
        if not linea.strip() or linea.startswith("#"):
            continue
        nombre, precio, pid = linea.split("|")
        ids.setdefault((nombre, round(float(precio), 2)), pid)
    return ids

IDS = _ids()

def _leer():
    filas, vistos = [], set()
    for linea in (pathlib.Path(__file__).parent / "fd_carta_maj.tsv").read_text().splitlines():
        if not linea.strip() or linea.startswith("#"):
            continue
        cat, sub, nombre, desc, precio, orden = linea.split("|")
        if nombre in vistos:      # mismo plato dado de alta dos veces en el TPV: vale el primero
            continue
        vistos.add(nombre)
        filas.append((cat, sub, nombre, desc, float(precio), int(orden)))
    return filas

def _carta():
    filas = _leer()
    out = []
    for sid, titulo, subt, cat in SECCIONES:
        mias = [f for f in filas if f[0] == cat and f[1] != A_DESAYUNOS and f[1] not in A_DESAYUNOS_TAMBIEN]
        if cat == "Desayunos":
            mias += [f for f in filas if f[1] == A_DESAYUNOS or f[1] in A_DESAYUNOS_TAMBIEN]
        grupos = {}
        for c, sub, nombre, desc, precio, orden in sorted(mias, key=lambda f: (f[1] == "", f[5])):
            g = NOMBRE_GRUPO.get(sub, sub)
            d = "" if desc in SIN_DESCRIPCION else desc
            pid = None if NO_ONLINE.match(nombre) else IDS.get((nombre, round(precio, 2)))
            grupos.setdefault(g, []).append((NOMBRE_WEB.get(nombre, nombre), d, (precio, pid)))
        if grupos:
            out.append((sid, titulo, subt, list(grupos.items())))
    return out

CARTA = _carta()

def plato(ref):
    """(precio sala, id online o None, precio domicilio o None). A domicilio todavía no: solo para recoger."""
    precio, pid = ref
    return float(precio), pid, None
