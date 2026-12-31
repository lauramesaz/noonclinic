# -*- coding: utf-8 -*-
# noon Clinic · Código de página en el WhatsApp (14-dic-2026).
# Cada mensaje a nuestro WhatsApp termina en "(ref. NO-XXX)" para saber qué página trajo cada cita pagada.
# Se pone AL FINAL del build, sobre el HTML ya escrito (después de calcular las fechas del sitemap, así que no cambia
# ninguna fecha). El resto del mensaje no cambia: el código va al final. En cada página va además un script corto que
# pone el mismo código en los enlaces que se arman en vivo (resultado del test, promos, cotizador) justo en el clic.
# Forma del código: NO-<tema>[-EN] en fichas y páginas; NO-G-<tema>[-EN] en guías; NO-P-<tema> en promos (pauta).
# Nunca más de 12 caracteres. Para un tema nuevo: añadirlo a TEMAS (el primero que coincide gana; si ninguno, WEB).
import os, re

NUMERO = "573022491937"
TEMAS = [
    (r"criolipolisis|cryolipolysis", "CRIO"),
    (r"lipoabdominoplast", "LIAB"),
    (r"lipotransferencia|bbl|brazilian|butt", "BBL"),
    (r"mini-abdominoplast|mini-tummy", "MINI"),
    (r"abdominoplast|tummy|diastasis", "ABDO"),
    (r"papada-sin-cirugia|double-chin-treatment", "PAPS"),
    (r"lipopapada|chin-liposuc", "PAPA"),
    (r"lipo|liposuc", "LIPO"),
    (r"mastopexia|breast-lift", "MAST"),
    (r"reduccion|breast-reduction", "RED"),
    (r"recambio|implant-exchange", "RECA"),
    (r"aumento-de-senos|mamoplastia-de-aumento|breast-augmentation", "MAM"),
    (r"contractura-capsular|capsular-contracture", "MAM"),   # 31-dic-2026: guía de implantes, mismo tema que aumento de senos
    (r"mommy", "MOMY"),
    (r"rinomodelacion|nonsurgical-rhino", "RINM"),
    (r"rinoplastia|rhinoplasty", "RINO"),
    (r"menton|chin-and-jaw", "MAND"),
    (r"mentoplastia|chin-surgery", "MENT"),
    (r"blefaro|eyelid", "BLEF"),
    (r"otoplastia|ear-surgery", "OTO"),
    (r"hilos|thread", "HILO"),
    (r"lifting-facial|facelift", "LIFT"),
    (r"muslos|thigh", "MUSL"),
    (r"braquio|arm-lift", "BRAQ"),
    (r"bichectomia|buccal", "BICH"),
    (r"ginecomastia|gynecomastia", "GINE"),
    (r"labioplastia|labiaplasty", "LABP"),
    (r"post-bariatrica|after-weight-loss", "POSB"),
    (r"botox|toxina", "TOX"),
    (r"labios|lip-filler", "LAB"),
    (r"ojeras|under-eye", "OJER"),
    (r"acido-hialuronico|dermal-filler", "AH"),
    (r"bioestimul|biostimul", "BIO"),
    (r"skinbooster|skin-booster", "SKB"),
    (r"hifu", "HIFU"),
    (r"depilacion|hair-removal", "DEP"),
    (r"laser", "LAS"),
    (r"melasma|manchas", "MEL"),
    (r"peeling|chemical-peel", "PEEL"),
    (r"microagujas|microneedling", "MICR"),
    (r"radiofrecuencia|radiofrequency", "RF"),
    (r"plasma|prp", "PRP"),
    (r"sueroterapia|iv-therapy", "IV"),
    (r"limpieza|medical-facial", "FAC"),
    (r"nutricion|nutrition", "NUT"),
    (r"peso|weight-loss", "PESO"),
    (r"corporales|body-treatments", "CORP"),
    (r"medicina-estetica|aesthetic-medicine", "MEST"),
    (r"especialistas", "ESP"),
    (r"valoracion", "VAL"),
    (r"tu-cotizacion", "COTI"),
    (r"^ig$", "IG"),
    (r"cirugia|plastic-surgery|cirugias", "CX"),
]
_ENLACE = re.compile(r'(https://wa\.me/' + NUMERO + r'\?text=)([^"\'\s<>&]+)')
_YA = re.compile(r'(%20|\+)?(\(|%28)ref\.(%20|\+)[A-Z0-9-]+(\)|%29)')


def codigo(ruta_rel, es_guia, en):
    slug = ruta_rel[:-5]
    if slug.startswith("promos/"):
        t = next((c for p, c in TEMAS if re.search(p, slug[7:])), "")
        return ("NO-P-" + t) if t else "NO-PROMO"
    if re.search(r"aruba|curazao|curacao", slug):  # 15-dic-2026: pacientes de Aruba y Curazao, código propio
        return "NO-CARIBE" + ("-EN" if en else "")
    t = next((c for p, c in TEMAS if re.search(p, slug)), "WEB")
    c = ("NO-G-" if es_guia else "NO-") + t + ("-EN" if en else "")
    return c[:12]


def _script(c):
    return ('<script>(function(){var R=" (ref. %s)";function f(a){var h=a.getAttribute("href")||"";'
            'if(!/^https:\\/\\/wa\\.me\\/\\d/.test(h)||/(\\(|%%28)ref\\./.test(h))return;var e=encodeURIComponent(R);'
            'a.setAttribute("href",/[?&]text=/.test(h)?h.replace(/([?&]text=[^&]*)/,"$1"+e):h+(h.indexOf("?")>-1?"&":"?")+"text="+e.slice(3));}'
            'function k(ev){var a=ev.target&&ev.target.closest?ev.target.closest("a[href]"):null;if(a)f(a);}'
            'document.addEventListener("click",k,true);document.addEventListener("auxclick",k,true);})();</script>' % c)


def poner(aqui, guias=(), excluir=("capacitacion-comercial.html", "cotizador.html")):
    """Pone el código en todos los HTML públicos. guias = archivos de guías (para NO-G-). Devuelve {código: páginas}."""
    guias = set(guias)
    usados = {}
    for raiz, dirs, archivos in os.walk(aqui):
        dirs[:] = [d for d in dirs if not d.startswith((".", "_")) and d != "assets"]
        for n in archivos:
            if not n.endswith(".html"):
                continue
            ruta = os.path.join(raiz, n)
            rel = os.path.relpath(ruta, aqui).replace(os.sep, "/")
            if rel in excluir or rel.startswith("_"):
                continue
            txt = open(ruta, encoding="utf-8").read()
            if "wa.me/" + NUMERO not in txt:
                continue
            en = bool(re.search(r'<html[^>]*lang="en', txt[:600]))
            c = codigo(rel, rel in guias, en)
            suf = "%20(ref.%20" + c + ")"
            nuevo = _ENLACE.sub(lambda m: m.group(0) if _YA.search(m.group(2)) else m.group(1) + m.group(2) + suf, txt)
            if "</body>" in nuevo and "(ref. " + c + ")\";function f" not in nuevo:
                nuevo = nuevo.replace("</body>", _script(c) + "\n</body>", 1)
            if nuevo != txt:
                open(ruta, "w", encoding="utf-8").write(nuevo)
            usados.setdefault(c, []).append(rel)
    return usados
