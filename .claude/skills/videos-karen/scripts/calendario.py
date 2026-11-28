#!/usr/bin/env python3
"""Calendario, tabla de publicación y orden de subida. Se corre desde cualquier carpeta.
  calendario.py fechas [n]                  próximas n fechas libres, marcadas «sin cara» / «con Karen» (alternancia desde el sáb 31 oct 2026)
  calendario.py fila NN "Carpeta" "gancho" ["fecha"]   agrega o reemplaza la fila NN (Hecho, Publicado = No; sin fecha conserva la que tenía)
  calendario.py tabla "Carpeta"             agrega o reemplaza su fila en tabla-publicacion.md a partir de su copy.md
  calendario.py destino NN "Nombre" ["fecha"]   imprime la carpeta «MM-AA Mes/NN - Nombre» (por mes de subida)
  calendario.py ordenar                     renumera las carpetas desde 01 en cada mes, por fecha de subida (el # del calendario no cambia)
  calendario.py revisar                     avisa si dos videos del mismo tema caen en días seguidos
La fecha se escribe como en el calendario: «sáb 14 nov 2026 (plan)»."""
import datetime as dt, os, re, sys, urllib.parse

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 4))
CAL, TAB = os.path.join(RAIZ, "calendario.md"), os.path.join(RAIZ, "tabla-publicacion.md")
MESES = "ene feb mar abr may jun jul ago sep oct nov dic".split()
DIAS = "lun mar mié jue vie sáb dom".split()
INICIO_ALTERNANCIA = dt.date(2026, 10, 31)  # sin cara; al día siguiente, con Karen
URL = "https://github.com/jeal1498/PWA-KT-Videos/raw/main/"


def leer(p): return open(p, encoding="utf-8").read()
def escribir(p, t): open(p, "w", encoding="utf-8").write(t)


def fecha(txt):
    m = re.search(r"(\d{1,2})\s+(" + "|".join(MESES) + r")[a-z]*\s*(\d{4})?", txt or "")
    if not m: return None
    return dt.date(int(m.group(3) or 2026), MESES.index(m.group(2)) + 1, int(m.group(1)))


NOMBRES_MES = "Enero Febrero Marzo Abril Mayo Junio Julio Agosto Septiembre Octubre Noviembre Diciembre".split()
def mes_carpeta(d): return f"{d.month:02d}-{d.year % 100} {NOMBRES_MES[d.month - 1]}"


def destino(nn, nombre, fe=None):
    """Carpeta final «MM-AA Mes/NN - Nombre» según la fecha (la dada o la que ya tiene la fila); sin fecha, «Sin fecha/»."""
    viejo = next((c for n, _, c in filas() if n == nn), None)
    d = fecha(fe or (viejo[3] if viejo else ""))
    print(f"{mes_carpeta(d) if d else 'Sin fecha'}/{nn} - {nombre}")


def slug(t):
    import unicodedata
    t = unicodedata.normalize("NFD", t.lower()); t = "".join(c for c in t if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:60].rstrip("-")


def ordenar():
    """Numera las carpetas desde 01 dentro de cada mes, por fecha de subida (y turno). El # del calendario (ID) no cambia."""
    seq = {}
    hk = os.path.join(RAIZ, "docs", "calendario-hooks.md")
    if os.path.exists(hk):
        for i, l in enumerate(re.findall(r"^\| \w{3} .*?\| (\d{3}) \|", leer(hk), re.M)): seq[l] = i
    filas_ = []
    for l in leer(CAL).splitlines():
        m = re.match(r"\|\s*(\d{2,3})\s*\|\s*\[([^\]]+)\]", l)
        if not m: continue
        c = [x.strip() for x in l.strip().strip("|").split("|")]; d = fecha(c[3])
        if d and os.path.isdir(os.path.join(RAIZ, m.group(2))): filas_.append((m.group(1), m.group(2), d, c[2]))
    por_mes = {}
    for id_, ruta, d, g in filas_: por_mes.setdefault(mes_carpeta(d), []).append((d, len(id_) == 3, seq.get(id_, int(id_)), id_, ruta, g))
    cambios = {}
    for mes, lst in por_mes.items():
        for k, (d, h, o, id_, ruta, g) in enumerate(sorted(lst), 1):
            nombre = os.path.basename(ruta).split(" - ", 1)[1]
            if h: nombre = slug(g) or nombre
            cambios[ruta] = (f"{mes}/{k:02d} - {nombre}", os.path.basename(ruta))
    tmp = {}
    for ruta, (nuevo, _) in cambios.items():
        if ruta != nuevo:
            t = os.path.join(RAIZ, os.path.dirname(ruta), f".tmp-{abs(hash(ruta))}"); os.rename(os.path.join(RAIZ, ruta), t); tmp[nuevo] = t
    for nuevo, t in tmp.items(): os.rename(t, os.path.join(RAIZ, nuevo))
    cal, tab = leer(CAL), leer(TAB)
    for ruta, (nuevo, viejo_base) in cambios.items():
        if ruta == nuevo: continue
        cal = cal.replace(f"[{ruta}](./{urllib.parse.quote(ruta)}/)", f"[{nuevo}](./{urllib.parse.quote(nuevo)}/)")
        tab = tab.replace("/main/" + urllib.parse.quote(ruta) + "/", "/main/" + urllib.parse.quote(nuevo) + "/")
        tab = re.sub(r"^\| " + re.escape(viejo_base) + r"(?= )", "| " + os.path.basename(nuevo), tab, flags=re.M)
    escribir(CAL, cal); escribir(TAB, tab); print(f"ordenar: {sum(1 for r,(n,_) in cambios.items() if r != n)} carpetas renumeradas")


def bonita(d): return f"{DIAS[d.weekday()]} {d.day} {MESES[d.month - 1]} {d.year}"
def tipo(d): return "sin cara" if (d - INICIO_ALTERNANCIA).days % 2 == 0 else "con Karen"


def filas():
    for l in leer(CAL).splitlines():
        m = re.match(r"\|\s*(\d\d)\s*\|\s*\[([^\]]+)\]", l)
        if m: yield m.group(1), m.group(2), [x.strip() for x in l.strip().strip("|").split("|")]


def fechas(n=6):
    usadas = {fecha(c[3]) for _, _, c in filas()} - {None}
    d = dt.date.today(); out = []
    while len(out) < n:
        d += dt.timedelta(days=1)
        if d not in usadas: out.append(d)
    for d in out: print(f"{bonita(d)} (plan) · {tipo(d)}")


def fila(nn, carpeta, gancho, fe=None):
    t = leer(CAL).splitlines(keepends=True)
    viejo = next((c for n, _, c in filas() if n == nn), None)
    fe = fe or (viejo[3] if viejo else "por definir")
    nueva = f"| {nn} | [{carpeta}](./{urllib.parse.quote(carpeta)}/) | {gancho} | {fe} | Hecho | No |\n"
    t = [l for l in t if not l.startswith(f"| {nn} |")]
    i = max([k for k, l in enumerate(t) if re.match(r"\| \d\d \|", l) and l[2:4] < nn] or
            [max(k for k, l in enumerate(t) if l.startswith("|---"))]) + 1
    t.insert(i, nueva); escribir(CAL, "".join(t)); print(f"calendario: {nueva.strip()[:90]}…")


def seccion(md, titulo):
    m = re.search(r"^## " + re.escape(titulo) + r"[^\n]*\n(.*?)(?=^## |\Z)", md, re.S | re.M)
    return m.group(1).strip() if m else ""


def tabla(carpeta):
    md = leer(os.path.join(RAIZ, carpeta, "copy.md")); br = lambda s: s.replace("\n", "<br>").replace("|", "\\|")
    tags = seccion(md, "Hashtags")
    copy = (f"**Instagram/Facebook:**<br>{br(seccion(md, 'Texto para Instagram y Facebook'))}<br><br>{tags}<br><br>"
            f"**TikTok:**<br>{br(seccion(md, 'Texto para TikTok'))}<br><br>{tags}<br><br>"
            f"**YouTube Shorts (título):**<br>{br(seccion(md, 'Título'))}")
    base = os.path.basename(carpeta)
    nueva = f"| {base} | [Descargar]({URL}{urllib.parse.quote(carpeta)}/video.mp4) | {copy} |\n"
    t = [l for l in leer(TAB).splitlines(keepends=True) if not l.startswith(f"| {base} |")]
    i = max([k for k, l in enumerate(t) if re.match(r"\| \d\d - ", l) and l[2:4] < base[:2]] or
            [max(k for k, l in enumerate(t) if l.startswith("|---"))]) + 1
    t.insert(i, nueva); escribir(TAB, "".join(t)); print(f"tabla: {carpeta}")


def revisar():
    vids = []
    for nn, carpeta, c in filas():
        d = fecha(c[3]); p = os.path.join(RAIZ, carpeta, "copy.md")
        rel = re.search(r"\|\s*Relación\s*\|\s*(.*?)\s*\|", leer(p)) if os.path.exists(p) else None
        rel = rel.group(1) if rel else ""
        base = re.search(r"(?:v2|[Vv]ersión B) del (\d\d)", rel + carpeta)
        sg = re.search(r"seguid[oa]s?\b(.*)", rel)
        evitar = set(re.findall(r"\b(\d\d)\b", sg.group(1))) if sg else set()
        if d: vids.append((d, nn, base.group(1) if base else nn, evitar))
    vids.sort(); avisos = 0
    for (d1, a, ba, ea), (d2, b, bb, eb) in zip(vids, vids[1:]):
        if (d2 - d1).days <= 1 and (ba == bb or b in ea or a in eb or bb in ea or ba in eb):
            avisos += 1; print(f"! {a} ({bonita(d1)}) y {b} ({bonita(d2)}) tratan el mismo tema y quedan seguidos")
    print("✓ ningún tema repetido en días seguidos" if not avisos else f"{avisos} aviso(s)")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    {"fechas": lambda: fechas(int(a[1]) if len(a) > 1 else 6), "fila": lambda: fila(*a[1:5]),
     "tabla": lambda: tabla(a[1]), "ordenar": ordenar, "destino": lambda: destino(*a[1:4]), "revisar": revisar}[a[0]]()
