#!/usr/bin/env python3
"""
Genera las páginas HTML del sitio a partir de herramientas/construir/fuentes/*.html
(cabecera, menú y pie comunes + contenido de cada página).

No hace falta ejecutarlo para editar horarios, avisos, etc.: eso se hace en los
archivos de /datos (o desde el panel). Solo hace falta si cambia el menú, el pie
o la estructura de una página.

Uso:   doble clic en herramientas/3-REGENERAR-PAGINAS.bat   (o: python3 herramientas/construir/construir.py)
"""
import json, re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
FUENTES = RAIZ / "herramientas" / "construir" / "fuentes"
DATOS = RAIZ / "datos"
# Configuración de la parroquia (nombre, localidad, dominio…): datos/sitio.json
sitio = json.loads((DATOS / "sitio.json").read_text(encoding="utf-8"))
DOMINIO = sitio["dominio"].rstrip("/")

def valor_sitio(ruta):
    v = sitio
    for p in ruta.split("."):
        v = v.get(p, "") if isinstance(v, dict) else ""
    return str(v)
def con_sitio(txt):
    """Sustituye {sitio.nombre}, {sitio.direccion.calle}… por los valores de datos/sitio.json."""
    return re.sub(r"\{sitio\.([\w.]+)\}", lambda m: valor_sitio(m.group(1)), txt)

textos = json.loads((DATOS / "textos.json").read_text(encoding="utf-8"))
textos = {k: {l: con_sitio(x) if isinstance(x, str) else x for l, x in v.items()} for k, v in textos.items()}
parroquia = json.loads((DATOS / "parroquia.json").read_text(encoding="utf-8"))
horarios = json.loads((DATOS / "horarios.json").read_text(encoding="utf-8"))

ICONOS = {
 "whatsapp": ('WhatsApp', '<path d="M3 21l1.65-3.8a9 9 0 1 1 3.4 2.9L3 21"/><path d="M9 10a.5.5 0 0 0 1 0V9a.5.5 0 0 0-1 0v1a5 5 0 0 0 5 5h1a.5.5 0 0 0 0-1h-1a.5.5 0 0 0 0 1"/>'),
 "instagram": ('Instagram', '<rect x="3.6" y="3.6" width="16.8" height="16.8" rx="5"/><circle cx="12" cy="12" r="3.9"/><circle cx="17.1" cy="6.9" r="1" fill="currentColor" stroke="none"/>'),
 "facebook": ('Facebook', '<circle cx="12" cy="12" r="8.9"/><path d="M13.3 20.9v-7.3h2.4l.4-2.8h-2.8V9.2c0-.8.3-1.4 1.4-1.4h1.5V5.3c-.3 0-1.1-.1-2.1-.1-2.2 0-3.6 1.3-3.6 3.7v1.9H8v2.8h2.5v7.3" stroke-linejoin="round"/>'),
}
def svg_red(k):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONOS[k][1]}</svg>'
def redes_iconos(r):
    return '<div class="redes-iconos">' + "".join(
        f'<a class="red red--{k}" data-bind="{k}" href="{r.get(k,"")}" target="_blank" rel="noopener" aria-label="{ICONOS[k][0]}" title="{ICONOS[k][0]}">{svg_red(k)}</a>'
        for k in ("whatsapp","instagram","facebook") if r.get(k)) + '</div>'
def redes_lista(r):
    return "".join(
        f'<li><a class="red-texto" data-bind="{k}" href="{r.get(k,"")}" target="_blank" rel="noopener">{svg_red(k)}<span>{ICONOS[k][0]}</span></a></li>'
        for k in ("whatsapp","instagram","facebook") if r.get(k))

def es(clave):
    if clave not in textos:
        sys.exit(f"Falta la clave de texto: {clave}")
    return textos[clave]["es"]

def expandir(html):
    # <etiqueta ...>[[clave]]</etiqueta>  ->  con data-t y el texto en español
    def corto(m):
        etiqueta, attrs, clave = m.group(1), m.group(2) or "", m.group(3)
        return f'<{etiqueta}{attrs} data-t="{clave}">{es(clave)}</{etiqueta}>'
    html = re.sub(r"<(\w+)((?:\s[^>]*)?)>\[\[([\w.\-]+)\]\]</\1>", corto, html)
    # {{t:clave}} -> texto plano en español (para atributos)
    html = re.sub(r"\{\{t:([\w.\-]+)\}\}", lambda m: es(m.group(1)).replace('"', "&quot;"), html)
    if "[[" in html:
        sys.exit("Quedan marcadores [[...]] sin expandir (¿clave dentro de otra etiqueta?)")
    return html

NAV = [("horarios", "horarios.html", "nav.horarios"), ("avisos", "avisos.html", "nav.avisos"),
       ("oracion", "oracion.html", "nav.oracion"), ("pastoral", "pastoral.html", "nav.pastoral"),
       ("cofradias", "cofradias.html", "nav.cofradias"), ("historia", "historia.html", "nav.historia"),
       ("galeria", "galeria.html", "nav.galeria"), ("contacto", "contacto.html", "nav.contacto"),
       ("donativos", "donativos.html", "nav.donativos")]

def nav_html(pagina):
    out = []
    for pid, ruta, clave in NAV:
        actual = ' aria-current="page"' if pid == pagina else ""
        out.append(f'<li><a href="{ruta}"{actual} data-t="{clave}">{es(clave)}</a></li>')
    return "\n        ".join(out)

def jsonld():
    dias = {"lun": "Mo", "mar": "Tu", "mie": "We", "jue": "Th", "vie": "Fr", "sab": "Sa", "dom": "Su"}
    horas = []
    for c in horarios["celebraciones"]:
        if c["lugar"] == "iglesia" and c["tipo"] == "misa":
            for d in c["dias"]:
                horas.append(f'{dias[d]} {c["hora"]}')
    d = sitio.get("direccion", {})
    data = {
        "@context": "https://schema.org", "@type": "Church",
        "name": sitio["nombre"],
        "url": DOMINIO + "/",
        "description": sitio.get("descripcion", ""),
        "image": DOMINIO + "/imagenes/min/hero-1100.webp",
        "address": {"@type": "PostalAddress", "streetAddress": d.get("calle", ""), "addressLocality": d.get("localidad", sitio.get("localidad", "")),
                    "addressRegion": d.get("provincia", ""), "postalCode": d.get("cp", ""), "addressCountry": d.get("pais", "ES")},
        "geo": {"@type": "GeoCoordinates", "latitude": sitio.get("geo", {}).get("lat"), "longitude": sitio.get("geo", {}).get("lon")},
        "openingHours": horas,
        "sameAs": [v for v in (parroquia["redes"].get("instagram"), parroquia["redes"].get("facebook")) if v],
    }
    return '<script type="application/ld+json">\n' + json.dumps(data, ensure_ascii=False, indent=2) + "\n</script>"

def leer_fuente(ruta):
    txt = ruta.read_text(encoding="utf-8")
    m = re.match(r"\s*<!--(.*?)-->\s*", txt, re.S)
    meta = {}
    if m:
        for linea in m.group(1).strip().splitlines():
            if ":" in linea:
                k, v = linea.split(":", 1)
                meta[k.strip()] = v.strip()
        txt = txt[m.end():]
    return meta, txt

def main():
    base = con_sitio((FUENTES / "_base.html").read_text(encoding="utf-8"))
    if len(sitio.get("idiomas", ["es"])) < 2:
        # web en un solo idioma: fuera el selector de idiomas
        base = re.sub(r'\s*<div class="idiomas".*?</div>', "", base, count=1, flags=re.S)
    paginas = []
    for f in sorted(FUENTES.glob("*.html")):
        if f.name.startswith("_"):
            continue
        meta, cuerpo = leer_fuente(f)
        meta = {k: con_sitio(v) for k, v in meta.items()}
        cuerpo = con_sitio(cuerpo)
        salida = meta.get("salida", f.name)
        pagina = meta.get("pagina", f.stem)
        titulo = meta["titulo"] if meta.get("titulo_completo") else f'{meta["titulo"]} · {sitio["nombre_corto"]}, {sitio["localidad"]}'
        robots = meta.get("robots", "index, follow")
        ruta_canon = "" if salida == "index.html" else salida
        precarga = meta.get("precarga", "")
        extra_head = jsonld() if pagina == "inicio" else ""
        if precarga:
            extra_head += f'\n<link rel="preload" as="image" href="{precarga}" type="image/webp" fetchpriority="high">'
        html = base
        for k, v in {
            "{{TITULO}}": titulo, "{{DESCRIPCION}}": meta["descripcion"].replace('"', "&quot;"),
            "{{CANONICA}}": f"{DOMINIO}/{ruta_canon}", "{{ROBOTS}}": robots, "{{PAGINA}}": pagina,
            "{{NAV}}": nav_html(pagina), "{{EXTRA_HEAD}}": extra_head,
            "{{OG_TITULO}}": meta.get("titulo_og", meta["titulo"]),
            "{{CONTENIDO}}": cuerpo,
        }.items():
            html = html.replace(k, v)
        # datos estáticos de reserva (el script los actualiza desde /datos)
        c, r, o = parroquia["contacto"], parroquia["redes"], parroquia["obispado"]
        for k, v in {
            "{{EMAIL}}": c["email"], "{{EMAIL_WBR}}": c["email"].replace("@", "@<wbr>"), "{{DESPACHO}}": c["despacho_direccion"], "{{IBAN}}": parroquia["donativos"]["iban"],
            "{{REDES_ICONOS}}": redes_iconos(r), "{{REDES_LISTA}}": redes_lista(r), "{{INSTAGRAM}}": r.get("instagram", ""), "{{FACEBOOK}}": r.get("facebook", ""), "{{WHATSAPP}}": r.get("whatsapp", ""),
            "{{OB_TEL}}": " · ".join(f'<a href="tel:{t.replace(" ", "")}">{t}</a>' for t in o["telefonos"]),
            "{{OB_MAIL}}": "<br>".join(f'<a href="mailto:{m}">{m}</a>' for m in o["correos"]),
            "{{OB_DIR}}": o["direccion"], "{{OB_WEB}}": o["web"], "{{OB_WEB_TXT}}": re.sub(r"^https?://(www\.)?|/$", "", o["web"]),
        }.items():
            html = html.replace(k, v)
        html = expandir(html)
        (RAIZ / salida).write_text(html, encoding="utf-8")
        if robots.startswith("index"):
            paginas.append(ruta_canon)
        print("✓", salida)

    # sitemap
    from datetime import date
    hoy = date.today().isoformat()
    urls = "\n".join(
        f"  <url>\n    <loc>{DOMINIO}/{p}</loc>\n    <lastmod>{hoy}</lastmod>\n    <changefreq>{'weekly' if p in ('', 'avisos.html', 'horarios.html', 'oracion.html') else 'monthly'}</changefreq>\n    <priority>{'1.0' if p == '' else '0.7'}</priority>\n  </url>"
        for p in paginas)
    (RAIZ / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n', encoding="utf-8")
    print("✓ sitemap.xml")

    # manifiesto de la app (nombre e icono en el móvil)
    man = json.loads((RAIZ / "manifest.webmanifest").read_text(encoding="utf-8"))
    man["name"] = f'{sitio["nombre"]} · {sitio["localidad"]}'
    man["short_name"] = sitio.get("app_nombre", "Parroquia")
    man["description"] = sitio.get("descripcion", "")
    (RAIZ / "manifest.webmanifest").write_text(json.dumps(man, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("✓ manifest.webmanifest")

main()
