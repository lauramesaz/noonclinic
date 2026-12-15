# -*- coding: utf-8 -*-
# Agencia SEO de noon Clinic: guías del blog. Dos públicos ("publico" en la cabecera): "eeuu" (español + inglés, viaje desde EE. UU.)
# y "colombia" (solo español: pacientes que viven en Colombia, cirugía y medicina estética).
# Los textos los escriben los agentes en _agencia-seo/articulos/<slug>.html (cabecera JSON + cuerpo HTML).
# build.py llama a generar() al final: crea cada página, los dos hubs, sitemap.xml y robots.txt.
import os, json, re, hashlib
from html import escape
from datetime import date

AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTES = os.path.join(AQUI, "_agencia-seo", "articulos")

# Qué páginas ya están en Google (lo escribe cada mañana _agencia-seo/indexacion.py con el usuario robot). Entre lecturas
# igual de relacionadas, se enlaza primero la que Google todavía no tiene: así las páginas que Google ya conoce le abren camino.
try:
    _INDEX = json.load(open(os.path.join(AQUI, "_agencia-seo", "indexacion.json"), encoding="utf-8")).get("urls", {})
except (OSError, ValueError):
    _INDEX = {}


def en_google(slug):
    """True si Google ya tiene la página (o si no hay dato: entonces no cambia el orden)."""
    return _INDEX.get("https://noon.clinic/" + slug, {}).get("en_google", True)

alt_foto = None  # build.py pone aquí su alt_foto() (descripción de cada foto para Google Imágenes)

# Ciudades objetivo (orden = prioridad). nombre_es, nombre_en, fondo
CIUDADES = {
    "miami": ("Miami y el sur de Florida", "Miami & South Florida", "seda-horizonte"),
    "nueva-york": ("Nueva York y Nueva Jersey", "New York & New Jersey", "seda-burdeos"),
    "orlando": ("Orlando y Tampa", "Orlando & Tampa", "seda-champan"),
    "houston": ("Houston", "Houston", "seda-cafe"),
    "atlanta": ("Atlanta", "Atlanta", "seda-noche"),
    "boston": ("Boston", "Boston", "seda-clara"),
}

T = {
    "es": {"hub": "pacientes-internacionales.html", "inicio": "Inicio", "hub_n": "Pacientes en EE. UU.", "por": "Equipo noon Clinic",
           "act": "Actualizado", "proc": "Procedimientos de esta guía", "rel": "Sigue leyendo", "preg": "Preguntas frecuentes",
           "aviso": "Esta guía es informativa y no reemplaza una valoración médica. La indicación, los tiempos de recuperación y la fecha de regreso los define tu especialista en persona. Todo procedimiento tiene riesgos y los resultados varían de una persona a otra.",
           "cierre": "Organicemos tu viaje", "cierre_t": "Escríbenos desde EE. UU. y armamos contigo las fechas de valoración, procedimiento y controles.",
           "boton": "Escribir por WhatsApp", "wa": "Hola, vivo en %s y quiero información para hacerme un procedimiento en noon Clinic en Medellín.",
           "wa_gen": "Hola, vivo en EE. UU. y quiero información para hacerme un procedimiento en noon Clinic en Medellín.", "ver": "Ver"},
    "en": {"hub": "international-patients.html", "inicio": "Home", "hub_n": "International patients", "por": "noon Clinic team",
           "act": "Updated", "proc": "Procedures in this guide", "rel": "Keep reading", "preg": "Frequently asked questions",
           "aviso": "This guide is for information only and does not replace a medical consultation. Your specialist decides, in person, whether a procedure is right for you, your recovery time and when you can fly home. Every procedure carries risks and results vary from person to person.",
           "cierre": "Let's plan your trip", "cierre_t": "Message us from the US and we'll set your consultation, procedure and follow-up dates with you.",
           "boton": "Message us on WhatsApp", "wa": "Hi! I live in %s and I'd like information about having a procedure at noon Clinic in Medellín.",
           "wa_gen": "Hi! I live in the US and I'd like information about having a procedure at noon Clinic in Medellín.", "ver": "Read"},
}
MESES = {"es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
         "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]}


def fecha_txt(iso, lang):
    a, m, d = (int(x) for x in iso.split("-"))
    return ("%d de %s de %d" % (d, MESES["es"][m - 1], a)) if lang == "es" else ("%s %d, %d" % (MESES["en"][m - 1], d, a))


def leer():
    """Devuelve las guías publicables, más nuevas primero."""
    out = []
    if not os.path.isdir(FUENTES):
        return out
    for nombre in sorted(os.listdir(FUENTES)):
        if not nombre.endswith(".html"):
            continue
        txt = open(os.path.join(FUENTES, nombre), encoding="utf-8").read()
        m = re.match(r"\s*<!--\s*(\{.*?\})\s*-->(.*)", txt, re.S)
        if not m:
            raise SystemExit("Guía sin cabecera JSON: " + nombre)
        g = json.loads(m.group(1))
        g["cuerpo"] = m.group(2).strip()
        if g.get("estado", "publicado") != "publicado" and not (g.get("estado") == "borrador" and os.environ.get("NOON_VISTA") == "1"):
            continue  # NOON_VISTA=1 muestra también los borradores, solo para revisarlos en local
        if g["slug"] + ".html" != nombre:
            raise SystemExit("El archivo %s debe llamarse %s.html" % (nombre, g["slug"]))
        out.append(g)
    out.sort(key=lambda g: (g.get("actualizado") or g["publicado"]), reverse=True)
    preparar(out)
    return out


# ---------------------------------------------------------------- BLOG: tema y foto de cada guía (para las tarjetas)
# Orden = prioridad: la primera regla que coincide con el slug decide el tema y la foto.
# Una guía puede fijar los suyos en la cabecera JSON con "categoria" y "foto" (ej. "noon/foto-luz").
TEMAS = [
    (r"volar|fly", "viaje", "noon/foto-luz"),
    (r"llevar|pack", "viaje", "noon/foto-detalle"),
    (r"donde-quedar|where-to-stay", "viaje", "clinica/vista-2"),
    (r"quedarse|how-long-to-stay", "viaje", "noon/foto-espera"),
    (r"acompa|companion", "viaje", "noon/foto-recepcion"),
    (r"controles|follow-up", "viaje", "noon/foto-objetos"),
    (r"elegir|choose", "seguridad", "noon/foto-consulta"),
    (r"seguro|safe", "seguridad", "clinica/recepcion"),
    (r"alerta|red-flags", "seguridad", "noon/foto-pasillo"),
    (r"viviendo-en|us-resident", "viaje", "clinica/vista"),
]
PROC_PAL = r"lipo|abdominoplastia|tummy|senos|breast|mommy|rinoplastia|rhinoplasty|blefaro|eyelid|glute|bbl|mastopexia|lift|mentoplastia"
ESTETICA_PAL = r"botox|toxina|hialuron|bioestimul|hilos|skinbooster|plasma|peeling|microagujas|limpieza-facial|melasma|manchas|laser|hifu|radiofrecuencia|criolip|sueroterapia|papada"
CATS = {"es": [("procedimientos", "Procedimientos"), ("estetica", "Medicina estética"), ("viaje", "Viaje y recuperación"), ("seguridad", "Seguridad")],
        "en": [("procedimientos", "Procedures"), ("estetica", "Aesthetic medicine"), ("viaje", "Travel & recovery"), ("seguridad", "Safety")]}
EXTRA = ["noon/foto-luz", "noon/foto-espera", "noon/foto-consulta", "noon/foto-detalle", "noon/foto-pasillo", "noon/foto-objetos", "noon/foto-recepcion"]
MESES_C = {"es": ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"],
           "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]}


def _existe(f):
    return os.path.exists(os.path.join(AQUI, "assets", f + ".jpg"))


def preparar(guias):
    """Pone a cada guía su tema (_cat) y una foto (_foto) sin repetir fotos dentro del mismo idioma.
    Se reparte de la más vieja a la más nueva, así una guía nueva nunca le cambia la foto a una vieja."""
    usadas = {"es": set(), "en": set()}
    por_slug = {g["slug"]: g for g in guias}
    for g in sorted(guias, key=lambda x: (x["publicado"], x["lang"] != "es", x["slug"])):
        regla = next((r for r in TEMAS if re.search(r[0], g["slug"])), None)
        if g.get("tipo") == "ciudad":
            cat = "ciudad"
        else:
            cat = g.get("categoria") or (regla[1] if regla else ("estetica" if re.search(ESTETICA_PAL, g["slug"]) and not re.search(PROC_PAL, g["slug"])
                                                                   else "procedimientos" if re.search(PROC_PAL + "|" + ESTETICA_PAL, g["slug"]) else "viaje"))
        g["_cat"] = cat
        par = por_slug.get(g.get("par") or "")
        if cat == "ciudad":
            g["_foto"] = "noon/" + g.get("fondo", "seda-oscura")  # las ciudades se muestran como lista, no gastan fotos
            continue
        if par and par.get("_foto") and g["lang"] == "en":
            g["_foto"] = par["_foto"]  # la versión en inglés usa la misma foto que su par en español
        else:
            opciones = ([g["foto"]] if g.get("foto") else []) + ([regla[2]] if regla else []) \
                + ["capacitacion/" + s for s in g.get("procedimientos", [])] + EXTRA
            libres = [f for f in opciones if _existe(f) and f not in usadas[g["lang"]]]
            g["_foto"] = libres[0] if libres else next((f for f in opciones if _existe(f)), "noon/" + g.get("fondo", "seda-oscura"))
        usadas[g["lang"]].add(g["_foto"])


def fecha_corta(g):
    a, m, d = (int(x) for x in (g.get("actualizado") or g["publicado"]).split("-"))
    return ("%d %s %d" % (d, MESES_C["es"][m - 1], a)) if g["lang"] == "es" else ("%s %d, %d" % (MESES_C["en"][m - 1], d, a))


def tarjeta(g, destacada=False, d=0, media=False):
    """Tarjeta del blog: foto, tema · fecha, título (con su cursiva), entrada corta y 'Leer'."""
    nombres = dict(CATS[g["lang"]])
    nombres["ciudad"] = "Por ciudad" if g["lang"] == "es" else "By city"
    meta = ("Lo más reciente · " if g["lang"] == "es" else "Latest · ") if destacada else ""
    if g.get("_ficha"):  # la ficha de un procedimiento, con la misma forma de tarjeta (sin fecha): ver relacionadas()
        return '''<a class="bl-card rev" href="%s" data-t="ficha"%s><span class="bl-foto"><img src="assets/%s.jpg" alt="%s" loading="lazy"></span>
  <span class="bl-txt"><span class="bl-meta">%s</span><span class="bl-tit">%s</span><span class="bl-desc">%s</span><span class="bl-ir">%s</span></span></a>''' % (
            g["_href"], ' style="--d:%dms"' % d if d else "", g["_foto"],
            escape(alt_foto("assets/%s.jpg" % g["_foto"], en=g["lang"] == "en") if alt_foto else ""), g["_meta"], g["h1"], g["descripcion"],
            "Ver" if g["lang"] == "es" else "See")
    return '''<a class="bl-card rev%s%s" href="%s.html" data-t="%s"%s><span class="bl-foto"><img src="assets/%s.jpg" alt="%s" loading="lazy"></span>
  <span class="bl-txt"><span class="bl-meta">%s%s · %s</span><span class="bl-tit">%s</span><span class="bl-desc">%s</span><span class="bl-ir">%s</span></span></a>''' % (
        " bl-dest" if destacada else "", " bl-media" if media else "", g["slug"], g["_cat"], ' style="--d:%dms"' % d if d else "", g["_foto"],
        escape(alt_foto("assets/%s.jpg" % g["_foto"], en=g["lang"] == "en") if alt_foto else ""),
        meta, nombres.get(g["_cat"], ""), fecha_corta(g), g["h1"].replace("<br>", " "), g.get("intro") or g["descripcion"],
        "Leer" if g["lang"] == "es" else "Read")


def bloque_lecturas(lista, ceja, titulo, lang="es", sid=""):
    """Fila de 3 tarjetas con enlace al blog (inicio, cada cirugía y el final de cada guía)."""
    if not lista:
        return ""
    blog = BLOG[lang]
    return '''<section class="sec bl-fila"%s><div class="bl-in"><header class="bl-cab"><div><p class="ceja rev">%s</p><h2 class="rev">%s</h2></div><a class="enlace rev" href="%s">%s</a></header>
<div class="bl-grid tres">%s</div></div></section>''' % (' id="%s"' % sid if sid else "", ceja, titulo, blog["archivo"], blog["ver_todo"],
                                                         "".join(tarjeta(g, d=i * 120) for i, g in enumerate(lista[:3])))


# ---------------------------------------------------------------- TEMA de cada guía (tanda de ventas 1, nov-2026)
# El "tema" es el procedimiento del que trata la guía: con él se nombra el cierre ("Tu valoración de…"), se arma la caja
# a mitad del artículo que lleva a su ficha y se eligen las lecturas del final. Sale solo: guías de las categorías
# "procedimientos" y "estetica" → su primer procedimiento. Las generales (viaje, seguridad, ciudades) no tienen tema.
# Aquí solo van las excepciones: None = sin tema; (nombre, archivo, descripción corta) = un tema que no está en el catálogo.
TEMA_PROPIO = {
    "de-que-depende-el-precio-de-una-cirugia-plastica-en-colombia": None,  # habla de todas las cirugías
    "plastic-surgery-in-colombia-cost-what-the-price-depends-on": None,
    "criolipolisis-por-zona-o-por-copa-que-preguntar-antes-de-pagar": ("Criolipólisis", "criolipolisis.html", "Grasa localizada que se elimina con frío, sin cirugía."),
}
SIGLAS = {"HIFU", "BBL", "PRP", "IV", "Botox", "Brazilian"}


def minus(nombre):
    """El nombre de un procedimiento para ir dentro de una frase: en minúscula, sin tocar siglas ni marcas."""
    return " ".join(p if p.strip("()") in SIGLAS else p.lower() for p in nombre.split())


def local(g):
    return g.get("publico") == "colombia"


# ---------------------------------------------------------------- PÁGINA MADRE de cada guía (ronda 2 SEO innovador, 30-nov-2026)
# Cada guía enlaza a su página madre y cada madre lista TODAS sus guías (se arma solo en cada build: una guía nueva aparece sola
# en su madre). Inglés → /plastic-surgery-medellin (la madre internacional). Español para quien vive en EE. UU. →
# /pacientes-internacionales. Español para quien vive en Colombia → /medicina-estetica si es de estética, si no /cirugia-plastica.
MADRES = {"plastic-surgery-medellin.html": "Plastic surgery in Medellín, Colombia", "pacientes-internacionales.html": "Cirugía plástica en Medellín viviendo en EE. UU.",
          "cirugia-plastica.html": "Cirugía plástica en Medellín", "medicina-estetica.html": "Medicina estética en Medellín"}


def madre(g):
    if g.get("madre") in MADRES:  # la guía elige su madre (ej. Aruba y Curazao: no es "viviendo en EE. UU.")
        return g["madre"]
    if g["lang"] == "en":
        return "plastic-surgery-medellin.html"
    if not local(g):
        return "pacientes-internacionales.html"
    return "medicina-estetica.html" if g.get("_cat") == "estetica" or g.get("categoria") == "estetica" else "cirugia-plastica.html"


def lista_madre(guias, archivo, ceja, titulo, extra=""):
    """Sección de una página madre en español con todas sus guías (lista de texto, la misma clase .lineas de siempre)."""
    mias = [g for g in guias if madre(g) == archivo]
    if not mias:
        return ""
    lista = '<ul class="lineas">%s</ul>' % "".join('<li class="rev"><b><a href="%s.html">%s</a></b><span>%s</span></li>' % (
        g["slug"], re.sub("<[^>]+>", "", re.sub(r"<br\s*/?>", " ", g["h1"])).strip(), g["descripcion"]) for g in mias)
    return '<section class="sec marfil" id="guias"><div class="sec-in"><header class="sec-cab"><p class="ceja rev">%s</p><h2 class="rev">%s</h2></header><div class="sec-cuerpo">%s%s</div></div></section>' % (
        ceja, titulo, lista, extra)


def ultimas(guias, lang="es", n=3, colombia_primero=False):
    """Las guías más nuevas. colombia_primero (tarjetas del inicio): primero las escritas para quien vive en Colombia
    (las más nuevas de ellas) y solo si no alcanzan, las de "si vives en Estados Unidos"."""
    mias = [g for g in guias if g["lang"] == lang and g.get("tipo") != "ciudad"]
    if colombia_primero:
        mias.sort(key=lambda g: not local(g))  # orden estable: dentro de cada grupo siguen de la más nueva a la más vieja
    return mias[:n]


def de_procedimiento(guias, slug, n=3, relleno=True):
    """Lecturas para la página de un procedimiento: primero las que tratan de él; luego (si relleno) las de quien vive
    en Colombia y después las de seguridad y viaje."""
    mias = [g for g in guias if g["lang"] == "es" and g.get("tipo") != "ciudad"]
    sobre = [g for g in mias if slug in g.get("procedimientos", [])]
    raices = [p[:4] for p in slug.split("-") if len(p) > 3]  # "lipo", "aume"…: la guía la nombra en su dirección
    sobre.sort(key=lambda g: (not any(r in g["slug"] for r in raices), g.get("procedimientos", [None])[0] != slug, g["_cat"] != "procedimientos", en_google(g["slug"])))
    if not relleno:
        return sobre[:n]
    resto = [g for g in mias if g not in sobre]
    resto.sort(key=lambda g: (not local(g), {"seguridad": 0, "viaje": 1}.get(g["_cat"], 2), en_google(g["slug"])))
    return (sobre + resto)[:n]


def generar(b):
    """b = módulo build (pagina, hero, seccion, faq, cierre, tarjetas, wa, img, lineas, frase, CX_N, TR_N, HECHAS, DOMINIO)."""
    guias = leer()
    por_slug = {g["slug"]: g for g in guias}
    for g in guias:
        if g.get("par") and g["par"] not in por_slug:
            g["par"] = None  # el par aún no existe: sin hreflang roto

    def enlace_proc(slug, lang="es"):
        p = b.CX_N.get(slug) or b.TR_N.get(slug)
        if p and lang == "en" and b.FE.en_de(slug):
            return (b.FE.FICHAS_EN[slug]["nombre"], b.FE.en_de(slug))
        return (p["nombre"], slug + ".html") if p else None

    def tema(g):
        """El procedimiento del que trata la guía: {"nombre", "href", "corto", "slug", "cat", "p"} o None si es general."""
        if "_tema" in g:
            return g["_tema"]
        t = None
        if g["slug"] in TEMA_PROPIO:
            if TEMA_PROPIO[g["slug"]]:
                n, h, c = TEMA_PROPIO[g["slug"]]
                t = {"nombre": n, "href": h, "corto": c, "slug": h[:-5], "cat": "tecnologias", "p": None}
        elif g.get("tipo") != "ciudad" and g["_cat"] in ("procedimientos", "estetica"):
            slug = next((x for x in g.get("procedimientos", []) if enlace_proc(x, g["lang"])), None)
            if slug:
                p = b.CX_N.get(slug) or b.TR_N.get(slug)
                n, h = enlace_proc(slug, g["lang"])
                en = b.FE.FICHAS_EN.get(slug) if g["lang"] == "en" and b.FE.en_de(slug) else None
                t = {"nombre": n, "href": h, "corto": (en or p)["corto"], "slug": slug, "cat": p["cat"], "p": p}
        g["_tema"] = t
        return t

    def tarjeta_ficha(g, t):
        foto = "capacitacion/" + t["slug"]
        return {"_ficha": True, "lang": g["lang"], "slug": t["slug"], "_href": t["href"], "h1": t["nombre"], "descripcion": t["corto"],
                "_foto": foto if _existe(foto) else g["_foto"],
                "_meta": ("Procedimiento" if t["slug"] in b.CX_N else "Tratamiento") if g["lang"] == "es" else ("Procedure" if t["slug"] in b.CX_N else "Treatment")}

    def relacionadas(g):
        """Las 3 lecturas del final. Una guía con tema recomienda guías del mismo procedimiento, luego las que lo
        comparten y las de su misma familia (rostro, senos, cuerpo, piel…); si no alcanzan, va la ficha del procedimiento
        y, para completar la fila, guías de su misma categoría del blog. Las generales (viaje, seguridad) recomiendan
        primero las de su misma categoría. A quien vive en Colombia no se le recomiendan guías de viaje desde EE. UU."""
        mismas = [x for x in guias if x["lang"] == g["lang"] and x["slug"] != g["slug"] and x.get("tipo") != "ciudad"]
        t = tema(g)
        if not t:
            mismas.sort(key=lambda x: (local(x) != local(g), x.get("ciudad") != g.get("ciudad") or not g.get("ciudad"), x["_cat"] != g["_cat"],
                                       not set(x.get("procedimientos", [])) & set(g.get("procedimientos", [])), en_google(x["slug"])))
            return mismas[:3]
        if local(g):
            mismas = [x for x in mismas if local(x)]
        mios = set(g.get("procedimientos", []))

        def nivel(x):
            tx = tema(x)
            if not tx:
                return 9
            if tx["slug"] == t["slug"]:
                return 0
            if t["slug"] in x.get("procedimientos", []) or tx["slug"] in mios:
                return 1
            if tx["cat"] == t["cat"]:
                return 2
            return 3 if x["_cat"] == g["_cat"] else 9
        orden = sorted(mismas, key=lambda x: (nivel(x), local(x) != local(g), en_google(x["slug"])))
        cerca = [x for x in orden if nivel(x) <= 2][:3]
        if len(cerca) < 3:
            cerca.append(tarjeta_ficha(g, t))
        return (cerca + [x for x in orden if nivel(x) == 3])[:3]

    def con_caja(g, cuerpo):
        """Caja a mitad del artículo (justo antes del tercer subtítulo, es decir, al terminar el segundo): lleva a la ficha
        del procedimiento y a WhatsApp. Sin precios. Las guías generales (viaje, seguridad, ciudades), que no tienen tema,
        llevan una caja genérica hacia la valoración y la lista de cirugías (ronda de ventas 2, 9-nov-2026)."""
        t = tema(g)
        cortes = [m.start() for m in re.finditer(r"<h2[ >]", cuerpo)]
        if len(cortes) < 3:
            return cuerpo
        en = g["lang"] == "en"
        if not t:
            # El enlace a /valoracion va con dirección desde la raíz a propósito: pagina() convierte en WhatsApp todo
            # href="valoracion.html" y aquí se quiere que la persona pueda leer cómo es la valoración.
            if en:
                ceja, tit, desc, ver, href = ("At noon Clinic", "Your consultation comes first",
                                              "Your specialist examines you in person in Medellín, tells you whether surgery makes sense for you, and you leave with a written plan.",
                                              "See procedures", b.FE.HUB_CX if b.FE.FICHAS_EN else "about-noon-clinic.html")
            else:
                ceja, tit, desc, ver, href = ("En noon Clinic", "Tu valoración, el primer paso",
                                              'El especialista te examina en persona en Medellín, te dice si la cirugía tiene sentido para ti y sales con tu plan por escrito. '
                                              '<a href="/valoracion">Así es tu valoración</a>.', "Ver cirugías", "cirugia-plastica.html")
            caja = ('<aside class="art-caja"><p class="ceja">%s</p><p class="art-caja-t">%s</p><p class="art-caja-d">%s</p>'
                    '<div class="botones"><a class="boton lleno" href="%s" target="_blank" rel="noopener">%s</a><a class="boton" href="%s">%s</a></div></aside>') % (
                ceja, tit, desc, b.wa(en=en), "Message us on WhatsApp" if en else "Escribir por WhatsApp", href, ver)
            return cuerpo[:cortes[2]] + caja + cuerpo[cortes[2]:]
        caja = ('<aside class="art-caja"><p class="ceja">%s</p><p class="art-caja-t">%s</p><p class="art-caja-d">%s</p>'
                '<div class="botones"><a class="boton lleno" href="%s" target="_blank" rel="noopener">%s</a><a class="boton" href="%s">%s</a></div></aside>') % (
            "At noon Clinic" if en else "En noon Clinic", t["nombre"], t["corto"], b.wa(en=en), "Message us on WhatsApp" if en else "Escribir por WhatsApp",
            t["href"], ("See %s" if en else "Ver %s") % minus(t["nombre"]))
        return cuerpo[:cortes[2]] + caja + cuerpo[cortes[2]:]

    def con_duena(g):
        """Tras el primer párrafo, una línea que manda a la ficha del procedimiento principal (la página dueña de
        "<procedimiento> en Medellín"), salvo que el texto ya la enlace en su primer tercio."""
        principal = next((s for s in g.get("procedimientos", []) if enlace_proc(s, g["lang"])), None)
        if not b.VISTA or not principal or g.get("tipo") == "ciudad" or g.get("sin_duena"):
            return g["cuerpo"]
        nombre, href = enlace_proc(principal, g["lang"])
        cuerpo = g["cuerpo"]
        ya = re.search(r'href="(?:https://noon\.clinic/)?%s(?:\.html)?"' % re.escape(href[:-5]), cuerpo)
        if ya and ya.start() < len(cuerpo) / 3:
            return cuerpo
        if g["lang"] == "en":
            linea = '<p class="art-duena">Everything about the %s itself (what it is, who it is for, recovery and risks) is on our <a href="%s">%s in Medellín</a> page.</p>' % (
                "procedure" if principal in b.CX_N else "treatment", href, nombre)
        else:
            ficha = b.CX_N.get(principal) or b.TR_N.get(principal)  # "ancla": el texto exacto de la búsqueda de la que la ficha es dueña
            linea = '<p class="art-duena">Todo sobre %s en sí (qué es, para quién es, recuperación y riesgos) está en <a href="%s">%s</a>.</p>' % (
                "la cirugía" if principal in b.CX_N else "el tratamiento", href, ficha.get("ancla") or nombre + " en Medellín")
        fin = cuerpo.find("</p>")
        return cuerpo[:fin + 4] + linea + cuerpo[fin + 4:] if fin >= 0 else linea + cuerpo

    for g in guias:
        t = T[g["lang"]]
        ciudad = CIUDADES.get(g.get("ciudad") or "")
        nombre_ciudad = (ciudad[0] if g["lang"] == "es" else ciudad[1]) if ciudad else None
        msj = g.get("wa_msj") or ((t["wa"] % nombre_ciudad) if nombre_ciudad else t["wa_gen"])
        procs = [x for x in (enlace_proc(s, g["lang"]) for s in g.get("procedimientos", [])) if x]
        rel = relacionadas(g)
        # T29a (15-dic-2026): "arriba" = línea bajo la entrada que lleva a la página dueña cuando Google trae a quien no es el público de
        # la guía (ej. "¿Vives en Colombia?…"); "cta_arriba" = botón de WhatsApp en la primera pantalla (el código lo pone codigos_wa.py).
        arriba = '<p class="pista rev">%s</p>' % g["arriba"] if g.get("arriba") else ""
        if g.get("cta_arriba"):
            # misma tarjeta de vidrio de las fichas (.hc): en celular la portada se ajusta y el botón queda a la vista sin tapar el menú
            en = g["lang"] == "en"
            arriba += '<div class="hc"><div class="hc-tarjeta"><a class="boton lleno" href="%s" target="_blank" rel="noopener">%s</a><p class="hc-nota">%s</p></div></div>' % (
                b.wa(en=en), "Message us on WhatsApp" if en else "Escribir por WhatsApp",
                "We reply on WhatsApp within minutes, during business hours." if en else "Te respondemos en minutos por WhatsApp, en horario de atención.")
        cuerpo = b.hero(g.get("fondo", "seda-horizonte"), g["ceja"], g["h1"], g.get("intro", ""), "alto" if arriba else "medio", arriba)
        cuerpo += '''<section class="sec marfil articulo-sec"><div class="sec-in solo articulo">
  <p class="art-meta"><a href="%s">%s</a> · %s · %s %s</p>
  %s
  %s
  %s
  <p class="art-aviso">%s</p>
</div></section>''' % (BLOG[g["lang"]]["archivo"], BLOG[g["lang"]]["nombre"], t["por"], t["act"], fecha_txt(g.get("actualizado") or g["publicado"], g["lang"]), con_caja(g, con_duena(g)),
                        ('<div class="art-procs"><p class="ceja">%s</p><div>%s</div></div>' % (t["proc"], "".join('<a href="%s">%s</a>' % (h, n) for n, h in procs))) if procs else "",
                        ('<p class="art-duena">%s <a href="%s">%s</a>.</p>' % ("This guide is part of" if g["lang"] == "en" else "Esta guía es parte de",
                                                                            madre(g), MADRES[madre(g)])),
                        t["aviso"])
        if g.get("faq"):
            cuerpo += b.seccion(t["preg"], g.get("faq_titulo") or t["preg"], b.faq([("", p, r, []) for p, r in g["faq"]]), "marfil")
        cuerpo += bloque_lecturas(rel, BLOG[g["lang"]]["nombre"], BLOG[g["lang"]]["rel_tit"], g["lang"])
        if not local(g) and not g.get("sin_ciudades"):  # quien vive en EE. UU.: las guías de cada ciudad, a un clic
            ciudades_g = {x["ciudad"]: x for x in guias if x["lang"] == g["lang"] and x.get("tipo") == "ciudad" and x.get("ciudad") and x["slug"] != g["slug"]}
            h = BLOG[g["lang"]]
            lista_c = "".join('<li class="rev"><a href="%s.html"><span class="ceja">%s</span><b>%s</b><span class="fl" aria-hidden="true">→</span></a></li>' % (
                ciudades_g[k]["slug"], h["desde"], v[0] if g["lang"] == "es" else v[1]) for k, v in CIUDADES.items() if k in ciudades_g)
            if lista_c:
                cuerpo += '<section class="sec bl-fila"><div class="bl-in"><header class="bl-cab"><div><p class="ceja rev">%s</p><h2 class="rev">%s</h2></div><a class="enlace rev" href="%s">%s</a></header><ul class="bl-ciudades">%s</ul></div></section>' % (
                    h["c_ceja"], h["c_tit"], h["hub"][0], h["hub"][1], lista_c)
        if local(g):  # quien vive en Colombia: el mismo cierre de la web (valoración presencial en Medellín), con el nombre del tema
            tg = tema(g)
            cuerpo += b.cierre("Tu valoración de <em>%s</em>" % minus(tg["nombre"]), cx=tg["p"] or {"slug": tg["slug"], "nombre": tg["nombre"]}) if tg else b.cierre()
        else:
            cuerpo += b.cierre(t["cierre"], g.get("cierre_t") or t["cierre_t"], '<a class="boton lleno" href="%s" target="_blank" rel="noopener">%s</a>' % (b.wa(msj), t["boton"]), fondo="seda-oscura",
                               nota=b.NOTA_WA_EN if g["lang"] == "en" else b.NOTA_WA)

        url = b.DOMINIO + "/" + g["slug"]
        blog_url = b.DOMINIO + "/" + BLOG[g["lang"]]["archivo"][:-5]
        esquema = [
            {"@context": "https://schema.org", "@type": "MedicalWebPage", "headline": g["title"], "description": g["descripcion"], "url": url,
             "inLanguage": "es-CO" if g["lang"] == "es" else "en-US", "datePublished": g["publicado"], "dateModified": g.get("actualizado") or g["publicado"],
             "author": {"@type": "Organization", "name": "noon Clinic", "@id": b.DOMINIO + "/#clinica"}, "publisher": {"@id": b.DOMINIO + "/#clinica"},
             "about": [{"@type": "MedicalProcedure", "name": enlace_proc(s)[0], "url": b.DOMINIO + "/" + s} for s in g.get("procedimientos", []) if enlace_proc(s)],
             "audience": {"@type": "Patient", "geographicArea": [{"@type": "Country", "name": x} for x in g["area"]] if g.get("area") else (
                 "Colombia" if local(g) else (nombre_ciudad or "United States"))}},
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "noon Clinic", "item": b.DOMINIO + "/"},
                {"@type": "ListItem", "position": 2, "name": BLOG[g["lang"]]["nombre"], "item": blog_url},
                {"@type": "ListItem", "position": 3, "name": g["title"], "item": url}]},
        ]
        if g.get("area"):  # 15-dic-2026: la clínica (mismo @id de toda la web) atiende pacientes de esos países
            esquema.append({"@context": "https://schema.org", "@type": "MedicalClinic", "@id": b.DOMINIO + "/#clinica", "name": "noon Clinic",
                            "url": b.DOMINIO + "/", "areaServed": [{"@type": "Country", "name": x} for x in g["area"]], "medicalSpecialty": "PlasticSurgery",
                            # 15-dic-2026 (Laura): la consulta con los médicos de noon puede ser en inglés. Solo en las guías con "area" (Aruba y Curazao).
                            "knowsLanguage": ["es", "en"],
                            "contactPoint": {"@type": "ContactPoint", "telephone": b.TELEFONO, "contactType": "customer service", "availableLanguage": ["es", "en"]}})
        if g.get("faq"):
            esquema.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": re.sub("<[^>]+>", "", p), "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", r)}} for p, r in g["faq"]]})
        b.pagina(g["slug"] + ".html", g["title"], g["descripcion"], cuerpo, lang=g["lang"],
                 alterna=(g["par"] + ".html") if g.get("par") else None, esquema=esquema, foto=g.get("fondo"),
                 etiquetas={"seccion": "blog" if local(g) else "internacional", "tipo": g.get("tipo", "guia"), "ciudad": g.get("ciudad") or ("colombia" if local(g) else "general")},
                 tema=minus(tema(g)["nombre"]) if tema(g) else None)

    hubs(b, guias)
    blog(b, guias)
    sitemap(b, guias)
    return len(guias)


HUB = {
    "es": {"titulo": "Cirugía plástica en Medellín viviendo en EE. UU.", "desc": "Vives en Miami, Nueva York, Orlando, Houston, Atlanta o Boston y quieres operarte en Medellín. Cómo organizar tu viaje a noon Clinic, paso a paso.",
           "ceja": "Pacientes en EE. UU.", "h1": "Vives allá.<br>Te tratas <em>aquí</em>.", "sub": "Guías para organizar tu procedimiento en Medellín desde Estados Unidos: fechas, estadía, controles y regreso.",
           "frase": "Muchos de nuestros pacientes viven fuera de Colombia. El reto no es la cirugía: es <em>organizar bien el viaje</em>.",
           "c_ceja": "Desde tu ciudad", "c_tit": "Guías por ciudad", "pasos_tit": "Cómo se organiza tu viaje",
           "pasos": [("Escríbenos antes de comprar tiquetes", "Cuéntanos qué te interesa y desde qué ciudad viajas. Adelantamos tu información por WhatsApp."),
                     ("Valoración en persona al llegar", "El especialista te examina en Medellín. Si es cirugía, te ordena los exámenes previos. La consulta con los médicos de noon puede ser en inglés."),
                     ("Procedimiento", "La cirugía se hace en quirófano, nunca en un consultorio."),
                     ("Recuperación y controles", "Te quedas en la ciudad los días que indique tu especialista."),
                     ("Regreso y seguimiento", "Vuelas cuando tu especialista lo autorice. Ya en casa, seguimos contigo por WhatsApp o videollamada.")],
           "g_ceja": "Guías", "g_tit": "Para leer antes de viajar", "sin_guias": "Muy pronto, nuevas guías para pacientes que viajan desde Estados Unidos.",
           "otro": ("international-patients.html", "Read in English"),
           "caribe": ("cirugia-plastica-en-medellin-desde-aruba-y-curazao.html", "Si vives en Aruba o Curazao")},
    "en": {"titulo": "Plastic surgery in Medellín from the US", "desc": "Living in Miami, New York, Orlando, Houston, Atlanta or Boston and considering surgery in Medellín, Colombia? How to plan your trip to noon Clinic, step by step.",
           "ceja": "International patients", "h1": "You live there.<br>You heal <em>here</em>.", "sub": "Guides to plan your procedure in Medellín, Colombia from the United States: dates, stay, follow-ups and flying home.",
           "frase": "Many of our patients live outside Colombia. Surgery isn't the hard part: <em>planning the trip well</em> is.",
           "c_ceja": "From your city", "c_tit": "City guides", "pasos_tit": "How your trip works",
           "pasos": [("Message us before you buy tickets", "Tell us what you're interested in and where you're flying from. We get your details ready on WhatsApp."),
                     ("In-person consultation when you arrive", "Your specialist examines you in Medellín and, for surgery, orders your pre-op tests. Your consultation with the doctors at noon Clinic can be in English."),
                     ("Your procedure", "Surgery is always performed in an operating room, never in a doctor's office."),
                     ("Recovery and follow-ups", "You stay in the city for the days your specialist recommends."),
                     ("Flying home and follow-up", "You fly when your specialist clears you. Once you're home, we stay in touch by WhatsApp or video call.")],
           "g_ceja": "Guides", "g_tit": "Read before you travel", "sin_guias": "New guides for patients traveling from the United States are coming soon.",
           "otro": ("pacientes-internacionales.html", "Leer en español"),
           "madre": ("plastic-surgery-medellin.html", "Plastic surgery in Medellín, Colombia: the complete guide"),
           "caribe": ("plastic-surgery-in-medellin-from-aruba-and-curacao.html", "Living in Aruba or Curaçao")},
}


def hubs(b, guias):
    for lang, h in HUB.items():
        t = T[lang]
        mias = [g for g in guias if g["lang"] == lang and not local(g)]  # las guías para quien vive en Colombia van solo en /blog
        ciudad_pag = {g["ciudad"]: g for g in mias if g.get("tipo") == "ciudad" and g.get("ciudad")}
        tiles = [("%s.html" % ciudad_pag[k]["slug"], h["c_ceja"], (v[0] if lang == "es" else v[1]), ciudad_pag[k]["ceja"], v[2])
                 for k, v in CIUDADES.items() if k in ciudad_pag]
        otras = [g for g in mias if g.get("tipo") != "ciudad"]
        lista = '<ul class="lineas">%s</ul>' % "".join(
            '<li class="rev"><b><a href="%s.html">%s</a></b><span>%s</span></li>' % (g["slug"], g["h1"].replace("<br>", " "), g["descripcion"]) for g in otras) if otras else '<p class="sub">%s</p>' % h["sin_guias"]
        cuerpo = (b.hero("seda-horizonte", h["ceja"], h["h1"], h["sub"], "alto")
                  + b.frase(h["ceja"], h["frase"], '<a class="enlace" href="%s" lang="%s">%s</a>' % (h["otro"][0], "en" if lang == "es" else "es", h["otro"][1])
                            + ((' · <a class="enlace" href="%s">%s</a>' % h["madre"]) if h.get("madre") else "")
                            + ' · <a class="enlace" href="%s">%s</a>' % h["caribe"])
                  + ('<section class="sec sin-borde" id="cities"><div class="sec-in"><header class="sec-cab"><p class="ceja rev">%s</p><h2 class="rev">%s</h2></header>%s</div></section>' % (h["c_ceja"], h["c_tit"], b.tarjetas(tiles)) if tiles else "")
                  + b.seccion(h["ceja"], h["pasos_tit"], '<ol class="tiempo num">%s</ol>' % "".join('<li class="rev"><b>%s</b><span>%s</span></li>' % x for x in h["pasos"]), "marfil")
                  + b.seccion(h["g_ceja"], h["g_tit"], lista, sid="guides")
                  + b.cierre(t["cierre"], t["cierre_t"], '<a class="boton lleno" href="%s" target="_blank" rel="noopener">%s</a>' % (b.wa(t["wa_gen"]), t["boton"]), fondo="seda-oscura", nota=b.NOTA_WA_EN if lang == "en" else b.NOTA_WA))
        esquema = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": h["titulo"], "description": h["desc"], "inLanguage": "es-CO" if lang == "es" else "en-US",
                    "hasPart": [{"@type": "WebPage", "name": g["title"], "url": b.DOMINIO + "/" + g["slug"]} for g in mias]}]
        b.pagina(t["hub"], h["titulo"], h["desc"], cuerpo, lang=lang, alterna=h["otro"][0], esquema=esquema, foto="seda-horizonte",
                 etiquetas={"seccion": "internacional", "tipo": "hub"})


BLOG = {
    "es": {"archivo": "blog.html", "nombre": "Blog", "ver_todo": "Ver todo el blog", "rel_tit": "Sigue <em>leyendo</em>.", "todo": "Todo",
           "titulo": "Blog de cirugía plástica y medicina estética", "h1": "Para leer <em>con calma</em>.",
           "desc": "Guías de noon Clinic sobre cada procedimiento, la recuperación, la seguridad y cómo organizar tu viaje a Medellín.",
           "sub": "Guías del equipo de noon Clinic para decidir con información: cada procedimiento, la recuperación, la seguridad y cómo organizar tu viaje.",
           "c_ceja": "Por ciudad", "c_tit": "Si vives en <em>Estados Unidos</em>.", "desde": "Desde", "hub": ("pacientes-internacionales.html", "Cómo organizar tu viaje"),
           "otro": "guides.html", "filtrar": "Filtrar por tema"},
    "en": {"archivo": "guides.html", "nombre": "Guides", "ver_todo": "See all guides", "rel_tit": "Keep <em>reading</em>.", "todo": "All",
           "titulo": "Guides: plastic surgery in Medellín", "h1": "Before you <em>decide</em>.",
           "desc": "noon Clinic guides on each procedure, recovery, safety and planning your trip to Medellín, Colombia from the United States.",
           "sub": "Guides from the noon Clinic team on each procedure, recovery, safety and planning your trip to Medellín from the United States.",
           "c_ceja": "By city", "c_tit": "Flying in from <em>your city</em>.", "desde": "From", "hub": ("international-patients.html", "Plan your trip"),
           "otro": "blog.html", "filtrar": "Filter by topic"},
}


def blog(b, guias):
    """Página del blog: filtros por tema, la guía más reciente en grande, las demás en tarjetas y las guías por ciudad."""
    for lang, h in BLOG.items():
        t = T[lang]
        mias = [g for g in guias if g["lang"] == lang and g.get("tipo") != "ciudad"]
        ciudades = {g["ciudad"]: g for g in guias if g["lang"] == lang and g.get("tipo") == "ciudad" and g.get("ciudad")}
        hay = {g["_cat"] for g in mias}
        filtros = '<button type="button" class="on" data-t="" aria-pressed="true">%s</button>' % h["todo"] + "".join(
            '<button type="button" data-t="%s" aria-pressed="false">%s</button>' % (k, n) for k, n in CATS[lang] if k in hay)
        # filas siempre completas: si sobran 1 o 2 tarjetas, las primeras van de a 2 por fila (más grandes) y el resto de a 3
        medias = {0: 0, 1: 4, 2: 2}[(len(mias) - 1) % 3] if len(mias) > 4 else 0
        tarjetas = "".join(tarjeta(g, destacada=(i == 0), media=(0 < i <= medias), d=((i - 1) % (2 if i <= medias else 3)) * 120 if i else 0) for i, g in enumerate(mias))
        lista_c = "".join('<li class="rev"><a href="%s.html"><span class="ceja">%s</span><b>%s</b><span class="fl" aria-hidden="true">→</span></a></li>' % (
            ciudades[k]["slug"], h["desde"], v[0] if lang == "es" else v[1]) for k, v in CIUDADES.items() if k in ciudades)
        cuerpo = (b.hero("seda-noche", h["nombre"], h["h1"], h["sub"], "medio")
                  + '<section class="sec marfil bl-pag"><div class="bl-in"><div class="bl-filtros rev" role="group" aria-label="%s">%s</div><div class="bl-grid bl-lista">%s</div></div></section>' % (h["filtrar"], filtros, tarjetas)
                  + ('<section class="sec bl-fila"><div class="bl-in"><header class="bl-cab"><div><p class="ceja rev">%s</p><h2 class="rev">%s</h2></div><a class="enlace rev" href="%s">%s</a></header><ul class="bl-ciudades">%s</ul></div></section>' % (
                      h["c_ceja"], h["c_tit"], h["hub"][0], h["hub"][1], lista_c) if lista_c else "")
                  + (b.cierre() if lang == "es" else b.cierre(t["cierre"], t["cierre_t"], '<a class="boton lleno" href="%s" target="_blank" rel="noopener">%s</a>' % (b.wa(t["wa_gen"]), t["boton"]), fondo="seda-oscura", nota=b.NOTA_WA_EN)))
        esquema = [{"@context": "https://schema.org", "@type": "Blog", "name": h["titulo"], "description": h["desc"], "url": b.DOMINIO + "/" + h["archivo"][:-5],
                    "inLanguage": "es-CO" if lang == "es" else "en-US", "publisher": {"@id": b.DOMINIO + "/#clinica"},
                    "blogPost": [{"@type": "BlogPosting", "headline": g["title"], "url": b.DOMINIO + "/" + g["slug"], "datePublished": g["publicado"],
                                  "dateModified": g.get("actualizado") or g["publicado"], "image": b.DOMINIO + "/assets/" + g["_foto"] + ".jpg"} for g in mias]}]
        b.pagina(h["archivo"], h["titulo"], h["desc"], cuerpo, lang=lang, alterna=h["otro"], esquema=esquema, foto="seda-noche",
                 etiquetas={"seccion": "blog", "tipo": "listado"})


REGISTRO_FECHAS = os.path.join(AQUI, "_lastmod.json")  # {archivo: [huella del contenido, fecha del último cambio real]}


def _huella(archivo):
    """Solo cuenta lo que es contenido: título, descripción, datos para Google y el cuerpo de la página
    (no letras, scripts ni versiones de archivos)."""
    txt = open(os.path.join(AQUI, archivo), encoding="utf-8").read()
    partes = re.findall(r"<title>.*?</title>|<meta name=\"description\"[^>]*>|<script type=\"application/ld\+json\">.*?</script>|<main>.*</main>", txt, re.S)
    return hashlib.md5(re.sub(r"\?v=[0-9a-zA-Z]+", "", "".join(partes) or txt).encode("utf-8")).hexdigest()


def fechas_reales(b, fechas_guias, hoy):
    """Fecha honesta para el sitemap: la guía usa su 'actualizado'; el resto, el día en que su contenido cambió de verdad
    (se compara la huella con la del build anterior, guardada en _lastmod.json, que va en el repositorio)."""
    try:
        reg = json.load(open(REGISTRO_FECHAS, encoding="utf-8"))
    except (OSError, ValueError):
        reg = {}
    out = {}
    for a in sorted(set(b.HECHAS)):
        h = _huella(a)
        if a in fechas_guias:
            out[a] = fechas_guias[a]
        else:
            out[a] = reg[a][1] if a in reg and reg[a][0] == h else hoy
        reg[a] = [h, out[a]]
    with open(REGISTRO_FECHAS, "w", encoding="utf-8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=0, sort_keys=True)
    return out


def poner_fechas(b, fechas):
    """Cambia las marcas de fecha de cada página (ver ACTUALIZADO en build.py) por la fecha real de su último cambio."""
    for a in sorted(set(b.HECHAS)):
        ruta = os.path.join(AQUI, a)
        txt = open(ruta, encoding="utf-8").read()
        if "<!--FECHA" not in txt and "__FECHA__" not in txt:
            continue
        f = fechas[a]
        txt = (txt.replace("<!--FECHA-->", "Actualizado el " + fecha_txt(f, "es") + ".").replace("<!--FECHA-EN-->", "Updated " + fecha_txt(f, "en") + ".")
               .replace("__FECHA__", f))
        with open(ruta, "w", encoding="utf-8") as fh:
            fh.write(txt)


# El sitemap va en 3 partes (sitemap.xml es el índice) para ver en Search Console qué grupo entra a Google y cuál no.
PARTES = [("sitemap-paginas.xml", "paginas"), ("sitemap-guias.xml", "guias"), ("sitemap-en.xml", "en")]


def sitemap(b, guias):
    hoy = date.today().isoformat()
    fechas = fechas_reales(b, {g["slug"] + ".html": g.get("actualizado") or g["publicado"] for g in guias}, hoy)
    poner_fechas(b, fechas)
    pares = {g["slug"] + ".html": g["par"] + ".html" for g in guias if g.get("par")}
    pares.update({"pacientes-internacionales.html": "international-patients.html", "international-patients.html": "pacientes-internacionales.html",
                  "blog.html": "guides.html", "guides.html": "blog.html"})
    idioma = {g["slug"] + ".html": g["lang"] for g in guias}
    idioma["international-patients.html"] = idioma["guides.html"] = "en"
    for es, en in getattr(b, "PARES_EN", {}).items():  # fichas y hubs en inglés ↔ español
        pares[es], pares[en] = en, es
        idioma[en] = "en"
    guias_es = {g["slug"] + ".html" for g in guias if g["lang"] == "es"}
    urls = {k: [] for _, k in PARTES}
    for a in sorted(set(b.HECHAS)):
        en = idioma.get(a) == "en" or '<html lang="en">' in open(os.path.join(AQUI, a), encoding="utf-8").read(200)
        parte = "en" if en else ("guias" if a in guias_es else "paginas")
        loc = b.DOMINIO + "/" + ("" if a == "index.html" else a[:-5])
        x = "  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n" % (loc, fechas[a])
        if a in pares:
            otro = pares[a]
            es_a, en_a = (a, otro) if idioma.get(a, "es") == "es" else (otro, a)
            for hl, f in (("es", es_a), ("en", en_a), ("x-default", es_a)):
                x += '    <xhtml:link rel="alternate" hreflang="%s" href="%s/%s"/>\n' % (hl, b.DOMINIO, f[:-5])
        urls[parte].append((fechas[a], x + "  </url>\n"))
    indice = ""
    for archivo, k in PARTES:
        with open(os.path.join(AQUI, archivo), "w", encoding="utf-8") as f:
            f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n%s</urlset>\n' % "".join(x for _, x in urls[k]))
        indice += "  <sitemap>\n    <loc>%s/%s</loc>\n    <lastmod>%s</lastmod>\n  </sitemap>\n" % (b.DOMINIO, archivo, max(f for f, _ in urls[k]))
    with open(os.path.join(AQUI, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</sitemapindex>\n' % indice)
    reglas = "Allow: /\nDisallow: /capacitacion-comercial\nDisallow: /cotizador\nDisallow: /_agencia-seo/\n"
    ia = ["Googlebot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "Perplexity-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
          "Google-Extended", "Applebot-Extended", "Bingbot", "meta-externalagent"]
    with open(os.path.join(AQUI, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\n" + reglas + "\n# Buscadores y asistentes con IA: bienvenidos (mismas reglas)\n"
                + "".join("User-agent: %s\n" % x for x in ia) + reglas + "\nSitemap: %s/sitemap.xml\n" % b.DOMINIO)
    llms(b, guias)


def _plano(x):
    """Texto sin etiquetas HTML (para llms.txt y llms-full.txt)."""
    return re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", x)).replace(" .", ".").replace(" ,", ",").strip()


def llms(b, guias):
    """llms.txt (ficha corta) y llms-full.txt (versión larga) para asistentes con IA (ChatGPT, Claude, Perplexity, Gemini…).
    Noche IA 29-nov-2026: primero en español (las búsquedas reales vienen de Colombia), después el resumen en inglés de siempre.
    Solo lo que ya dice la web: datos de la clínica, especialistas, fichas, preguntas. Se generan en cada build: no editar a mano."""
    d = b.DOMINIO
    wa = "https://wa.me/" + b.WHATSAPP
    def fila(slug):
        en = b.FE.en_de(slug)
        return "- [%s](%s/%s)" % (b.NOMBRE_EN[slug], d, en[:-5] if en else slug)
    def fila_es(p, quien):
        return "- [%s](%s/%s): %s Con %s." % (p["nombre"], d, p["slug"], _plano(p["corto"]), quien)
    # 15-dic-2026: pacientes de Aruba y Curazao. Respuesta directa para quien pregunte a una IA "cirugía plástica en Medellín desde Aruba/Curazao".
    hay = {g["slug"] for g in guias}
    caribe_es = ["## Pacientes de Aruba y Curazao", "",
                 "noon Clinic, en El Poblado, Medellín (Colombia), recibe pacientes que viven en Aruba y en Curazao. Desde Aruba hay vuelo directo a Medellín "
                 "(Wingo); desde Curazao, por lo general, se viaja con una conexión; las rutas cambian por temporada. La valoración es presencial en Medellín con el Dr. Fernando Ruiz, "
                 "cirujano plástico de noon Clinic, que opera en salas de cirugía habilitadas (Q2). La consulta con los médicos de noon puede ser en inglés. Por WhatsApp (%s) se escribe en español o en inglés; "
                 "después del alta el seguimiento sigue por WhatsApp o videollamada. Solo mayores de 18 años. El precio se define en la valoración y se entrega por escrito." % b.TEL_VISIBLE, "",
                 "- [Cirugía plástica en Medellín desde Aruba y Curazao](%s/cirugia-plastica-en-medellin-desde-aruba-y-curazao)" % d, ""] \
        if "cirugia-plastica-en-medellin-desde-aruba-y-curazao" in hay else []
    caribe_en = ["## Patients from Aruba and Curaçao", "",
                 "noon Clinic, in El Poblado, Medellín, Colombia, sees patients who live in Aruba and Curaçao. There is a nonstop flight from Aruba to Medellín "
                 "(Wingo); from Curaçao you usually travel with one connection; routes change by season. The consultation is in person in Medellín with Dr. Fernando Ruiz, "
                 "noon Clinic's plastic surgeon, who operates in licensed operating rooms (Q2). Your consultation with the doctors at noon Clinic can be in English. On WhatsApp (%s) you can write in Spanish or English; "
                 "after discharge, follow-up continues on WhatsApp or by video call. Patients 18 and older only. The price is set at the consultation and given in writing." % b.TEL_VISIBLE, "",
                 "- [Plastic surgery in Medellín from Aruba and Curaçao](%s/plastic-surgery-in-medellin-from-aruba-and-curacao)" % d, ""] \
        if "plastic-surgery-in-medellin-from-aruba-and-curacao" in hay else []
    es = ["# noon Clinic", "",
          "> %s WhatsApp y teléfono: %s (%s). Web oficial: %s. (English summary at the end.)" % (b.PRIMER_PARRAFO, b.TEL_VISIBLE, wa, d), "",
          "## Datos clave", ""] + ["- %s: %s" % (k, _plano(v)) for k, v in b.DATOS_ES] + [
          "- No confundir: noon Clinic no es la Clínica Medellín ni una clínica de nombre parecido en otro país. Se escribe \"noon\" en minúscula.", ""] + caribe_es + [
          "## Los médicos de noon Clinic", "",
          "Los médicos de noon Clinic son dos: el Dr. Fernando Ruiz (cirugía plástica) y la Dra. Valeria Enciso (medicina estética).", "",
          "- Dr. Fernando Ruiz, cirujano plástico: valora y opera las cirugías plásticas; el mismo especialista de la primera consulta al alta. %s/especialistas#fernando-ruiz" % d,
          "- Dra. Valeria Enciso, médica estética: valora y hace los tratamientos de medicina estética sin cirugía. %s/especialistas#valeria-enciso" % d, "",
          "## Páginas principales", "",
          "- [Qué es noon Clinic](%s/que-es-noon-clinic): dónde queda, horario, quién atiende y cómo empieza todo." % d,
          "- [Especialistas](%s/especialistas)" % d, "- [Por qué noon](%s/por-que-noon)" % d, "- [Seguridad](%s/seguridad)" % d,
          "- [Tu proceso](%s/tu-proceso)" % d, "- [Formas de pago](%s/formas-de-pago)" % d, "- [Si vienes de lejos](%s/otra-ciudad)" % d,
          "- [Operarte en Medellín desde Bogotá, Cali o Barranquilla](%s/operarte-en-medellin-desde-bogota-cali-o-barranquilla)" % d,
          "- [Preguntas frecuentes](%s/preguntas-frecuentes)" % d, "- [Blog](%s/blog)" % d, "",
          "## Cirugía plástica en Medellín (con el Dr. Fernando Ruiz)", "", "- [Todas las cirugías](%s/cirugia-plastica)" % d] + [
          fila_es(c, "el Dr. Fernando Ruiz") for c in b.CIRUGIAS_NOON] + [
          "", "## Medicina estética en Medellín (con la Dra. Valeria Enciso)", "", "- [Todos los tratamientos](%s/medicina-estetica)" % d] + [
          fila_es(t, "la Dra. Valeria Enciso") for t in b.TRATAMIENTOS] + [
          "- [Criolipólisis](%s/criolipolisis): Grasa localizada que se elimina con frío, sin cirugía ni incapacidad. Con la Dra. Valeria Enciso." % d, "",
          "## Preguntas frecuentes", ""] + ["- [%s](%s/que-es-noon-clinic#preguntas)" % (q, d) for q, r in b.FAQ_QUE_ES] + [
          "- [%s](%s/preguntas-frecuentes)" % (_plano(q), d) for c, q, r in b.FAQ_NOON] + [
          "", "## Guías en español", ""] + ["- [%s](%s/%s)" % (g["title"], d, g["slug"]) for g in guias if g["lang"] == "es"] + [
          "", "## Versión larga", "", "- %s/llms-full.txt: los datos de cada cirugía y tratamiento, tal como están publicados en la web." % d, "", ""]
    en = ["# noon Clinic (English)", "",
          "> Plastic surgery and aesthetic medicine clinic in Medellín, Colombia. Contact for patients (WhatsApp and phone): %s (%s). Website: %s" % (b.TEL_VISIBLE, wa, d), "",
          "## Key facts", ""] + ["- %s: %s" % (k, _plano(v)) for k, v in b.DATOS_EN] + [
          "- Patients: people who live in Colombia and international patients, including patients from Aruba and Curaçao.", ""] + caribe_en + [
          "## Why patients choose noon", ""] + ["- %s: %s" % (t, x) for t, x in b.RAZONES_EN] + ["",
          "## About", "", "- [About noon Clinic (English)](%s/about-noon-clinic)" % d, "- [Why noon Clinic](%s/why-noon-clinic)" % d, "- [International patients](%s/international-patients)" % d,
          "- [Specialists (Spanish)](%s/especialistas)" % d, "- [Safety (Spanish)](%s/seguridad)" % d, "",
          "## Plastic surgery", ""] + [fila(c["slug"]) for c in b.CIRUGIAS_NOON] + [
          "", "## Aesthetic medicine", ""] + [fila(t["slug"]) for t in b.TRATAMIENTOS] + [
          "- [Cryolipolysis (fat freezing)](%s/criolipolisis)" % d, "",
          "## Guides in English", ""] + ["- [%s](%s/%s)" % (g["title"], d, g["slug"]) for g in guias if g["lang"] == "en"] + [
          "", "## Contact", "", "- WhatsApp / phone: %s" % b.TEL_VISIBLE, "- WhatsApp link: %s" % wa, ""]
    with open(os.path.join(AQUI, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(es + en))
    # llms-full.txt: lo que dice cada ficha (qué es, datos de guía, para quién, recuperación, antes de decidir y preguntas)
    largo = ["# noon Clinic · versión larga para asistentes con IA", "",
             "> Todo lo de este archivo está publicado en %s. Información orientativa: no reemplaza una consulta médica; todo procedimiento tiene riesgos "
             "y los resultados varían de una persona a otra. Precios: se definen en la valoración presencial y se entregan por escrito." % d, "",
             "## Qué es noon Clinic", "", b.PRIMER_PARRAFO, "",
             "## Los médicos de noon Clinic", "",
             "- Dr. Fernando Ruiz, cirujano plástico de noon Clinic. " + " ".join(b.DETALLE_ESP["fernando-ruiz"]),
             "- Dra. Valeria Enciso, médica estética de noon Clinic. " + " ".join(b.DETALLE_ESP["valeria-enciso"]), "",
             "## La clínica", ""] + ["- %s: %s" % (k, _plano(v)) for k, v in b.DATOS_ES] + ["",
] + caribe_es + caribe_en + [
             "## Cómo es el proceso", ""] + ["%d. %s: %s" % (i, t, x) for i, (t, x) in enumerate(b.PROCESO_N, 1)] + ["",
             "## Cómo trabajamos", ""] + ["- %s: %s" % (t, x) for t, x in b.RAZONES_ES] + ["",
             "## Preguntas sobre noon Clinic", ""]
    for q, r in b.FAQ_QUE_ES + list(b.FAQ_ESP):
        largo += ["### " + q, "", _plano(r), ""]
    def ficha(p, cx):
        quien = "Dr. Fernando Ruiz, cirujano plástico" if cx else "Dra. Valeria Enciso, médica estética"
        etiquetas = ("Duración", "Anestesia", "Incapacidad aproximada", "Resultado final") if cx else ("Sesiones", "Duración de la sesión", "Recuperación", "Resultado")
        out = ["## %s en Medellín · noon Clinic" % p["nombre"], "", "- Página: %s/%s" % (d, p["slug"]), "- Quién la hace: %s." % quien,
               "- En corto: %s" % _plano(p["corto"])] + ["- %s (guía): %s" % (k, v) for k, v in zip(etiquetas, p["datos"])] + [
               "", "Qué es: " + _plano(" ".join(p["que_es"])), "", "Es para ti si:"] + ["- " + _plano(x) for x in p["ideal"]] + [""]
        if cx and p.get("recuperacion"):
            out += ["Recuperación (tiempos de guía; los exactos los da el cirujano):"] + ["- %s: %s" % (a, _plano(x)) for a, x in p["recuperacion"]] + [""]
        for h, t in p.get("todo", []):
            out += ["### " + _plano(h), "", _plano(t), ""]
        preguntas = b.preguntas_cx(p) if cx else list(p["faq"]) + list(p.get("faq_nuevas", []))
        if preguntas:
            out += ["Preguntas frecuentes:", ""]
            for q, r in preguntas:
                out += ["### " + _plano(q), "", _plano(r), ""]
        return out
    largo += ["# Cirugía plástica (con el Dr. Fernando Ruiz)", ""]
    for c in b.CIRUGIAS_NOON:
        largo += ficha(c, True)
    largo += ["# Medicina estética (con la Dra. Valeria Enciso)", ""]
    for t in b.TRATAMIENTOS:
        largo += ficha(t, False)
    with open(os.path.join(AQUI, "llms-full.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(largo))
