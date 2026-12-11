"""Build es/index.html (Spanish page) from index.html + tools/es.json.

Run from the repo root after editing index.html:  python3 tools/build_es.py
"""
import json, re, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
src = (root / "index.html").read_text(encoding="utf-8")
es = json.loads((root / "tools" / "es.json").read_text(encoding="utf-8"))
out = src

def sub1(old, new):
    global out
    if out.count(old) != 1:
        raise SystemExit(f"expected exactly one match for: {old[:70]}")
    out = out.replace(old, new)

# translate every element marked data-i18n="key"
def tr(m):
    key = m.group(3)
    return m.group(1) + es[key] + m.group(5) if key in es else m.group(0)
out, n = re.subn(r'(<(\w+)\b[^>]*\bdata-i18n="([\w.]+)"[^>]*>)(.*?)(</\2>)', tr, out, flags=re.S)
missing = sorted(set(re.findall(r'data-i18n="([\w.]+)"', src)) - set(es))
if missing:
    raise SystemExit(f"missing Spanish strings: {missing}")

URL = "https://allstardominicanbarbershop.com/"
sub1('<html lang="en">', '<html lang="es">')
out = re.sub(r"<title>.*?</title>", "<title>Allstar Dominican Barbershop | Barbería dominicana sin cita en Marietta, GA</title>", out, count=1)
out = re.sub(r'<meta name="description" content="[^"]*">',
    '<meta name="description" content="Barbería dominicana en Marietta, GA. Fades, tapers, line ups, barbas, diseños y cortes de niños desde $20. Sin cita, abierto 7 días. 677 Franklin Gateway SE, al lado de Casa Grande.">', out, count=1)
sub1(f'<link rel="canonical" href="{URL}">', f'<link rel="canonical" href="{URL}es/">')
sub1(f'<meta property="og:url" content="{URL}">', f'<meta property="og:url" content="{URL}es/">')
sub1('<meta property="og:locale" content="en_US">\n<meta property="og:locale:alternate" content="es_US">',
     '<meta property="og:locale" content="es_US">\n<meta property="og:locale:alternate" content="en_US">')
out = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Allstar Dominican Barbershop · Barbería en Marietta, GA">', out, count=1)
out = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="Barbería dominicana en Marietta, GA. Sin cita, los siete días de la semana en Franklin Gateway.">', out, count=1)
out = re.sub(r'<meta name="claude:search"[^>]*>\n', '', out)

# relative paths from /es/
out = out.replace('src="assets/', 'src="../assets/').replace('href="assets/', 'href="../assets/')
out = out.replace(', assets/img/', ', ../assets/img/').replace('srcset="assets/', 'srcset="../assets/')
out = out.replace('`assets/img/', '`../assets/img/')
sub1('<a href="./" hreflang="en" lang="en" aria-current="page">EN</a>', '<a href="../" hreflang="en" lang="en">EN</a>')
sub1('<a href="es/" hreflang="es" lang="es">ES</a>', '<a href="./" hreflang="es" lang="es" aria-current="page">ES</a>')
sub1('aria-label="Photos from the shop"', 'aria-label="Fotos de la barbería"')
sub1('<span id="today-text">Walk-ins only, 7 days</span>', '<span id="today-text">Sin cita, 7 días</span>')

(root / "es").mkdir(exist_ok=True)
(root / "es" / "index.html").write_text(out, encoding="utf-8")
print(f"wrote es/index.html ({n} strings translated)")
