"""Valida filtros.txt: cabecera, duplicados y errores de sintaxis comunes.

Uso:  python herramientas/validar.py [--subir-version]
"""
import datetime
import re
import sys
from pathlib import Path

RUTA = Path(__file__).resolve().parent.parent / "filtros.txt"
CABECERAS = ("! Title:", "! Version:", "! Expires:", "! Homepage:")
OPCIONES = {
    "script", "image", "stylesheet", "xmlhttprequest", "xhr", "subdocument", "frame",
    "media", "font", "websocket", "ping", "other", "document", "doc", "popup",
    "third-party", "3p", "first-party", "1p", "important", "all", "badfilter",
    "match-case", "domain", "from", "to", "redirect", "redirect-rule", "removeparam",
    "csp", "denyallow", "method", "header", "generichide", "ghide", "elemhide",
    "ehide", "specifichide", "shide", "inline-script", "inline-font", "popunder",
    "object", "css", "permissions", "strict1p", "strict3p", "empty", "mp4",
}
COSMETICO = re.compile(r"^(?P<dominios>[^#]*)#@?[?$]?#(?P<cuerpo>.*)$")


def revisar_linea(linea):
    m = COSMETICO.match(linea)
    if m:
        cuerpo = m.group("cuerpo")
        if not cuerpo.strip():
            return "selector vacío"
        if not m.group("dominios"):
            return "regla cosmética sin dominio (afectaría a todos los sitios)"
        if cuerpo.startswith("+js(") and not cuerpo.endswith(")"):
            return "scriptlet sin paréntesis de cierre"
        if cuerpo.count("(") != cuerpo.count(")") or cuerpo.count("[") != cuerpo.count("]"):
            return "paréntesis o corchetes sin cerrar"
        return None
    patron, _, opciones = linea.partition("$")
    patron = patron.removeprefix("@@")
    if " " in patron:
        return "espacio dentro de una regla de red"
    if len(patron.strip("|^*/")) < 4:
        return "patrón demasiado corto (bloquearía demasiado)"
    for opcion in filter(None, opciones.split(",")):
        nombre = opcion.lstrip("~").split("=", 1)[0]
        if nombre not in OPCIONES:
            return f"opción desconocida: {nombre}"
    return None


def subir_version(texto):
    hoy = datetime.date.today().strftime("%Y.%m.%d")
    m = re.search(r"^! Version: (\d{4}\.\d{2}\.\d{2})\.(\d+)$", texto, re.M)
    n = int(m.group(2)) + 1 if m and m.group(1) == hoy else 0
    nueva = f"! Version: {hoy}.{n}"
    return re.sub(r"^! Version: .*$", nueva, texto, count=1, flags=re.M), nueva


def main():
    texto = RUTA.read_text(encoding="utf-8")
    lineas = texto.splitlines()
    errores = []
    if not lineas or not lineas[0].startswith("[Adblock"):
        errores.append((1, "la primera línea debe ser [Adblock Plus 2.0]"))
    for cabecera in CABECERAS:
        if not any(l.startswith(cabecera) for l in lineas):
            errores.append((1, f"falta la cabecera '{cabecera}'"))
    vistas = {}
    reglas = 0
    for n, linea in enumerate(lineas, 1):
        if linea != linea.strip():
            errores.append((n, "espacios al inicio o al final"))
        linea = linea.strip()
        if not linea or linea.startswith("!") or linea.startswith("["):
            continue
        reglas += 1
        if linea in vistas:
            errores.append((n, f"duplicada (ya está en la línea {vistas[linea]})"))
        vistas[linea] = n
        problema = revisar_linea(linea)
        if problema:
            errores.append((n, problema))
    for n, problema in errores:
        print(f"filtros.txt:{n}: {problema}")
    if errores:
        return 1
    if "--subir-version" in sys.argv:
        texto, nueva = subir_version(texto)
        RUTA.write_text(texto, encoding="utf-8", newline="\n")
        print(nueva.removeprefix("! "))
    print(f"OK: {reglas} reglas")
    return 0


if __name__ == "__main__":
    sys.exit(main())
