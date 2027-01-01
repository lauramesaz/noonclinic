# -*- coding: utf-8 -*-
# noon Clinic · v3 clínica completa: cirugía plástica + medicina estética, sin precios, con especialistas
# Genera todas las páginas a partir de datos.py.   Uso:  python3 build.py
import os, sys, time, json, re
from html import escape
from urllib.parse import quote
from datos import *
from datos_noon import *
import fichas_en as FE  # versión en inglés de las fichas (datos_noon_en.py)
from datos_noon_seo import _PRESUPUESTO as PRESUPUESTO_CX  # de qué depende el valor de una cirugía (sin cifras)
from tests_candidata import TESTS as TESTS_CANDIDATA  # test "¿Soy candidata?" de algunas fichas de medicina estética

AQUI = os.path.dirname(os.path.abspath(__file__))
CX = {c["slug"]: c for c in CIRUGIAS}
import hashlib
# Versión de CSS/JS (?v=) = huella de su contenido: solo cambia cuando cambian esos archivos o el catálogo,
# así una guía nueva no reescribe las 110 páginas ni les cambia la fecha en el sitemap.
_HUELLA = sorted(os.path.join("assets", f) for f in os.listdir(os.path.join(AQUI, "assets")) if f.endswith((".css", ".js")) and f != "catalogo.js") + ["datos_noon.py", "datos_noon_seo.py", "datos.py"]
V = hashlib.md5(b"".join(open(os.path.join(AQUI, r), "rb").read() for r in _HUELLA)).hexdigest()[:10]

CLARO = {"seda-clara", "seda-horizonte", "seda-champan"}  # fondos claros: texto oscuro encima
CX_N = {c["slug"]: c for c in CIRUGIAS_NOON}
TR_N = {t["slug"]: t for t in TRATAMIENTOS}
CAT_CX = {k: (n, d, f) for k, n, d, f in CATEGORIAS_CX}
CAT_ME = {k: (n, d, f) for k, n, d, f in CATEGORIAS_ME}


def msj_wa(en=False, de=None):
    """El texto con el que se abre WhatsApp desde la web. `mensaje` (lo que pasan los botones viejos) no se usa:
    todos llevan la misma frase (MENSAJE_WA en datos.py) para saber que la persona viene de la web.
    en=True: la misma frase en inglés (MENSAJE_WA_EN), para las páginas en inglés.
    de="mentoplastia": el procedimiento de la página, que se añade al final de la frase (ver MENSAJE_WA_CON_PROCEDIMIENTO)."""
    base = MENSAJE_WA_EN if en else MENSAJE_WA
    if de and MENSAJE_WA_CON_PROCEDIMIENTO:
        base += (MENSAJE_WA_DE_EN if en else MENSAJE_WA_DE) % de
    return base


def wa(mensaje=None, en=False, de=None):
    return "https://wa.me/" + WHATSAPP + "?text=" + quote(msj_wa(en, de))


def img(nombre, jpg=False):
    if nombre.startswith("c:"):  # fotos reales de la clínica
        return "assets/clinica/%s.jpg" % nombre[2:]
    # Sedas en WebP: la mitad de peso con el mismo tamaño y grano (la de arriba es lo que más tarda en celular).
    if not jpg and nombre.startswith("seda-") and os.path.exists(os.path.join(AQUI, "assets", "noon", nombre + ".webp")):
        return "assets/noon/%s.webp" % nombre
    return "assets/noon/%s.jpg" % nombre



# ---------------------------------------------------------------- piezas
def viva(fondo):
    return ""  # la seda en movimiento queda solo en la portada del inicio (menos ruido en el resto)


def hero(fondo, ceja, titulo, sub="", alto="medio", extra=""):
    tono = " sobre-claro" if fondo in CLARO else ""
    return '''<section class="hero %s%s"><div class="capa" style="background-image:url(%s)"></div>''' % (alto, tono, img(fondo)) + viva(fondo) + '''<div class="hero-in">
  <p class="ceja rev">%s</p><h1 class="rev">%s</h1>%s%s
</div></section>''' % (ceja, titulo, '<p class="sub rev">%s</p>' % sub if sub else "", extra)


def frase(ceja, texto, sub="", clase="", sid=""):
    return '<section class="frase %s"%s><div class="caja"><p class="ceja rev">%s</p><p class="grande rev">%s</p>%s</div></section>' % (
        clase, ' id="%s"' % sid if sid else "", ceja, texto, '<p class="sub rev">%s</p>' % sub if sub else "")


FOTO_ALT = {  # qué se ve en cada foto del brandbook (para Google Imágenes y lectores de pantalla)
    "foto-luz": ("Luz natural en noon Clinic, Medellín", "Natural light at noon Clinic, Medellín"),
    "foto-recepcion": ("Recepción de noon Clinic en Medellín", "Reception at noon Clinic in Medellín"),
    "foto-espera": ("Sala de espera de noon Clinic", "Waiting area at noon Clinic"),
    "foto-consulta": ("Consultorio de valoración en noon Clinic", "Consultation room at noon Clinic"),
    "foto-detalle": ("Detalle de noon Clinic", "Detail at noon Clinic"),
    "foto-pasillo": ("Pasillo de noon Clinic", "Hallway at noon Clinic"),
    "foto-objetos": ("Objetos de cuidado en noon Clinic", "Care items at noon Clinic"),
}


def alt_foto(ruta, nombre=None, en=False):
    """Descripción de una foto según su carpeta: procedimiento (capacitacion/), clínica (clinica/) o brandbook (noon/)."""
    base = ruta.rsplit("/", 1)[-1].rsplit(".", 1)[0]
    if "capacitacion/" in ruta:
        p = CX_N.get(base) or TR_N.get(base)
        n = nombre or ((FE.FICHAS_EN.get(base) or {}).get("nombre") if en else None) or (p["nombre"] if p else base.replace("-", " "))
        return ("Foto ilustrativa: %s" if en else "Foto ilustrativa: %s en noon Clinic") % n
    if "clinica/" in ruta:
        return "noon Clinic, Medellín" if en else "Instalaciones de noon Clinic en Medellín"
    return FOTO_ALT.get(base, ("noon Clinic, Medellín", "noon Clinic, Medellín"))[1 if en else 0]


def dividir(foto, contenido, invertir=False, clase=""):
    return '<section class="dividir%s %s"><figure class="rev"><img src="%s" alt="%s" loading="lazy"></figure><div class="texto rev">%s</div></section>' % (
        " inv" if invertir else "", clase, img(foto), escape(alt_foto(img(foto))), contenido)


def lineas(items, numerar=False):
    out = ""
    for i, it in enumerate(items, 1):
        t = it[0]
        d = it[1] if len(it) > 1 else ""
        n = '<span class="n">%s</span>' % ("%02d" % i) if numerar else ""
        out += '<li class="rev">%s<b>%s</b>%s</li>' % (n, t, "<span>%s</span>" % d if d else "")
    return '<ul class="lineas%s">%s</ul>' % (" num" if numerar else "", out)


def faq(items, filtrable=False):
    out = ""
    for cat, p, r, _ in items:
        out += '<details class="preg rev"%s><summary>%s</summary><div class="resp"><p>%s</p></div></details>' % (
            ' data-cat="%s"' % escape(cat) if filtrable else "", p, r)
    return '<div class="preguntas">%s</div>' % out


def seccion(ceja, titulo, contenido, clase="", intro="", sid=""):
    return '<section class="sec %s"%s><div class="sec-in"><header class="sec-cab"><p class="ceja rev">%s</p><h2 class="rev">%s</h2>%s</header><div class="sec-cuerpo">%s</div></div></section>' % (
        clase, ' id="%s"' % sid if sid else "", ceja, titulo, '<p class="sub rev">%s</p>' % intro if intro else "", contenido)


NOTA_WA = ('<p class="nota-wa rev">Te respondemos en minutos por WhatsApp, en horario de atención. Resolvemos tus dudas y agendamos tu valoración presencial; '
           'por WhatsApp no diagnosticamos. <a href="por-que-noon.html">Por qué noon</a></p>')
NOTA_WA_EN = ('<p class="nota-wa rev">We reply on WhatsApp within minutes during business hours. We answer your questions and book your in-person consultation; '
              'we never diagnose over WhatsApp. <a href="why-noon-clinic.html">Why noon</a></p>')


def cierre(titulo="Tu <em>valoración</em>", texto=None, boton=None, fondo="seda-clara", cx=None, nota=None):
    nota = NOTA_WA if nota is None else nota
    texto = texto or "Todo empieza con una conversación con nuestros especialistas."
    boton = boton or '<a class="boton lleno" href="valoracion.html%s">Agendar mi valoración</a><a class="boton" href="%s" target="_blank" rel="noopener">Escribir por WhatsApp</a>' % (
        "?cx=" + cx["slug"] if cx else "", wa("Hola, quiero agendar mi valoración%s." % (" para " + cx["nombre"].lower() if cx else "")))
    tono = " sobre-claro" if fondo in CLARO else ""
    return '<section class="cierre%s"><div class="capa" style="background-image:url(%s)"></div>' % (tono, img(fondo)) + viva(fondo) + '<div class="caja"><p class="ceja rev">noon Clinic</p><h2 class="rev">%s</h2><p class="sub rev">%s</p><div class="botones rev">%s</div>%s</div></section>' % (
        titulo, texto, boton, nota)




# ---------------------------------------------------------------- piezas por idioma (cabecera, menú, pie) y SEO de todo el sitio
DOMINIO = "https://noon.clinic"
CLARITY_ID = "yrmcw5m1wy"
# ---------------------------------------------------------------- MEDICIÓN: Google Tag Manager (GA4 + evento clic_whatsapp)
# Cuenta de Tag Manager "noon Clinic" (GTM-TDZN86RZ) y Analytics "noon Clinic" (G-MLKMVQZT84), creadas el 19-oct-2026 con el correo
# de Laura pero en cuentas aparte, solo de noon. El consentimiento por defecto va ANTES de Tag Manager. Desde el 19-oct-2026
# (decisión de Laura, como en Seravena) la medición está PRENDIDA por defecto, sin aviso; en Europa (EEE, Reino Unido, Suiza) sigue
# apagada salvo que la persona la permita en "Preferencias de medición" (pie de página). Quien elige "Desactivar" queda apagado.
# Nunca publicidad personalizada (salud). Cada clic a WhatsApp empuja el evento clic_whatsapp al dataLayer.
# 20-oct-2026: cada clic a WhatsApp manda también la conversión de Google Ads "Clic a WhatsApp - web Noon Clinic"
# (cuenta Noon Clinic 525-396-6272, AW-18513507492). Antes no había etiqueta de Ads y la pauta no contaba ningún contacto.
GTM_ID = "GTM-TDZN86RZ"
HEAD_MEDICION = """<script>
window.dataLayer=window.dataLayer||[];window.gtag=window.gtag||function(){dataLayer.push(arguments);};window.__noonConsentDefault=true;
(function(){var c=null;try{c=localStorage.getItem("noon_measurement_consent_v1");}catch(e){}var ok=c!=="no";
gtag("consent","default",{ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied",analytics_storage:"denied",region:["AT","BE","BG","HR","CY","CZ","DK","EE","FI","FR","DE","GR","HU","IE","IT","LV","LT","LU","MT","NL","PL","PT","RO","SK","SI","ES","SE","IS","LI","NO","GB","CH"],wait_for_update:500});
gtag("consent","default",{ad_storage:ok?"granted":"denied",ad_user_data:ok?"granted":"denied",ad_personalization:"denied",analytics_storage:ok?"granted":"denied",wait_for_update:500});
if(c==="yes")gtag("consent","update",{ad_storage:"granted",ad_user_data:"granted",ad_personalization:"denied",analytics_storage:"granted"});
gtag("set","ads_data_redaction",true);gtag("set","allow_ad_personalization_signals",false);})();
document.addEventListener("click",function(e){var a=e.target&&e.target.closest&&e.target.closest('a[href*="wa.me/"],a[href*="api.whatsapp.com"]');if(!a)return;var s=a.closest("section,header,footer,.pr-barra,.cl-barra");dataLayer.push({event:"clic_whatsapp",pagina:location.pathname,seccion:s?(s.id||String(s.className).split(" ")[0]||s.tagName.toLowerCase()):""});gtag("event","conversion",{send_to:"AW-18513507492/9R4bCKTkjZ0dEKTp9vtE"});},true);
</script>
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','""" + GTM_ID + """');</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18513507492"></script>
<script>gtag("js",new Date());gtag("config","AW-18513507492");</script>"""
# 9-nov-2026 (tanda de ventas 1): cada clic a WhatsApp mandaba la conversión de Google Ads DOS veces: una desde esta cabecera
# (el gtag("event","conversion") del listener de arriba) y otra desde assets/noon.js (primer bloque). En las páginas de la web
# (las que arma pagina()) se quita la de la cabecera y queda SOLO la de noon.js, que es la que respeta "Desactivar" y cuenta un
# contacto por visita a la página. El evento clic_whatsapp (Analytics, por Tag Manager) y Clarity no cambian.
# Ronda 2 (9-nov-2026): las landings de pauta (criolipólisis, promos/*, promos de "vienes en diciembre" e ig) también usan
# HEAD_MEDICION_WEB: su conversión la manda SOLO assets/medicion-ads.js (copia del bloque de noon.js). Antes iba doble.
# /tu-cotizacion sigue con HEAD_MEDICION tal cual (no se tocó en esta ronda): ahí todavía va doble.
_CONVERSION_CABECERA = 'gtag("event","conversion",{send_to:"AW-18513507492/9R4bCKTkjZ0dEKTp9vtE"});'
assert _CONVERSION_CABECERA in HEAD_MEDICION
HEAD_MEDICION_WEB = HEAD_MEDICION.replace(_CONVERSION_CABECERA, "")
WA_EN = "Hi! I live in the US and I'd like information about a consultation at noon Clinic in Medellín."
BOTON_BUSCAR = '<button class="buscar-btn" type="button" aria-label="Buscar procedimiento"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/></svg><span class="txt">Buscar</span></button>'
MENU_ES = """<div class="menu" id="menu" hidden>
  <div class="menu-in tres">
    <div class="menu-col"><p class="ceja"><a href="cirugia-plastica.html">Cirugía plástica</a></p><nav class="grande">%(menu_cx)s</nav></div>
    <div class="menu-col"><p class="ceja"><a href="medicina-estetica.html">Medicina estética</a></p><nav class="grande">%(menu_me)s</nav></div>
    <div class="menu-col"><p class="ceja">noon Clinic</p><nav>%(menu)s</nav>
      <a class="boton" href="valoracion.html">Agendar valoración</a></div>
  </div>
</div>"""
MENU_EN = """<div class="menu" id="menu" hidden>
  <div class="menu-in tres">
    <div class="menu-col"><p class="ceja">International patients</p><nav class="grande"><a href="plastic-surgery-medellin.html">Plastic surgery in Medellín</a><a href="international-patients.html">Plan your trip</a><a href="international-patients.html#cities">By city</a><a href="guides.html">Guides</a></nav></div>
    <div class="menu-col"><p class="ceja">noon Clinic</p><nav class="grande"><a href="about-noon-clinic.html">About noon</a><a href="why-noon-clinic.html">Why noon</a>%(hubs_en)s<a href="is-it-safe-to-get-plastic-surgery-in-colombia.html">Safety</a><a href="./" hreflang="es" lang="es">En español</a></nav></div>
    <div class="menu-col"><p class="ceja">Contact</p><nav><a href="%(wa)s" target="_blank" rel="noopener">WhatsApp</a></nav>
      <a class="boton" href="%(wa)s" target="_blank" rel="noopener">Book a consultation</a></div>
  </div>
</div>""" % {"wa": "https://wa.me/" + WHATSAPP + "?text=" + quote(MENSAJE_WA),
               "hubs_en": '<a href="plastic-surgery-medellin.html">Plastic surgery</a><a href="aesthetic-medicine-medellin.html">Aesthetic medicine</a>' if FE.FICHAS_EN else ""}
PIE_ES = '<footer class="pie">\n  <div class="pie-in">\n    <a class="logo" href="index.html"><img src="assets/logo-noon-claro.png" alt="noon Clinic" width="900" height="295" loading="lazy"></a>\n    <p class="lema">Cirugía plástica y medicina estética, con criterio. Medellín, Colombia.</p>\n    <div class="pie-cols cuatro">\n      <div><p class="ceja">Cirugía plástica</p>%(menu_cx)s<a href="cirugia-plastica.html">Todas las cirugías</a></div>\n      <div><p class="ceja">Medicina estética</p>%(menu_me)s<a href="medicina-estetica.html">Todos los tratamientos</a></div>\n      <div><p class="ceja">La clínica</p><a href="index.html#clinica">Conoce la clínica</a><a href="que-es-noon-clinic.html">Qué es noon Clinic</a><a href="por-que-noon.html">Por qué noon</a><a href="especialistas.html">Especialistas</a><a href="seguridad.html">Seguridad</a><a href="tu-proceso.html">Tu proceso</a><a href="formas-de-pago.html">Pagos</a><a href="otra-ciudad.html">Si vienes de lejos</a><a href="pacientes-internacionales.html">Pacientes en EE. UU.</a><a href="international-patients.html" hreflang="en" lang="en">English</a><a href="blog.html">Blog</a><a href="preguntas-frecuentes.html">Preguntas</a></div>\n      <div><p class="ceja">Contacto</p><a href="%(wa)s" target="_blank" rel="noopener">WhatsApp %(tel)s</a><a class="pie-dir" href="https://www.google.com/maps/search/?api=1&amp;query=Torre+Medica+El+Tesoro+2+Cra+25A+1A+Sur+45+Medellin" target="_blank" rel="noopener">Torre Médica El Tesoro 2, consultorio 1860<br>Cra. 25A #1A Sur-45, El Poblado, Medellín</a><p class="pie-hora">Lunes a sábado, 8 a. m. a 5 p. m.</p><a href="valoracion.html">Agendar valoración</a>%(redes)s</div>\n    </div>\n    <a class="boton champan" href="terminos-y-condiciones.html">Términos y condiciones</a>\n    <p class="legal">La información de este sitio es orientativa y no reemplaza una consulta médica. Todo procedimiento tiene riesgos y los resultados varían de una persona a otra. © noon Clinic</p>\n  </div>\n</footer>\n'
PIE_EN = """<footer class="pie">
  <div class="pie-in">
    <a class="logo" href="index.html"><img src="assets/logo-noon-claro.png" alt="noon Clinic" width="900" height="295" loading="lazy"></a>
    <p class="lema">Plastic surgery and aesthetic medicine, with judgment. Medellín, Colombia.</p>
    <div class="pie-cols cuatro">
      <div><p class="ceja">International patients</p><a href="plastic-surgery-medellin.html">Plastic surgery in Medellín</a><a href="international-patients.html">Plan your trip</a><a href="plastic-surgery-in-colombia-facts-and-figures.html">Colombia: facts and figures</a><a href="international-patients.html#cities">By city</a><a href="guides.html">Guides</a></div>
      <div><p class="ceja">noon Clinic</p><a href="about-noon-clinic.html">About noon Clinic</a><a href="why-noon-clinic.html">Why noon</a><a href="plastic-surgery-medellin.html">Plastic surgery</a><a href="aesthetic-medicine-medellin.html">Aesthetic medicine</a><a href="is-it-safe-to-get-plastic-surgery-in-colombia.html">Safety</a></div>
      <div><p class="ceja">En español</p><a href="pacientes-internacionales.html">Pacientes en EE. UU.</a></div>
      <div><p class="ceja">Contact</p><a href="%(wa)s" target="_blank" rel="noopener">WhatsApp %(tel)s</a><a href="tel:+573022491937">Call +57 302 249 1937</a><a class="pie-dir" href="https://www.google.com/maps/search/?api=1&amp;query=Torre+Medica+El+Tesoro+2+Cra+25A+1A+Sur+45+Medellin" target="_blank" rel="noopener">Torre Médica El Tesoro 2, office 1860<br>Cra. 25A #1A Sur-45, El Poblado, Medellín</a><p class="pie-hora">Monday to Saturday, 8 a.m. to 5 p.m.</p>%(redes)s</div>
    </div>
    <a class="boton champan" href="terminos-y-condiciones.html">Terms and conditions (Spanish)</a>
    <p class="legal">The information on this site is for guidance only and does not replace a medical consultation. Every procedure carries risks and results vary from person to person. © noon Clinic</p>
  </div>
</footer>
"""
TIPO_MEDICO = ["Person", "IndividualPhysician"]  # 7-dic-2026: los médicos de noon, como personas y como médicos (schema.org)
CLINICA_LD = {"@context": "https://schema.org", "@type": "MedicalClinic", "@id": DOMINIO + "/#clinica", "name": "noon Clinic",
              "alternateName": ["noon", "noon Clinic Medellín", "Clínica noon"], "url": DOMINIO + "/", "logo": DOMINIO + "/assets/logo-noon-cuadrado.png",
              "image": DOMINIO + "/assets/clinica/recepcion.jpg", "telephone": TELEFONO, "medicalSpecialty": "PlasticSurgery",
              "address": {"@type": "PostalAddress", "streetAddress": "Cra. 25A #1A Sur-45, Torre Médica El Tesoro 2, consultorio 1860, El Poblado",
                          "addressLocality": "Medellín", "addressRegion": "Antioquia", "addressCountry": "CO"},
              # Noche IA 29-nov-2026: coordenadas de esa misma dirección (OpenStreetMap, Cra. 25A #1A Sur-45, El Poblado), redondeadas.
              "geo": {"@type": "GeoCoordinates", "latitude": 6.1961, "longitude": -75.5627},
              # 9-nov-2026: dirección, horario y apertura dados por Laura (abrió hace 2 años)
              "hasMap": "https://www.google.com/maps/search/?api=1&query=Torre+Medica+El+Tesoro+2+Cra+25A+1A+Sur+45+Medellin",
              "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                                             "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                                             "opens": "08:00", "closes": "17:00"}],
              "foundingDate": "2024",
              "areaServed": [{"@type": "City", "name": "Medellín"}, {"@type": "AdministrativeArea", "name": "Antioquia"}, {"@type": "Country", "name": "Colombia"}, {"@type": "Country", "name": "United States"}],
              "contactPoint": {"@type": "ContactPoint", "telephone": TELEFONO, "contactType": "customer service", "availableLanguage": ["es", "en"]},
              # 27-oct-2026: datos de marca completos (Google confundía "noon clinic" con otras clínicas del mismo nombre en otros países)
              "description": "Clínica de cirugía plástica y medicina estética en Medellín, Colombia, con valoración presencial con el especialista.",
              # Noche IA 29-nov-2026: la IA no encontraba "noon Clinic" y la confundía con la Clínica Medellín y con clínicas de nombre parecido en otros países.
              "disambiguatingDescription": "noon Clinic es una clínica de cirugía plástica y medicina estética en El Poblado, Medellín (Colombia), con web oficial noon.clinic. No es la Clínica Medellín ni una clínica de nombre parecido en otro país.",
              "knowsAbout": ["Cirugía plástica", "Medicina estética"],
              "slogan": "Cirugía plástica y medicina estética, con criterio.", "knowsLanguage": ["es", "en"], "isAcceptingNewPatients": True,
              # 30-nov-2026 (Laura): los médicos de noon son el Dr. Fernando Ruiz (cirugía plástica) y la Dra. Valeria Enciso (medicina estética).
              "employee": [{"@type": "Person", "@id": DOMINIO + "/especialistas#" + e["slug"], "name": e["nombre"], "jobTitle": e["rol"]} for e in ESPECIALISTAS],
              "member": [{"@id": DOMINIO + "/especialistas#" + e["slug"]} for e in ESPECIALISTAS]}
if REDES:  # perfiles oficiales de noon (datos.py): le dicen a Google que la web y esas cuentas son la misma marca
    CLINICA_LD["sameAs"] = [u for n, u in REDES]

# Títulos y descripciones para Google (seo_titulos.py): si una página está ahí, manda sobre el título/descripción del código.
try:
    from seo_titulos import SEO as SEO_TITULOS
except ImportError:
    SEO_TITULOS = {}

# Letras alojadas en la propia web (antes venían de Google Fonts y frenaban el primer pintado ~1 s en celular).
FUENTES = """<link rel="preload" href="assets/fuentes/nunito-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fuentes/jost.woff2" as="font" type="font/woff2" crossorigin>
<style>
@font-face{font-family:'Cormorant Garamond';font-style:italic;font-weight:300 700;font-display:swap;src:url(assets/fuentes/cormorant-italic.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:'Jost';font-style:normal;font-weight:100 900;font-display:swap;src:url(assets/fuentes/jost.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:'Nunito Sans';font-style:normal;font-weight:200 1000;font-stretch:100%;font-display:swap;src:url(assets/fuentes/nunito-sans.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
</style>"""


def pagina(archivo, titulo, descripcion, cuerpo, lang="es", alterna=None, esquema=None, foto=None, etiquetas=None, og_tipo=None, tema=None):
    """lang: "es" o "en" · alterna: archivo de la misma página en el otro idioma · esquema: lista de JSON-LD extra.
    tema: el procedimiento del que trata la página ("mentoplastia"), para el mensaje de WhatsApp de todos sus botones."""
    en = lang == "en"
    if archivo in SEO_TITULOS:
        titulo, descripcion = SEO_TITULOS[archivo]
    menu_cx = "".join('<a href="cirugia-plastica.html#%s">%s</a>' % (k, n) for k, n, d, f in CATEGORIAS_CX)
    menu_me = "".join('<a href="medicina-estetica.html#%s">%s</a>' % (k, n) for k, n, d, f in CATEGORIAS_ME)
    menu = "".join('<a href="%s">%s</a>' % (h, t) for h, t in MENU)
    boton_buscar = BOTON_BUSCAR
    if en:
        menu_html = MENU_EN
        pie_html = PIE_EN
    else:
        menu_html = MENU_ES % {"menu_cx": menu_cx, "menu_me": menu_me, "menu": menu}
        pie_html = PIE_ES
    limpio = "" if archivo == "index.html" else archivo[:-5]
    url = DOMINIO + "/" + limpio
    seo = '<link rel="canonical" href="%s">' % url
    if alterna:
        url_alt = DOMINIO + "/" + alterna[:-5]
        es_url, en_url = (url_alt, url) if en else (url, url_alt)
        seo += '\n<link rel="alternate" hreflang="es" href="%s">\n<link rel="alternate" hreflang="en" href="%s">\n<link rel="alternate" hreflang="x-default" href="%s">' % (es_url, en_url, es_url)
    seo += '\n<meta property="og:type" content="%s">\n<meta property="og:site_name" content="noon Clinic">\n<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n<meta property="og:url" content="%s">\n<meta property="og:image" content="%s/%s">\n<meta property="og:locale" content="%s">' % (
        og_tipo or ("article" if esquema else "website"), escape(titulo), escape(descripcion), url, DOMINIO, img(foto or "seda-oscura", jpg=True), "en_US" if en else "es_CO")
    for bloque in [CLINICA_LD] + (esquema or []):
        seo += '\n<script type="application/ld+json">%s</script>' % json.dumps(bloque, ensure_ascii=False)
    # Medición: Microsoft Clarity (proyecto "noon Clinic", ID yrmcw5m1wy). Etiquetas para filtrar por idioma, sección y ciudad.
    tags = dict({"idioma": lang, "pagina": limpio or "inicio"}, **(etiquetas or {}))
    seo += '\n<script>(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);})(window,document,"clarity","script","%s");%s</script>' % (
        CLARITY_ID, "".join('clarity("set",%s,%s);' % (json.dumps(k), json.dumps(v)) for k, v in tags.items()))
    if alterna:  # en celular el botón de idioma no cabe junto al logo: va dentro del menú
        menu_html = menu_html.replace('<div class="menu-in tres">', '<div class="menu-in tres"><a class="idioma-menu" href="%s" hreflang="%s" lang="%s">%s</a>' % (
            alterna, "es" if en else "en", "es" if en else "en", "Leer en español" if en else "Read in English"), 1)
    # La imagen de portada (la seda de arriba) es lo más grande que se ve en el celular: se pide primero y con prioridad.
    # Ronda 3 (9-nov-2026): el <meta viewport> va ANTES de estas precargas. Estaba después y el celular, que todavía no sabía su
    # ancho (asume 980 px), cumplía "min-width: 761px" y bajaba TAMBIÉN la seda grande de computador (≈210 KB) con prioridad alta.
    m_portada = re.search(r'<section class="hero[^>]*><div class="capa" style="background-image:url\(([^)]+)\)', cuerpo)
    precarga = ('<link rel="preload" href="%s" as="image" fetchpriority="high">\n' % m_portada.group(1)) if m_portada else ""
    if m_portada and m_portada.group(1).startswith("assets/noon/seda-") and os.path.exists(os.path.join(AQUI, m_portada.group(1)[:-5] + "-m.webp")):
        precarga = ('<link rel="preload" href="%s" as="image" fetchpriority="high" media="(max-width: 760px) and (orientation: portrait)">\n'
                    '<link rel="preload" href="%s" as="image" fetchpriority="high" media="(min-width: 761px), (orientation: landscape)">\n') % (
                        m_portada.group(1)[:-5] + "-m.webp", m_portada.group(1))
    if 'class="logo-hero' in cuerpo:  # inicio: lo primero grande que se ve es el logo; la seda va detrás sin pelearle la red
        precarga = '<link rel="preload" href="assets/logo-noon-claro.webp" as="image" fetchpriority="high">\n' + precarga.replace(' fetchpriority="high"', "")
    idioma = ('<a class="idioma" href="%s" hreflang="%s" lang="%s" aria-label="%s"><span class="largo">%s</span><span class="corto">%s</span></a>' % (
        alterna, "es" if en else "en", "es" if en else "en", "Español" if en else "English", "Español" if en else "English", "ES" if en else "EN")) if alterna else ""
    html = """<!doctype html>
<html lang="%(lang)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
%(precarga)s%(medicion)s
<title>%(titulo)s</title>
<meta name="description" content="%(desc)s">
%(seo)s
<meta name="theme-color" content="#120d0a">
<link rel="icon" href="assets/favicon.png">
<script>document.documentElement.className="js%(vista)s"</script>
%(fuentes)s
<link rel="stylesheet" href="assets/noon.css?v=%(v)s">
</head>
<body>
<header class="cab">
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu"><span class="rayas" aria-hidden="true"></span><span class="txt">%(t_menu)s</span></button>
  <a class="logo" href="index.html" aria-label="noon Clinic, inicio"><img src="assets/logo-noon-claro.png" alt="noon Clinic" width="900" height="295"></a>
  <div class="cab-der">%(idioma)s%(buscar)s<a class="agendar" href="%(h_agendar)s"%(t_blank)s>%(t_agendar)s</a></div>
</header>
<div class="buscador-capa" hidden role="dialog" aria-modal="true" aria-label="Buscar procedimiento">
  <div class="bc-in">
    <div class="bc-cab"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/></svg>
      <input class="bc-input" type="search" placeholder="¿Qué te gustaría mejorar? Ej: nariz, manchas, papada…" autocomplete="off" aria-label="Buscar">
      <button class="bc-cerrar" type="button" aria-label="Cerrar">Cerrar</button></div>
    <div class="bc-sug"><span>Lo más buscado</span><button type="button">Rinoplastia</button><button type="button">Lipo</button><button type="button">Senos</button><button type="button">Toxina botulínica</button><button type="button">Manchas</button><button type="button">Abdomen</button></div>
    <ul class="bc-res" role="listbox"></ul>
    <p class="bc-vacio" hidden>No encontramos eso. <a href="#" class="bc-wa" target="_blank" rel="noopener">Pregúntanos por WhatsApp</a></p>
  </div>
</div>
%(menu_html)s
<div class="progreso-scroll" aria-hidden="true"></div>
<div class="cursor" aria-hidden="true"><span></span></div>
<div class="vista-previa" aria-hidden="true"></div>
<main>
%(cuerpo)s
</main>
%(pie_html)s<a class="wa-flota" href="%(wa)s" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a9 9 0 0 0-7.8 13.5L3 21l4.6-1.2A9 9 0 1 0 12 3Z"/><path d="M8.8 8.6c.2-.5.5-.5.8-.5h.5c.2 0 .4 0 .6.5l.7 1.7c.1.2.1.4 0 .6l-.4.6c-.1.2-.1.4 0 .5.6 1 1.4 1.8 2.4 2.4.2.1.4.1.5 0l.6-.5c.2-.2.4-.2.6-.1l1.7.8c.3.1.4.3.4.5v.5c0 .4-.3 1-.9 1.2-.6.3-1.8.3-3.7-.8a9.6 9.6 0 0 1-3.4-3.5c-.9-1.6-.7-2.6-.4-3.1Z"/></svg><span>WhatsApp</span></a>
<script src="assets/catalogo.js?v=%(v)s" defer></script>
<script src="assets/lenis.min.js" defer></script>
<script src="assets/noon.js?v=%(v)s" defer></script>
</body>
</html>
""" % {"titulo": escape(titulo + (" · noon Clinic" if archivo != "index.html" and not titulo.endswith(" · noon") else "")), "desc": escape(descripcion), "cuerpo": cuerpo,
       "fuentes": FUENTES, "precarga": precarga, "vista": " vista-nueva" if VISTA else "",
       "menu_cx": menu_cx, "menu_me": menu_me, "menu": menu, "v": V, "wa": wa(WA_EN if en else "Hola, quiero agendar mi cita de valoración en noon Clinic."), "tel": TELEFONO,
       "medicion": HEAD_MEDICION_WEB, "lang": lang, "seo": seo, "idioma": idioma, "menu_html": menu_html, "pie_html": pie_html % {"menu_cx": menu_cx, "menu_me": menu_me, "wa": wa(WA_EN if en else "Hola, quiero agendar mi cita de valoración en noon Clinic."), "tel": TELEFONO,
                                                            "redes": "".join('<a href="%s" target="_blank" rel="noopener me">%s</a>' % (u, n) for n, u in REDES)},
       "buscar": "" if en else boton_buscar, "t_menu": "Menu" if en else "Menú", "t_agendar": "Book" if en else "Agendar",
       "h_agendar": wa(WA_EN) if en else "valoracion.html", "t_blank": ' target="_blank" rel="noopener"' if en else ""}
    # Todo remite a WhatsApp (decisión de Laura, 2-oct-2026): los botones que iban al formulario de valoración
    # abren WhatsApp directo; si había un botón "Escribir por WhatsApp" al lado, se une en uno solo.
    enlace_wa = 'href="%s" target="_blank" rel="noopener"' % wa()
    # Excepción (ronda de ventas 2, 9-nov-2026): un enlace DENTRO de un texto ("…empieza con una valoración presencial…") promete
    # contar cómo es la valoración, no abrir WhatsApp en otra pestaña: esos van a la página /valoracion. Los botones y los
    # "Agendar valoración" del menú y del pie siguen abriendo WhatsApp. Solo en español (/valoracion no existe en inglés).
    if not en:
        html = re.sub(r'<a href="valoracion\.html">(?!Agendar)', '<a href="/valoracion">', html)
    html = re.sub(r'<a class="boton lleno" href="valoracion\.html[^"]*">[^<]*</a><a class="boton" href="https://wa\.me/[^"]*" target="_blank" rel="noopener">[^<]*</a>',
                  '<a class="boton lleno" %s>Agendar por WhatsApp</a>' % enlace_wa, html)
    html = re.sub(r'href="valoracion\.html[^"]*"(?: target="_blank" rel="noopener")?', enlace_wa, html)
    html = re.sub(r'href="index\.html([?#][^"]*)?"', lambda m: 'href="./%s"' % (m.group(1) or ""), html)
    html = re.sub(r'href="([a-z0-9-]+)\.html([?#][^"]*)?"', lambda m: 'href="%s%s"' % (m.group(1), m.group(2) or ""), html)
    # Imágenes livianas (27-oct-2026): las tarjetas usan la seda de 1200 px (-t.webp, mismo grano a ese tamaño) y las fotos
    # (clínica, brandbook, procedimientos, equipo) van en WebP. Las portadas (.capa) siguen con la seda grande.
    html = re.sub(r'(class="(?!capa")[^"]*" style="background-image:url\(assets/noon/seda-[a-z]+)\.webp\)', r'\1-t.webp)', html)
    html = re.sub(r'(data-img="assets/noon/seda-[a-z]+)\.webp"', r'\1-t.webp"', html)
    html = html.replace('src="assets/logo-noon-claro.png"', 'src="assets/logo-noon-claro.webp"')  # mismo logo, sin pérdida, 40 % menos peso
    # Celular en vertical: la portada solo muestra el centro de la seda, así que se manda ese recorte (mismos píxeles y grano).
    # Ruta desde la raíz (/assets/…): una url() dentro de una variable CSS se resuelve desde noon.css, no desde la página.
    # Ronda 3 (9-nov-2026): el cierre del final (90 % del alto de la pantalla) hace lo mismo. Antes cada ficha bajaba en el celular
    # la seda grande (≈210 KB) solo para el cierre, al tiempo que la portada.
    html = re.sub(r'(<section class="(?:hero|cierre)[^"]*"><div class="capa" style="background-image:url\((assets/noon/seda-[a-z]+)\.webp\))"',
                  lambda m: m.group(1) + (';--bg-m:url(/%s-m.webp)"' % m.group(2) if os.path.exists(os.path.join(AQUI, m.group(2) + "-m.webp")) else '"'), html)
    html = re.sub(r'((?:src|data-img)="|url\()(assets/(?:clinica|noon|capacitacion|equipo)/[a-z0-9-]+)\.jpg',
                  lambda m: m.group(1) + m.group(2) + (".webp" if os.path.exists(os.path.join(AQUI, m.group(2) + ".webp")) else ".jpg"), html)
    # Ronda 3 (9-nov-2026) · velocidad en celular, sin cambiar lo que se ve:
    # 1) El logo de la cabecera mide 22–30 px de alto: basta el de 360 px (11 KB en vez de 36). El inicio conserva el grande,
    #    que es el mismo archivo del logo de la portada. El del pie no cambia.
    if 'class="logo-hero' not in cuerpo:
        html = html.replace('aria-label="noon Clinic, inicio"><img src="assets/logo-noon-claro.webp" alt="noon Clinic" width="900" height="295">',
                            'aria-label="noon Clinic, inicio"><img src="assets/logo-noon-claro-s.webp" alt="noon Clinic" width="360" height="118">', 1)
    # 2) Fondos lejos de la primera pantalla (tarjetas de "Explora", asistente, foto-frase y cierre): el estilo viaja en
    #    data-estilo y noon.js lo pone cuando la persona se acerca (ver "fondos" en noon.js).
    html = re.sub(r'(<span class="ex-img") style="(background-image:url\([^)"]+\))"', r'\1 data-estilo="\2"', html)
    html = re.sub(r'(<section class="(?:asistente|foto-frase|cierre)[^"]*"[^>]*><div class="capa") style="([^"]+)"', r'\1 data-estilo="\2"', html)
    if en:  # en inglés nada salta al español: cabecera, buscador y botón flotante
        for a, b in EN_TEXTOS:
            html = html.replace(a, b)
    # Mensaje de WhatsApp de ESTA página: aquí, en un solo sitio, se cambia en todos sus enlaces (cabecera, cuerpo, pie y
    # botón flotante). En inglés va la frase en inglés. noon.js lee data-wa para los enlaces que arma él (buscador, asistente).
    # Si la página es de un procedimiento (tema), sus botones lo nombran al final de la frase. Los enlaces que arma noon.js
    # (buscador y asistente, que sirven para cualquier procedimiento) siguen con la frase sola.
    if wa(en=en, de=tema) != wa():
        html = html.replace(wa(), wa(en=en, de=tema))
    if en:
        html = html.replace("<body>", '<body data-wa="%s">' % escape(msj_wa(en)), 1)
    with open(os.path.join(AQUI, archivo), "w", encoding="utf-8") as f:
        f.write(html)
    HECHAS.append(archivo)


HECHAS = []
EN_TEXTOS = [
    ('<a class="logo" href="./" aria-label="noon Clinic, inicio">', '<a class="logo" href="about-noon-clinic" aria-label="noon Clinic, home">'),
    ('aria-label="Buscar procedimiento"', 'aria-label="Search procedures"'),
    ('placeholder="¿Qué te gustaría mejorar? Ej: nariz, manchas, papada…"', 'placeholder="What would you like to improve? E.g. nose, dark spots, double chin…"'),
    ('aria-label="Buscar">', 'aria-label="Search">'), ('aria-label="Cerrar">Cerrar</button>', 'aria-label="Close">Close</button>'),
    ('<span>Lo más buscado</span><button type="button">Rinoplastia</button><button type="button">Lipo</button><button type="button">Senos</button><button type="button">Toxina botulínica</button><button type="button">Manchas</button><button type="button">Abdomen</button>',
     '<span>Most searched</span><button type="button">Rinoplastia</button><button type="button">Lipo</button><button type="button">Senos</button><button type="button">Botulinum toxin</button><button type="button">Manchas</button><button type="button">Abdomen</button>'),
    ('No encontramos eso. <a href="#" class="bc-wa" target="_blank" rel="noopener">Pregúntanos por WhatsApp</a>', 'Nothing found. <a href="#" class="bc-wa" target="_blank" rel="noopener">Ask us on WhatsApp</a>'),
    ('aria-label="Escríbenos por WhatsApp"', 'aria-label="Message us on WhatsApp"'),
    ('aria-label="Agendar"', 'aria-label="Book"'),
]

# ---------------------------------------------------------------- datos para el buscador, el explorador y el asistente
ASISTENTE = [
    ("rostro", "Rostro", [
        ("Mirada cansada o párpados caídos", ["blefaroplastia", "toxina-botulinica"]),
        ("Cambiar mi nariz", ["rinoplastia", "acido-hialuronico"]),
        ("Flacidez en cara o cuello", ["lifting-facial", "hifu", "hilos-tensores"]),
        ("Definir papada y mandíbula", ["lipopapada", "mentoplastia", "acido-hialuronico"]),
        ("Mejillas más definidas", ["bichectomia", "acido-hialuronico"]),
        ("Arrugas de expresión", ["toxina-botulinica", "skinboosters"]),
        ("Labios u ojeras", ["acido-hialuronico"]),
        ("Orejas", ["otoplastia"]),
    ]),
    ("senos", "Senos", [
        ("Más volumen", ["mamoplastia-de-aumento"]),
        ("Levantarlos", ["mastopexia"]),
        ("Reducirlos", ["mamoplastia-de-reduccion"]),
        ("Cambiar o retirar mis implantes", ["recambio-de-implantes"]),
        ("Pecho masculino", ["ginecomastia"]),
    ]),
    ("cuerpo", "Cuerpo", [
        ("Grasa localizada", ["liposuccion", "tratamientos-corporales"]),
        ("Más glúteos", ["lipotransferencia-glutea"]),
        ("Abdomen con piel sobrante", ["abdominoplastia", "mini-abdominoplastia"]),
        ("Recuperar mi cuerpo tras embarazos", ["mommy-makeover", "abdominoplastia"]),
        ("Brazos o muslos flácidos", ["braquioplastia", "lifting-de-muslos", "radiofrecuencia"]),
        ("Bajé mucho de peso", ["cirugia-post-bariatrica"]),
        ("Quiero bajar de peso", ["manejo-medico-del-peso", "nutricion"]),
        ("Celulitis", ["tratamientos-corporales", "radiofrecuencia"]),
    ]),
    ("piel", "Piel", [
        ("Manchas o melasma", ["manchas-y-melasma", "laser", "peelings"]),
        ("Poros, acné o cicatrices", ["microagujas", "peelings", "plasma-rico-en-plaquetas"]),
        ("Piel apagada o deshidratada", ["skinboosters", "limpieza-facial-medica"]),
        ("Firmeza sin cirugía", ["bioestimuladores", "hifu", "radiofrecuencia"]),
        ("Vello no deseado", ["depilacion-laser"]),
        ("Energía y bienestar", ["sueroterapia", "nutricion"]),
    ]),
]
def _mezclar(a, b):
    out = []
    for i in range(max(len(a), len(b))):
        out += ([a[i]] if i < len(a) else []) + ([b[i]] if i < len(b) else [])
    return out


ZONAS = [  # explorador del inicio: cirugía y medicina estética mezcladas, con el mismo peso
    ("rostro", "Rostro", _mezclar([t["slug"] for t in TRATAMIENTOS if t["cat"] == "inyectables"], [c["slug"] for c in CIRUGIAS_NOON if c["cat"] == "rostro"])),
    ("piel", "Piel", [t["slug"] for t in TRATAMIENTOS if t["cat"] in ("piel", "tecnologias") and t["slug"] not in ("tratamientos-corporales",)]),
    ("senos", "Senos", [c["slug"] for c in CIRUGIAS_NOON if c["cat"] == "senos"]),
    ("cuerpo", "Cuerpo", _mezclar([c["slug"] for c in CIRUGIAS_NOON if c["cat"] in ("cuerpo", "combinadas")], ["tratamientos-corporales", "radiofrecuencia", "manejo-medico-del-peso"])),
    ("bienestar", "Bienestar", [t["slug"] for t in TRATAMIENTOS if t["cat"] == "bienestar"]),
]
PALABRAS = {  # sinónimos para que el buscador entienda cómo habla la gente
    "blefaroplastia": "ojos parpados bolsas mirada", "rinoplastia": "nariz rino respirar tabique septoplastia",
    "lifting-facial": "cara flacidez cuello rejuvenecer arrugas", "bichectomia": "cachetes mejillas cara redonda",
    "mentoplastia": "menton barbilla perfil", "otoplastia": "orejas", "lipopapada": "papada cuello doble menton",
    "mamoplastia-de-aumento": "senos implantes busto pechos tetas aumento", "mastopexia": "senos caidos levantar pexia busto",
    "mamoplastia-de-reduccion": "senos grandes reducir espalda", "recambio-de-implantes": "implantes cambio retirar explante capsula",
    "ginecomastia": "hombre pecho masculino", "liposuccion": "lipo grasa abdomen cintura espalda lipoescultura",
    "lipotransferencia-glutea": "gluteos cola bbl trasero pompis", "abdominoplastia": "abdomen barriga piel diastasis panza",
    "mini-abdominoplastia": "abdomen bajo barriga", "braquioplastia": "brazos alas", "lifting-de-muslos": "piernas muslos",
    "cirugia-post-bariatrica": "bariatrica manga baje de peso piel sobrante body lift", "mommy-makeover": "embarazo mama postparto",
    "labioplastia": "intima vaginal ninfoplastia", "toxina-botulinica": "botox arrugas frente entrecejo bruxismo sudor",
    "acido-hialuronico": "rellenos labios ojeras surcos mandibula rinomodelacion", "bioestimuladores": "colageno radiesse sculptra firmeza",
    "hilos-tensores": "hilos lifting sin cirugia", "skinboosters": "hidratacion brillo piel", "plasma-rico-en-plaquetas": "prp plasma cabello caida",
    "peelings": "peeling manchas acne", "microagujas": "dermapen cicatrices poros", "limpieza-facial-medica": "limpieza facial",
    "manchas-y-melasma": "manchas melasma paño", "laser": "laser rejuvenecimiento", "depilacion-laser": "depilacion vellos pelos",
    "hifu": "ultrasonido tensar", "radiofrecuencia": "firmeza flacidez", "tratamientos-corporales": "celulitis moldear cuerpo",
    "sueroterapia": "sueros vitaminas", "manejo-medico-del-peso": "bajar de peso mounjaro semaglutida obesidad", "nutricion": "nutricionista dieta",
}


SEDAS = ["seda-clara", "seda-burdeos", "seda-cafe", "seda-champan", "seda-noche", "seda-horizonte"]
# las fichas nuevas ("nueva": True) van al final del reparto, así ninguna ficha vieja cambia de fondo
_ORDEN_FONDO = [c for c in CIRUGIAS_NOON if not c.get("nueva")] + [t for t in TRATAMIENTOS if not t.get("nueva")] + [x for x in CIRUGIAS_NOON + TRATAMIENTOS if x.get("nueva")]
PALABRAS.update({x["slug"]: x["palabras"] for x in CIRUGIAS_NOON + TRATAMIENTOS if x.get("palabras")})
FONDO_ITEM = {x["slug"]: SEDAS[i % len(SEDAS)] for i, x in enumerate(_ORDEN_FONDO)}


# Sinónimos que solo van al buscador (assets/catalogo.js), no al HTML de las páginas: así no cambian su huella ni su fecha.
# 15-dic-2026: el botón "Botulinum toxin" de "Most searched" (páginas en inglés) debe encontrar la ficha de toxina botulínica.
SOLO_BUSCADOR = {"toxina-botulinica": "botulinum toxin"}


def datos_js():
    items = []
    for c in CIRUGIAS_NOON:
        items.append({"s": c["slug"], "n": c["nombre"], "c": c["corto"], "t": "Cirugía plástica", "k": CAT_CX[c["cat"]][0], "f": FONDO_ITEM[c["slug"]],
                      "d": c["datos"][0], "r": c["datos"][2], "p": PALABRAS.get(c["slug"], "")})
    for t in TRATAMIENTOS:
        items.append({"s": t["slug"], "n": t["nombre"], "c": t["corto"], "t": "Medicina estética", "k": CAT_ME[t["cat"]][0], "f": FONDO_ITEM[t["slug"]],
                      "d": t["datos"][0], "r": t["datos"][2], "p": (PALABRAS.get(t["slug"], "") + " " + SOLO_BUSCADOR.get(t["slug"], "")).strip()})
    items.append({"s": "criolipolisis", "n": "Criolipólisis", "c": "Grasa localizada que se elimina con frío, sin cirugía.", "t": "Medicina estética",
                  "k": CAT_ME["tecnologias"][0], "f": "seda-noche", "d": "1 a 3 sesiones por zona", "r": "Ninguna",
                  "p": "crio criolipolisis frio congelar grasa localizada abdomen flancos papada brazos muslos sin cirugia rollito"})
    data = {"items": items, "asistente": [{"k": k, "n": n, "o": [{"n": o, "s": ss} for o, ss in ops]} for k, n, ops in ASISTENTE],
            "wa": WHATSAPP}
    with open(os.path.join(AQUI, "assets", "catalogo.js"), "w", encoding="utf-8") as fh:
        fh.write("window.NOON=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";")


datos_js()
import guias as G
G.alt_foto = alt_foto
GUIAS = G.leer()  # artículos de la agencia: tarjetas del blog en el inicio y "lecturas relacionadas" en cada cirugía
MENU = [
    ("especialistas.html", "Especialistas"),
    ("seguridad.html", "Seguridad"),
    ("tu-proceso.html", "Tu proceso"),
    ("formas-de-pago.html", "Pagos"),
    ("otra-ciudad.html", "Si vienes de lejos"),
    ("pacientes-internacionales.html", "Pacientes en EE. UU."),
    ("blog.html", "Blog"),
    ("preguntas-frecuentes.html", "Preguntas"),
]


# ---------------------------------------------------------------- piezas nuevas
def nota_tc(texto=None):
    texto = texto or "La valoración no se abona al procedimiento ni se devuelve. Si abonas para separar tu cirugía y luego decides no operarte, se devuelve lo abonado con una retención del %s por gastos administrativos." % RETENCION
    return '<div class="nota-tc rev"><p>%s</p><a href="terminos-y-condiciones.html">Leer términos y condiciones</a></div>' % texto


def tarjetas(items):
    """items: (href, ceja, nombre, sub, fondo)"""
    out = ""
    for href, ceja, nombre, sub, f in items:
        out += '''<a class="tile rev%s" href="%s"><span class="tile-img" style="background-image:url(%s)"></span>
  <span class="tile-txt"><span class="ceja">%s</span><span class="nom">%s</span><span class="desde">%s</span><span class="ir">Descubrir</span></span></a>''' % (
            " sobre-claro" if f in CLARO else "", href, img(f), ceja, nombre, sub)
    return '<div class="tiles">%s</div>' % out


def catalogo(lista, tipo):
    """Lista de procedimientos como filas-enlace."""
    out = ""
    for p in lista:
        d = p["datos"]
        meta = ("%s · Recuperación %s" % (d[0], d[2].lower())) if tipo == "cx" else ("%s · %s" % (d[0], d[1]))
        out += '<li class="rev" data-q="%s"><a href="%s.html" data-img="%s"><b>%s</b><span class="c">%s</span><span class="m">%s</span><span class="fl" aria-hidden="true">→</span></a></li>' % (escape((p["nombre"] + " " + p["corto"] + " " + PALABRAS.get(p["slug"], "")).lower()), p["slug"], img(FONDO_ITEM.get(p["slug"], "seda-oscura")), p["nombre"], p["corto"], meta)
    return '<ul class="catalogo">%s</ul>' % out


def foto_esp(e, clase=""):
    ruta = os.path.join(AQUI, "assets", "equipo", e["foto"])
    if e["foto"] and os.path.exists(ruta):
        return '<img class="%s" src="assets/equipo/%s" alt="%s, %s de noon Clinic" loading="lazy">' % (clase, e["foto"], e["nombre"], e["rol"].lower())
    ini = "".join(x[0] for x in e["nombre"].replace("Dr. ", "").replace("Dra. ", "").split()[:2])
    return '<span class="monograma %s" role="img" aria-label="%s">%s</span>' % (clase, e["nombre"], ini)


def esp_de(area):
    return [e for e in ESPECIALISTAS if e["area"] == area]


# 7-dic-2026 (Laura: "noon es Fernando y Valeria"): "Quién te acompaña" = los 2 médicos de noon en cada ficha.
# Quien hace tu procedimiento va grande; el otro, en una línea, para lo que tu caso pueda necesitar además.
ACOMPANA = {"cirugia": ("Tus controles son con él hasta el alta. Si algo te preocupa entre un control y otro, escríbenos por WhatsApp.",
                        "Si además quieres cuidar tu piel o complementar con un tratamiento sin cirugía, te valora ella."),
            "estetica": ("En cada control revisa cómo responde tu piel y ajusta el plan contigo.",
                         "Si lo que buscas pide cirugía, te valora él, el cirujano plástico de noon.")}


def bloque_especialista(area, texto):
    es = esp_de(area)
    if not es:
        return ""
    e = es[0]
    otra = "estetica" if area == "cirugia" else "cirugia"
    o = (esp_de(otra) or [None])[0]
    mas, linea_otro = ACOMPANA.get(area, ("", ""))
    otro = ""
    if o:
        otro = ('<div class="esp-otro"><span class="esp-otro-foto">%s</span><p><b>%s</b><span class="esp-otro-rol">%s</span>%s '
                '<a href="especialistas.html#%s">Conocer a %s</a></p></div>' % (
                    foto_esp(o), o["nombre"], o["rol"], linea_otro, o["slug"], "la doctora" if o["nombre"].startswith("Dra.") else "el doctor"))
    return '''<section class="esp-bloque" id="especialista"><div class="esp-in">
  <figure class="rev">%s</figure>
  <div class="texto rev"><p class="ceja">Quién te acompaña</p><h2>%s</h2><p class="rol">%s</p><p class="sub">%s %s</p>
  <a class="enlace" href="especialistas.html#%s">%s</a>%s</div>
</div></section>''' % (foto_esp(e), e["nombre"], e["rol"], texto, mas, e["slug"], conocer_a(e), otro)


def conocer_a(e):
    """Texto del enlace a la ficha del médico. 7-dic-2026: con el nombre solo el Dr. Fernando Ruiz (que Google asocie cada cirugía
    con quien la hace); lo de la Dra. Valeria Enciso no se toca sin el sí de Laura."""
    return "Conocer al " + e["nombre"] if e["area"] == "cirugia" else "Conocer al especialista"


def enlace_medico(area="cirugia"):
    """El nombre del médico del área, enlazado a su ficha en /especialistas (hoy solo se usa para cirugía)."""
    e = esp_de(area)[0]
    return '<a href="especialistas.html#%s">%s</a>' % (e["slug"], e["nombre"])


def explorador():
    tabs = "".join('<button class="ex-tab%s" type="button" role="tab" data-z="%s">%s</button>' % (" on" if i == 0 else "", k, n) for i, (k, n, _) in enumerate(ZONAS))
    cards = ""
    for k, n, slugs in ZONAS:
        for sl in slugs:
            it = CX_N.get(sl) or TR_N.get(sl)
            es_cx = sl in CX_N
            f = FONDO_ITEM[sl]
            meta = ("%s · Recuperación %s" % (it["datos"][0], it["datos"][2].lower())) if es_cx else it["datos"][0]
            cards += '''<a class="ex-card%s" data-z="%s" href="%s.html"><span class="ex-img" style="background-image:url(%s)"></span>
  <span class="ex-txt"><span class="ceja">%s</span><b>%s</b><span class="c">%s</span><span class="m">%s</span></span></a>''' % (
                " sobre-claro" if f in CLARO else "", k, sl, img(f), "Cirugía plástica" if es_cx else "Medicina estética", it["nombre"], it["corto"], meta)
    return '''<section class="explora" id="explora">
  <div class="ex-cab"><div><p class="ceja rev">Explora</p><h2 class="rev">¿Qué zona quieres <em>tratar</em>?</h2></div>
    <div class="ex-ctrl"><button class="ex-prev" type="button" aria-label="Anterior">←</button><button class="ex-next" type="button" aria-label="Siguiente">→</button></div></div>
  <div class="ex-tabs rev" role="tablist">%s</div>
  <div class="ex-pista"><div class="ex-track">%s</div></div>
  <div class="ex-pie"><a class="enlace" href="cirugia-plastica.html">Todas las cirugías</a><a class="enlace" href="medicina-estetica.html">Todos los tratamientos</a></div>
</section>''' % (tabs, cards)


def asistente():
    return '''<section class="asistente" id="encuentra"><div class="capa" style="background-image:url(%s)"></div>
  <div class="as-in">
    <p class="ceja rev">Encuentra tu procedimiento</p>
    <h2 class="rev">Dos toques<br>y te <em>orientamos</em>.</h2>
    <div class="as-caja rev" data-asistente>
      <ol class="as-prog"><li class="on">Zona</li><li>Objetivo</li><li>Para ti</li></ol>
      <div class="as-paso" data-paso="1"><p class="as-preg">¿Qué te gustaría mejorar?</p><div class="as-ops"></div></div>
      <div class="as-paso" data-paso="2" hidden><p class="as-preg"></p><div class="as-ops"></div><button class="as-atras" type="button">← Volver</button></div>
      <div class="as-paso" data-paso="3" hidden><p class="as-preg">Esto podría ser para ti</p><div class="as-res"></div>
        <p class="as-nota">Es una orientación: la indicación final la da el especialista en tu valoración.</p>
        <div class="botones izq"><a class="boton lleno as-wa" href="#" target="_blank" rel="noopener">Agendar valoración por WhatsApp</a><button class="boton as-reset" type="button">Empezar de nuevo</button></div></div>
    </div>
  </div>
</section>''' % img("seda-noche")


def filtro_hub(cats, ph):
    return '''<div class="filtro-hub"><div class="fh-in">
  <label class="fh-buscar"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/></svg><input type="search" placeholder="%s" aria-label="Buscar"></label>
  <div class="fh-chips"><button type="button" class="on" data-c="">Todas</button>%s</div>
</div><p class="fh-vacio" hidden>No encontramos eso aquí. Prueba con el buscador de arriba o <a href="#" data-abrir-buscador>búscalo en toda la clínica</a>.</p></div>''' % (ph, "".join('<button type="button" data-c="%s">%s</button>' % (k, n) for k, n, d, f in cats))


def linea_tiempo(pasos):
    """Recuperación como línea de tiempo que se recorre tocando cada etapa."""
    marcas = "".join('<button type="button" class="lt-m%s" data-i="%d"><span class="lt-p"></span>%s</button>' % (" on" if i == 0 else "", i, t) for i, (t, _) in enumerate(pasos))
    textos = "".join('<p class="lt-t%s" data-i="%d">%s</p>' % (" on" if i == 0 else "", i, d) for i, (_, d) in enumerate(pasos))
    return '<div class="lt rev" data-lt><div class="lt-barra"><span class="lt-fill"></span></div><div class="lt-marcas">%s</div><div class="lt-textos">%s</div><div class="lt-nav"><button type="button" class="lt-ant" aria-label="Etapa anterior">←</button><button type="button" class="lt-sig" aria-label="Etapa siguiente">→</button></div></div>' % (marcas, textos)


def cinta(nombres, clase=""):
    fila = "".join('<span>%s</span><i aria-hidden="true">·</i>' % n for n in nombres)
    return '<div class="cinta-mov %s" aria-hidden="true"><div class="cm-track"><div class="cm-g">%s</div><div class="cm-g">%s</div></div></div>' % (clase, fila, fila)


def puertas():
    def puerta(href, num, titulo, texto, cats, fondo, cta):
        return '''<a class="puerta rev%s" href="%s"><span class="p-img" style="background-image:url(%s)"></span>
  <span class="p-txt"><span class="ceja">%s</span><span class="p-tit">%s</span><span class="p-desc">%s</span>
  <span class="p-cats">%s</span><span class="ir">%s</span></span></a>''' % (" sobre-claro" if fondo in CLARO else "", href, img(fondo), num, titulo, texto,
                                                 "".join("<i>%s</i>" % n for n in cats), cta)
    return '<section class="puertas" id="caminos">%s%s</section>' % (
        puerta("cirugia-plastica.html", "01 · Cirugía plástica", "Cirugía <em>plástica</em>", "Rostro, senos y contorno corporal, con un plan pensado para ti y acompañamiento hasta el alta.",
               [n for k, n, d, f in CATEGORIAS_CX], "seda-burdeos", "Explorar cirugías"),
        puerta("medicina-estetica.html", "02 · Medicina estética", "Medicina <em>estética</em>", "Inyectables, piel, tecnologías y bienestar. Resultados naturales, sin cirugía.",
               [n for k, n, d, f in CATEGORIAS_ME], "seda-champan", "Explorar tratamientos"))


ESPACIOS = [  # (foto, nombre, texto)
    ("recepcion", "Recepción", "Te recibimos con calma y sin filas."),
    ("consultorio", "Consultorio de valoración", "Donde empieza la conversación, con la ciudad de fondo."),
    ("cabina", "Cabina de medicina estética", "Equipada para tratamientos de piel, inyectables y tecnologías."),
    ("sala-procedimientos", "Sala de tratamientos", "Luz natural, orden y todo a mano."),
    ("sala-espera", "Sala de espera", "Un espacio privado para esperar tranquila."),
    ("recepcion-sala", "Recepción y sala", "Materiales cálidos, pocos elementos."),
    ("pasillo", "Circulación", "Espacios separados para tu privacidad."),
    ("vista", "La vista", "En lo alto, rodeada de verde."),
]


def bloque_clinica():
    """Mosaico discreto: 5 cuadros; cada uno alterna entre 2 fotos a su propio ritmo."""
    # Ronda 3 (9-nov-2026): los cuadros son pequeños (en celular, de 100 a 390 px de ancho) y cada foto pesaba hasta 200 KB a
    # 900 px. Se ofrecen también las de 480 y 720 px (assets/clinica/<foto>-480.webp, -720.webp) y el navegador escoge según el tamaño real del
    # cuadro y la pantalla; donde hace falta la grande, sigue bajando la grande. sizes = ancho que necesita cada cuadro.
    ANCHOS = ["(max-width: 800px) 50vw, 290px", "(max-width: 800px) 34vw, 230px", "(max-width: 800px) 34vw, 230px",
              "(max-width: 800px) 65vw, 460px", "(max-width: 800px) 100vw, 720px"]

    def chica(f, i):
        if not all(os.path.exists(os.path.join(AQUI, "assets", "clinica", f + x + ".webp")) for x in ("-480", "-720", "")):
            return ""
        return ' srcset="assets/clinica/%s-480.webp 480w, assets/clinica/%s-720.webp 720w, assets/clinica/%s.webp 900w" sizes="%s"' % (f, f, f, ANCHOS[i])

    extra = [("recepcion-sala", "Recepción y sala"), ("pasillo", "Circulación"), ("vista-2", "La vista")]
    base = [(f, n) for f, n, t in ESPACIOS]
    pares = [  # (foto principal, foto que se alterna)
        (base[0], extra[0]),   # recepción ↔ recepción y sala  (cuadro alto)
        (base[1], base[6]),    # consultorio ↔ circulación
        (base[2], base[3]),    # cabina ↔ sala de tratamientos
        (base[7], extra[2]),   # vista ↔ vista 2 (cuadro ancho)
        (base[4], base[3]),    # sala de espera ↔ sala de tratamientos (franja de abajo)
    ]
    cuadros = ""
    for i, (p1, p2) in enumerate(pares):
        figs = "".join('<figure class="%s"><img src="%s"%s alt="%s de noon Clinic" loading="lazy"></figure>' % ("on" if k == 0 else "", img("c:" + f), chica(f, i), n) for k, (f, n) in enumerate((p1, p2)))
        cuadros += '<div class="mz mz%d rev" data-mosaico>%s</div>' % (i, figs)
    return '''<section class="bloque-clinica" id="clinica"><div class="bcl-in">
  <div class="bcl-txt"><p class="ceja rev">La clínica</p><h2 class="rev">Un espacio pensado<br>para la <em>calma</em>.</h2>
  <p class="sub rev">Privacidad, luz natural y una vista abierta. Así se siente tu valoración en noon.</p></div>
  <div class="mosaico-cl">%s</div>
</div></section>''' % cuadros


def galeria_inicio():
    grandes = [ESPACIOS[0], ESPACIOS[1], ESPACIOS[2], ESPACIOS[7]]
    celdas = "".join('<figure class="g-item rev g%d"><img src="%s" alt="%s de noon Clinic" loading="lazy"><figcaption>%s</figcaption></figure>' % (i, img("c:" + f), n, n) for i, (f, n, t) in enumerate(grandes))
    return '''<section class="clinica-inicio" id="clinica">
  <div class="ci-cab"><div><p class="ceja rev">La clínica</p><h2 class="rev">Un espacio pensado<br>para la <em>calma</em>.</h2></div>
  <p class="sub rev">Privacidad, luz natural y una vista abierta. Así se siente tu valoración en noon.</p></div>
  <div class="galeria">%s</div>
  <a class="enlace rev" href="la-clinica.html">Recorre la clínica</a>
</section>''' % celdas


def subnav(pares):
    return '<nav class="subnav" aria-label="En esta página">%s</nav>' % "".join('<a href="#%s">%s</a>' % p for p in pares)


def barra_cta(nombre, quien, slug, msj):
    return '''<div class="barra-cta" aria-label="Agendar">
  <div class="bc-t"><b>%s</b><span>%s</span></div>
  <a class="boton lleno" href="%s" target="_blank" rel="noopener">Agendar<span class="solo-grande"> por WhatsApp</span></a>
</div>''' % (nombre, quien, wa(msj))


def datos_barra(pares):
    return '<section class="datos">%s</section>' % "".join('<div><span class="ceja">%s</span><b>%s</b></div>' % p for p in pares)


def accion_hero(p, cx, quien, msj, en=False):
    """Tarjeta de vidrio en la primera pantalla de la ficha: 3 datos, botón de WhatsApp y línea de inmediatez (opción C, elegida por Laura el 21-oct)."""
    d = p["datos"]
    boton = '<a class="boton lleno" href="%s" target="_blank" rel="noopener">%s</a>' % (wa(msj), "I want my consultation" if en else "Quiero mi valoración")
    nota = '<p class="hc-nota">%s</p>' % ("We reply on WhatsApp within minutes, during business hours." if en else "Te respondemos en minutos por WhatsApp, en horario de atención.")
    if en:
        filas = [("Duration", d[0]), ("Time off work", d[2]), ("Consultation with", quien)] if cx else [("Sessions", d[0]), ("Downtime", d[2]), ("Consultation with", quien)]
    else:
        filas = [("Duración", d[0]), ("Incapacidad", d[2]), ("Te valora", quien)] if cx else [("Sesiones", d[0]), ("Recuperación", d[2]), ("Te valora", quien)]
    tarjeta = '<div class="hc-tarjeta"><dl>%s</dl>%s%s</div>' % ("".join('<div><dt>%s</dt><dd>%s</dd></div>' % f for f in filas), boton, nota)
    return '<div class="hc">%s</div>' % tarjeta


def test_candidata(slug, tema):
    """Sección con el test "¿Soy candidata?" de 1 minuto (tests_candidata.py). Vacía si la ficha no tiene test.
    Misma mecánica y medición del test de /criolipolisis; la pinta assets/noon.js. Sin precio; el resultado orienta, no diagnostica."""
    t = TESTS_CANDIDATA.get(slug)
    if not t:
        return ""
    datos = json.dumps({"preguntas": t["preguntas"], "prioridad": t["prioridad"], "resultados": t["resultados"],
                        "wa": WHATSAPP, "msj": msj_wa(de=tema)}, ensure_ascii=False).replace("</", "<\\/")
    caja = '''<div class="test rev" data-test aria-live="polite">
  <div class="test-barra" aria-hidden="true"></div>
  <p class="test-paso"></p>
  <h3 class="test-p"></h3>
  <div class="test-o"></div>
  <div class="test-r" hidden>
    <h3 class="test-r-t"></h3>
    <p class="test-r-d"></p>
    <div class="botones izq"><a class="boton lleno test-wa" href="#" target="_blank" rel="noopener">Quiero mi valoración</a><a class="boton test-link" href="#" hidden></a></div>
    <p class="test-nota">%s</p>
    <button type="button" class="test-otra">Hacer el test otra vez</button>
  </div>
</div>
<script type="application/json" id="test-datos">%s</script>''' % (t["nota"], datos)
    return seccion("Test de 1 minuto", t["titulo"], caja, intro=t["intro"], sid="test")


# ---------------------------------------------------------------- "¿Cuánto cuesta…?" en las fichas de cirugía (ronda de ventas 2, 9-nov-2026)
# La gente busca "<cirugía> precio" y la ficha no le daba ninguna salida. Sin cifras: se explica de qué depende el valor (la misma
# respuesta de datos_noon_seo._PRESUPUESTO, que ya usaban 5 fichas) y un botón que pide el valor por WhatsApp nombrando la cirugía.
# Cómo se nombra cada cirugía dentro de la frase ("una rinoplastia", "un lifting…"): por defecto "una " + nombre en minúscula.
CON_ARTICULO = {
    "lifting-facial": "un lifting facial y de cuello", "recambio-de-implantes": "un recambio o retiro de implantes",
    "ginecomastia": "una cirugía de ginecomastia", "liposuccion": "una liposucción", "lifting-de-muslos": "un lifting de muslos",
    "mommy-makeover": "un mommy makeover",
}
MENSAJE_WA_VALOR = "Hola, vengo de la web y quiero saber el valor de %s"  # excepción a la frase única: pide el valor, no la cita


def con_articulo(c):
    return CON_ARTICULO.get(c["slug"]) or "una " + G.minus(c["nombre"])


def preguntas_cx(c):
    """Las preguntas de la ficha de una cirugía. Si ninguna responde "¿Cuánto cuesta…?", se suma al final con la respuesta de siempre."""
    preguntas = list(c["faq"]) + list(c.get("faq_nuevas", []))
    if not any(q.startswith("¿Cuánto cuesta") for q, r in preguntas):
        preguntas.append(("¿Cuánto cuesta %s en Medellín?" % con_articulo(c), PRESUPUESTO_CX))
    return preguntas


VALORACION_CX = ('<p class="sub rev"><strong>Tu valoración cuesta $200.000</strong> y no es solo una cita: sales con tu plan, '
                 'tu presupuesto por escrito y tu fecha posible de cirugía.</p>')


def bloque_precio(c, en=None):
    """Bloque breve "¿Cuánto cuesta…?": la misma respuesta de la pregunta de precio de la ficha + botón de WhatsApp. Sin cifras.
    en = textos de la ficha en inglés (fichas_en.py): el mismo bloque, "How much does … cost in Medellín?" (ronda 3, 9-nov-2026)."""
    if en:
        verbo, nombre = FE.CON_ARTICULO_EN[c["slug"]]
        respuesta = next((q["a"] for q in list(en["faq"]) + list(en.get("faq_nuevas", [])) if q["q"].startswith("How much") and " cost" in q["q"]), FE.PRESUPUESTO_EN)
        boton = "https://wa.me/" + WHATSAPP + "?text=" + quote(FE.MENSAJE_WA_VALOR_EN % nombre)
        return seccion("Cost", "How much %s %s cost in Medellín?" % (verbo, nombre),
                       '<p class="sub rev">%s</p><div class="botones izq rev"><a class="boton lleno" href="%s" target="_blank" rel="noopener">Ask for a quote on WhatsApp</a></div>' % (respuesta, boton), sid="precio")
    # T29h (25-dic-2026): "precio_bloque" = respuesta sin cifra cuando la pregunta de precio ya la trae y el bloque la muestra debajo (precio_fin_de_ano)
    respuesta = c.get("precio_bloque") or next(r for q, r in preguntas_cx(c) if q.startswith("¿Cuánto cuesta"))
    boton = "https://wa.me/" + WHATSAPP + "?text=" + quote(MENSAJE_WA_VALOR % con_articulo(c))
    guia = GUIA_PRECIO.get(c["slug"])
    pista = ('<p class="pista rev">Antes de comparar cotizaciones: <a href="%s.html">%s</a>.</p>' % guia) if guia and guia[0] not in respuesta else ""
    # 7-dic-2026 (Laura: "ejecuta todo", al aprobar la frase de la valoración): solo en las cirugías en español. Sin "se abona" (en promoción no se abona).
    pista = VALORACION_CX + pista
    pista = precio_fin_de_ano(c["slug"]) + pista
    return seccion("Precio", "¿Cuánto cuesta %s?" % con_articulo(c),
                   '<p class="sub rev">%s</p>%s<div class="botones izq rev"><a class="boton lleno" href="%s" target="_blank" rel="noopener">Pedir el valor por WhatsApp</a>'
                   '<a class="boton" href="formas-de-pago.html">Cómo se paga</a></div>' % (respuesta, pista, boton), sid="precio")


def precio_fin_de_ano(slug):
    """7-dic-2026 (Laura: "publica todas las mejoras"): el precio de fin de año que noon YA publica en promos/ y en inglés
    (landing_promos.PROMOS, dictado por Laura el 1-oct), también en la ficha en español. Se apaga solo el 15-ene-2027 (internacional.promos_vigentes)."""
    import internacional as INT, landing_promos as LP
    de = dict(INT.PROMO_DE, **{"mastopexia-sin-implantes": ["mastopexia-sin-implantes"], "mastopexia-con-implantes": ["mastopexia-con-implantes"]})
    if not INT.promos_vigentes() or slug not in de:
        return ""
    y = lambda xs: ", ".join(xs[:-1]) + " y " + xs[-1]
    nombres = {"mamoplastia-de-aumento": "Aumento de senos", "mastopexia-sin-implantes": "Mastopexia sin implantes",
               "mastopexia-con-implantes": "Mastopexia con implantes", "lipo": "Lipo con lipotransferencia y masajes"}
    filas = []
    for k in de[slug]:
        p = LP.PROMOS[k]
        filas.append('%s: %s<strong>%s</strong>. Incluye %s. <a href="promos/%s.html">Ver la promo</a>' % (
            nombres[k], "desde " if p["desde"] else "", p["precio"], y([LP.INC[i].lower() for i in p["incluye"]]), k))
    return ('<p class="sub rev"><strong>Precio de fin de año</strong>, para cirugías antes del %s.<br>%s</p>' % (LP.VIGENCIA, "<br>".join(filas)))


# 7-dic-2026: las 2 guías de precio de la agencia, enlazadas desde el bloque "¿Cuánto cuesta…?" de las cirugías relacionadas
# (en abdominoplastia y aumento de senos ya salen dentro de la respuesta de precio: ahí no se repiten).
_GUIA_ABDO = ("abdominoplastia-en-medellin-que-debe-incluir-el-precio", "qué debe incluir el precio de una abdominoplastia")
_GUIA_SENOS = ("aumento-de-senos-que-incluye-el-precio-y-que-preguntar", "aumento de senos: qué incluye el precio y qué preguntar")
GUIA_PRECIO = {"abdominoplastia": _GUIA_ABDO, "mini-abdominoplastia": _GUIA_ABDO, "lipoabdominoplastia-con-transferencia-glutea": _GUIA_ABDO,
               "mommy-makeover": _GUIA_ABDO, "cirugia-post-bariatrica": _GUIA_ABDO,
               "mamoplastia-de-aumento": _GUIA_SENOS, "mastopexia": _GUIA_SENOS, "mastopexia-con-implantes": _GUIA_SENOS, "recambio-de-implantes": _GUIA_SENOS}


def ver_tambien(p):
    """Una línea discreta que lleva a otra página relacionada (ej. la criolipólisis desde la lipo)."""
    return "".join('<p class="pista rev ver-tambien">%s <a href="%s">%s</a></p>' % (antes, href, texto) for antes, href, texto in p.get("ver_tambien", []))


def todo_sobre(p):
    """Bloque plegable 'Todo sobre…' (riesgos, para quién no es, preparación…), con el mismo acordeón de las preguntas."""
    if not p.get("todo"):
        return ""
    items = "".join('<details class="preg rev"><summary>%s</summary><div class="resp todo-resp">%s</div></details>' % (h, t) for h, t in p["todo"])
    return seccion("Antes de decidir", p["todo_titulo"], '<div class="preguntas">%s</div>' % items, sid="todo")


# Marcas que guias.sitemap() reemplaza por la fecha real del último cambio de la página (la de _lastmod.json): así la fecha
# visible, la del JSON-LD y la del sitemap son la misma, y la marca no cuenta como "cambio" al calcular la huella.
# Cambios que SE VEN (27-oct-2026), esperando el visto bueno de Laura: portada del inicio sin fundido, "Actualizado el…" en
# las fichas, la línea que lleva de cada guía a su ficha y la página nueva para quien viene de otra ciudad de Colombia.
# Para verlos en local: NOON_VISTA=1 python3 build.py. Cuando Laura apruebe: VISTO_BUENO = True y "estado": "publicado".
VISTO_BUENO = True  # Laura aprobó los cambios visibles del 27-oct-2026
VISTA = VISTO_BUENO or os.environ.get("NOON_VISTA") == "1"
ACTUALIZADO = '<p class="actualizado rev"><!--FECHA--></p>' if VISTA else ""
ACTUALIZADO_EN = '<p class="actualizado rev"><!--FECHA-EN--></p>' if VISTA else ""


def medico_ld():
    """7-dic-2026: el cirujano que hace la cirugía (Dr. Fernando Ruiz), en el JSON-LD de cada ficha de cirugía."""
    e = esp_de("cirugia")[0]
    return {"@type": TIPO_MEDICO, "@id": DOMINIO + "/especialistas#" + e["slug"], "name": e["nombre"], "jobTitle": e["rol"], "url": DOMINIO + "/especialistas#" + e["slug"]}


def esquema_ficha(p, cat_n, hub, hub_n, tipo, preguntas=None):
    url = DOMINIO + "/" + p["slug"]
    out = [{"@context": "https://schema.org", "@type": "MedicalWebPage", "url": url, "name": p["nombre"], "inLanguage": "es-CO",
            "about": {"@type": tipo, "name": p["nombre"], "description": " ".join(p["que_es"])},
            "publisher": {"@id": DOMINIO + "/#clinica"}, "dateModified": "__FECHA__", **({"mentions": medico_ld()} if p["slug"] in CX_N else {})},
           {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
               {"@type": "ListItem", "position": 1, "name": "noon Clinic", "item": DOMINIO + "/"},
               {"@type": "ListItem", "position": 2, "name": hub_n, "item": DOMINIO + "/" + hub},
               {"@type": "ListItem", "position": 3, "name": p["nombre"], "item": url}]}]
    preguntas = list(p["faq"]) + list(p.get("faq_nuevas", [])) if preguntas is None else preguntas
    if preguntas:
        out.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": re.sub("<[^>]+>", "", q), "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", r)}} for q, r in preguntas]})
    return out


# Noche IA 29-nov-2026 · "En corto": la respuesta directa al comienzo de cada página que vende, para la persona apurada y para
# los buscadores con IA (ChatGPT, Gemini, Perplexity…), que citan frases que dicen QUÉ es, DÓNDE, QUIÉN lo hace. Solo con datos
# que la ficha ya publica (nombre, "corto", duración, anestesia, incapacidad o sesiones) y con la sede y el especialista del pie.
SEDE_CORTA = "Torre Médica El Tesoro 2, El Poblado, Medellín"


def en_corto(titulo, texto, ceja="En corto"):
    return seccion(ceja, titulo, '<p class="sub rev">%s</p>' % texto, "en-corto", sid="en-corto")


def corto_cx(c):
    d = c["datos"]
    return en_corto(c["nombre"] + ", <em>en corto</em>.",
                    "En noon Clinic (%s), la valoración y la cirugía de %s están a cargo del %s, cirujano plástico: el mismo especialista "
                    "de la primera consulta al alta, y siempre en salas de cirugía habilitadas (%s), nunca en un consultorio. %s "
                    "Como guía: duración, %s; anestesia, %s; incapacidad aproximada, %s. Todo empieza con una valoración presencial en Medellín, "
                    "donde te dicen si es para ti y recibes tu plan por escrito." % (
                        SEDE_CORTA, G.minus(c["nombre"]), enlace_medico("cirugia"), SEDE_QX, c["corto"], d[0].lower() if not d[0][:2].isupper() else d[0], d[1].lower(), d[2].lower()))


def corto_me(t):
    d = t["datos"]
    return en_corto(t["nombre"] + ", <em>en corto</em>.",
                    "En noon Clinic (%s), la valoración y el tratamiento de %s están a cargo de la Dra. Valeria Enciso, médica estética. %s "
                    "Como guía: sesiones, %s; duración, %s; recuperación, %s. Es un tratamiento médico sin cirugía y empieza con una valoración "
                    "para definir qué necesitas y qué no." % (
                        SEDE_CORTA, G.minus(t["nombre"]), t["corto"], d[0].lower(), d[1].lower(), d[2].lower()))


# ================================================================ INICIO
pagina("index.html", "noon Clinic · Cirugía plástica y medicina estética",
       "Clínica de cirugía plástica y medicina estética. Rostro, senos, contorno corporal, inyectables, piel y tecnologías, con médicos especializados.",
       '''<section class="hero completo portada"><div class="capa" style="background-image:url(%s)"></div><canvas class="seda-viva" data-p="oscura" aria-hidden="true"></canvas><div class="hero-in">
  <img class="logo-hero rev" src="assets/logo-noon-claro.png" alt="noon Clinic" width="900" height="295">
  <p class="ceja rev">Estética con criterio</p>
  <h1 class="sub rev">Cirugía plástica y medicina estética en Medellín</h1>
  <button class="hero-buscar rev" type="button" data-abrir-buscador><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/></svg><span>¿Qué te gustaría mejorar?</span></button>
  <div class="hero-acciones rev"><a class="boton lleno" href="#encuentra">Encuentra tu procedimiento</a><a class="boton" href="valoracion.html">Agendar valoración</a></div>
</div><a class="bajar" href="#clinica" aria-label="Bajar">Descubrir</a></section>''' % img("seda-oscura")
       + bloque_clinica()
       + puertas()
       + explorador()
       + cinta([x for par in zip([c["nombre"] for c in CIRUGIAS_NOON], [t["nombre"] for t in TRATAMIENTOS]) for x in par][:16])
       + frase("Lo que creemos", "Primero <em>entendemos</em>.<br>Después hablamos de posibilidades.",
               "La recomendación nace del criterio clínico y de lo que cada persona quiere preservar.", sid="creemos")
       + asistente()
       + dividir("foto-luz", '''<p class="ceja">Medicina estética</p><h2>Realzar <em>lo tuyo</em>.</h2>
<p class="sub">Tratamientos médicos no quirúrgicos para la piel, el rostro y el cuerpo. Resultados naturales, con criterio clínico.</p>%s<a class="enlace" href="medicina-estetica.html">Ver todos los tratamientos</a>''' % (
           '<ul class="catalogo corto">%s</ul>' % "".join('<li><a href="medicina-estetica.html#%s"><b>%s</b><span class="c">%s</span><span class="fl" aria-hidden="true">→</span></a></li>' % (k, n, d) for k, n, d, f in CATEGORIAS_ME)))
       + seccion("Especialistas", "Médicos especializados.<br>Decisiones <em>personales</em>.", '<div class="esp-duo">%s</div><a class="enlace rev" href="especialistas.html">Conocer a los especialistas</a>' % "".join(
           '<a class="esp-card rev" href="especialistas.html#%s"><span class="esp-foto">%s</span><span class="esp-nom">%s</span><span class="esp-rol">%s</span></a>' % (e["slug"], foto_esp(e), e["nombre"], e["rol"]) for e in ESPECIALISTAS), "sin-borde esp-centro")
       + '''<section class="foto-frase"><div class="capa" style="background-image:url(%s)"></div><div class="caja"><p class="ceja rev">Seguridad</p><p class="grande rev">Tu tranquilidad es parte <em>del resultado</em>.</p><a class="boton rev" href="seguridad.html">Cómo cuidamos tu procedimiento</a></div></section>''' % img("foto-espera")
       + seccion("Tu proceso", "Tres <em>pasos</em>.", '<ol class="pasos">%s</ol>' % "".join(
           '<li class="rev"><span class="n">%s</span><b>%s</b><span>%s</span></li>' % x for x in [
               ("I", "Valoración", "Te escuchamos, te examinamos y te decimos qué tiene sentido para ti."),
               ("II", "Tu plan por escrito", "Procedimiento, tiempos, cuidados y presupuesto, claros desde el principio."),
               ("III", "Procedimiento y seguimiento", "Con acompañamiento cercano hasta el alta.")]))
       + G.bloque_lecturas(G.ultimas(GUIAS, colombia_primero=True), "Blog", "Para leer <em>antes de decidir</em>.", sid="blog")
       + cierre(),
       esquema=[{"@context": "https://schema.org", "@type": "WebSite", "@id": DOMINIO + "/#web", "name": "noon Clinic", "alternateName": ["noon", "noon Clinic Medellín"],
                 "url": DOMINIO + "/", "inLanguage": "es-CO", "publisher": {"@id": DOMINIO + "/#clinica"}},
                {"@context": "https://schema.org", "@type": "MedicalClinic", "@id": DOMINIO + "/#clinica", "availableService": [
                    {"@type": "MedicalProcedure", "name": x["nombre"], "url": DOMINIO + "/" + x["slug"]} for x in CIRUGIAS_NOON + TRATAMIENTOS]}], og_tipo="website")


# ================================================================ CIRUGÍA PLÁSTICA (hub)
bloques_cx = ""
for k, n, d, f in CATEGORIAS_CX:
    lista = [c for c in CIRUGIAS_NOON if c["cat"] == k]
    bloques_cx += '<section class="sec cat-bloque" id="%s"><div class="sec-in"><header class="sec-cab"><p class="ceja rev">Cirugía plástica</p><h2 class="rev">%s</h2><p class="sub rev">%s</p></header><div class="sec-cuerpo">%s</div></div></section>' % (k, n, d, catalogo(lista, "cx"))
pagina("cirugia-plastica.html", "Cirugía plástica", "Cirugía plástica en noon Clinic: rostro, senos, contorno corporal y procedimientos combinados.",
       hero("seda-burdeos", "Cirugía plástica", "Cirugía plástica<br>en <em>Medellín</em>.", "Con criterio: cada cirugía empieza entendiendo qué quieres lograr y qué quieres preservar.", "alto")
       + en_corto("Cirugía plástica, <em>en corto</em>.",
                  "En noon Clinic, en Medellín, las cirugías plásticas las valora y las opera el Dr. Fernando Ruiz, cirujano plástico: %d cirugías de rostro, "
                  "senos, contorno corporal (como la <a href=\"liposuccion.html\">liposucción en Medellín</a>), combinadas e íntima. La valoración es presencial en la %s, y la cirugía se hace en salas de cirugía "
                  "habilitadas (%s), nunca en un consultorio. El precio depende de tu caso: lo recibes por escrito, con tu plan, después de la valoración." % (
                      len(CIRUGIAS_NOON), SEDE_CORTA, SEDE_QX))
       + filtro_hub(CATEGORIAS_CX, "Busca una cirugía: nariz, abdomen, senos…")
       + cinta([c["nombre"] for c in CIRUGIAS_NOON], "suave")
       + bloques_cx
       + bloque_especialista("cirugia", "Te valora y te opera el mismo especialista, que te acompaña desde la primera consulta hasta el alta.")
       + G.lista_madre(GUIAS, "cirugia-plastica.html", "Guías de cirugía plástica", "Para leer <em>antes de decidir</em>.",
                       '<a class="enlace rev" href="cirugia-estetica-en-colombia-en-cifras.html">Cirugía estética en Colombia en cifras 2026</a>'
                       '<a class="enlace rev" href="plastic-surgery-medellin.html" hreflang="en" lang="en">Plastic surgery in Medellín, Colombia (English)</a>')
       + cierre(), alterna=FE.HUB_CX if FE.FICHAS_EN else None)

# ================================================================ UNA PÁGINA POR CIRUGÍA
# 15-dic-2026: /liposuccion es la página principal de "liposucción en Medellín". Refuerzo: entrada en palabras de paciente, tabla para comparar con las
# otras opciones publicadas, lipo ultrasónica/VASER/láser explicada con la ASPS sin decir que noon la ofrece, y preguntas reales.
# Va aquí y no en datos_noon_seo.py para no cambiar la huella ?v= de todas las páginas (build.py no entra en _HUELLA).
# Datos: fichas publicadas (datos de cada procedimiento) y _agencia-seo/hechos.md. Sin precios de cirugía ni promesas.
_ASPS_LIPO = "https://www.plasticsurgery.org/cosmetic-procedures/liposuction"
_TABLA_LIPO = ('<div class="tabla-caja rev"><table><thead><tr><th>Opción</th><th>Para qué sirve</th><th>Cómo se hace</th><th>Incapacidad aprox.</th><th>Resultado final</th></tr></thead><tbody>'
               '<tr><td>Liposucción</td><td>Grasa localizada en una o varias zonas</td><td>Cirugía de 2 a 5 horas, con anestesia general o raquídea</td><td>2 a 3 semanas</td><td>3 a 6 meses</td></tr>'
               '<tr><td><a href="lipo-360.html">Lipo 360</a></td><td>Abdomen, cintura y espalda en una sola cirugía</td><td>Cirugía de 2 a 5 horas, con anestesia general o raquídea</td><td>2 a 3 semanas</td><td>3 a 6 meses</td></tr>'
               '<tr><td><a href="abdominoplastia.html">Abdominoplastia</a></td><td>Piel que sobra, grasa y músculo del abdomen</td><td>Cirugía de 3 a 4 horas, con anestesia general</td><td>2 a 3 semanas</td><td>6 a 12 meses</td></tr>'
               '<tr><td><a href="criolipolisis.html">Criolipólisis</a></td><td>Grasa localizada en una zona puntual, si prefieres no operarte</td><td>Sin cirugía: frío controlado, de 1 a 3 sesiones por zona</td><td>Sin incapacidad</td><td>Entre la semana 8 y la 12</td></tr>'
               '</tbody></table></div>')
REFUERZO_FICHA = {
    "liposuccion": {
        "intro": ("Saca la grasa que no cede con dieta ni ejercicio en abdomen, cintura, espalda, brazos o muslos. Es para ti si tu peso está "
                  "estable y tu piel es firme; para bajar de peso o tensar piel suelta, la lipo no sirve."),
        "texto_especialista": "Tu valoración es con el mismo cirujano que te opera: cirujano plástico, estético y reconstructivo.",
        # el plegable viejo "Las técnicas que describe la ASPS" repite la sección nueva de técnicas: se quita solo en esta ficha
        "quitar_todo": ["Las técnicas que describe la ASPS"],
        "secciones": [
            ("Compara", "¿Lipo u <em>otra opción</em>?", _TABLA_LIPO
             + '<p class="pista rev">Equipo médico de noon. Son los tiempos de guía de cada ficha; los exactos te los da tu cirujano en la valoración.</p>', "",
             "Para la grasa localizada hay más de un camino. Así se comparan las opciones que hacemos en noon.", "compara"),
            ("Técnicas", "Lipo ultrasónica, <em>VASER</em> o láser",
             '<p class="sub rev">¿Llegaste buscando lipo ultrasónica o VASER? Son técnicas de la misma cirugía: según la <a href="%s/procedure">ASPS</a>, '
             'la de ultrasonido usa vibraciones que generan energía para disolver la grasa antes de aspirarla, la VASER es una versión más reciente de '
             'esa técnica y la de láser hace lo mismo con un láser.</p>'
             '<p class="sub rev">Esa energía trae un riesgo propio: entre los riesgos de la lipo, la <a href="%s/safety">ASPS</a> nombra la quemadura '
             'térmica con la técnica de ultrasonido. Qué técnica conviene en tu caso, y con cuál trabaja el Dr. Fernando Ruiz, te lo explica él '
             'en la valoración presencial, después de examinarte.</p>' % (_ASPS_LIPO, _ASPS_LIPO), "marfil", "", "tecnicas"),
        ],
        "faq": [
            ("¿Cuándo se ve el resultado de la liposucción?",
             'La hinchazón baja despacio, así que el resultado final se ve entre los 3 y los 6 meses, como tiempo de guía; en cada control tu cirujano '
             'revisa cómo vas. Lo explicamos paso a paso en <a href="liposuccion-cuando-se-ve-el-resultado-final.html">cuándo se ve el resultado final de la lipo</a>.'),
            ("¿Quién no es buena candidata para una liposucción?",
             'Según la <a href="%s/candidates">ASPS</a>, la mejor candidata está cerca de su peso ideal, con piel firme y elástica, buena salud '
             'y sin fumar ni vapear. Si lo que buscas es bajar de peso o tensar piel flácida, la lipo no es para ti. La indicación final la da tu '
             'cirujano en la valoración.' % _ASPS_LIPO),
            ("¿Qué riesgos tiene la liposucción?",
             'Como toda cirugía, tiene riesgos. La <a href="%s/safety">ASPS</a> nombra, entre otros, los de la anestesia, morados e inflamación, '
             'infección, contornos irregulares, cambios en la sensibilidad, trombosis venosa profunda y, con la técnica de ultrasonido, quemaduras '
             'térmicas. Antes de decidir, tu cirujano te los explica uno a uno y firmas un consentimiento informado.' % _ASPS_LIPO),
            ("¿Cómo sé si la clínica está habilitada?",
             'En el <a href="https://prestadores.minsalud.gov.co/habilitacion/">REPS</a>, el registro oficial del Ministerio de Salud, consultas si la '
             'clínica o la sede quirúrgica está habilitada. En noon, la lipo se hace siempre en salas de cirugía habilitadas (Q2), nunca en un consultorio.'),
        ],
    },
}
# T28b (16-dic-2026): /labios-con-acido-hialuronico para "ácido hialurónico en Medellín" y "precio de labios con ácido hialurónico".
# Sin cifra: noon no publica el precio de los labios; se explica de qué depende. El resto del rostro va en /acido-hialuronico (no se canibaliza).
# Fuentes: _agencia-seo/hechos.md (bloques "Ácido hialurónico" y "Labios con ácido hialurónico").
_FDA_ES_RELLENOS = "https://www.fda.gov/consumers/articulos-para-el-consumidor-en-espanol/que-hacer-y-que-no-hacer-con-los-rellenos-dermicos-para-las-arrugas-los-labios-y-otras-partes"
_FDA_RELLENOS = "https://www.fda.gov/medical-devices/aesthetic-cosmetic-devices/dermal-fillers-soft-tissue-fillers"
_FDA_FOLLETO_LABIOS = "https://www.accessdata.fda.gov/cdrh_docs/pdf17/P170002S030D.pdf"
_FDA_PLUMAS = "https://www.fda.gov/news-events/press-announcements/la-fda-advierte-al-publico-y-los-profesionales-de-la-salud-que-no-utilicen-dispositivos-sin-aguja"
_ASPS_RELLENOS = "https://www.plasticsurgery.org/cosmetic-procedures/dermal-fillers"
_ASPS_LABIOS = "https://www.plasticsurgery.org/news/articles/from-gloss-to-surgery-every-lip-augmentation-option-ranked"
_ASPS_BESO = "https://www.plasticsurgery.org/news/articles/this-kiss-this-kiss-exploring-the-love-story-patients-have-with-lip-fillers"
_AAD_RELLENOS = "https://www.aad.org/public/cosmetic/wrinkles/fillers-faqs"
_INVIMA_AH = "https://www.invima.gov.co/biblioteca/preview/101499"
_INVIMA_REGISTROS = "https://www.invima.gov.co/consulta-registros-sanitarios"
_PRECIO_LABIOS = ('No publicamos un precio fijo porque depende de tu caso. Cambia según cuánto producto necesitas y, según la '
                  '<a href="%s">información para pacientes</a> de un relleno de labios aprobado por la FDA, esa cantidad depende de qué tan llenos son '
                  'tus labios y de lo que buscas. También cuenta si es tu primera vez o un retoque sobre un relleno anterior. Tu médica lo define al '
                  'examinarte, y después de la valoración presencial con la Dra. Valeria Enciso en Medellín recibes el presupuesto por escrito, con tu plan.' % _FDA_FOLLETO_LABIOS)
_PRECIO_LABIOS_FAQ = ('Depende de cuánto producto necesites, de si es tu primera vez o un retoque y de lo que defina tu médica al examinarte. Por eso no '
                      'publicamos un precio fijo: te lo damos por escrito después de la valoración presencial con la Dra. Valeria Enciso en Medellín.')
REFUERZO_FICHA["labios-con-acido-hialuronico"] = {
    "intro": ("Si sientes que tus labios son finos, perdieron volumen o no tienen contorno, el ácido hialurónico puede darles volumen, definir su forma e hidratarlos sin cirugía. Es temporal: el cuerpo lo va absorbiendo. "
              "En Medellín lo aplica la Dra. Valeria Enciso, médica estética de noon, después de valorarte."),
    # el plegable "Para quién no es, o cuándo conviene esperar" queda dentro de la sección nueva "Para quién sí y para quién no"
    "quitar_todo": ["Para quién no es, o cuándo conviene esperar"],
    "secciones": [
        ("Para quién", "Para quién sí y <em>para quién no</em>", lineas([
            ("Sí: tus labios son finos, perdieron volumen o quieres definir su contorno",
             'La <a href="%s">FDA</a>, la agencia de salud de EE. UU., incluye aumentar el volumen de los labios entre los usos aprobados de los '
             'rellenos dérmicos, y la <a href="%s">ASPS</a> explica que el ácido hialurónico es el relleno de labios más popular.' % (_FDA_ES_RELLENOS, _ASPS_LABIOS)),
            ("Sí: estás sana, no fumas y esperas un cambio realista",
             'Es el perfil que describe la <a href="%s/candidates">ASPS</a> para los rellenos. Cuenta con repetirlo: según la '
             '<a href="%s">ASPS</a>, el relleno de labios no es permanente y para mantenerlo hacen falta nuevas sesiones.' % (_ASPS_RELLENOS, _ASPS_BESO)),
            ("Con calma: si tus labios son muy finos",
             'La <a href="%s">Academia Estadounidense de Dermatología (AAD)</a> aconseja ir de a poco en labios muy finos, sin buscar un '
             'cambio drástico, para que el resultado se vea natural.' % _AAD_RELLENOS),
            ("No por ahora: estás embarazada o lactando",
             'La <a href="%s">FDA</a> aclara que no se conoce la seguridad de los rellenos en el embarazo ni en la lactancia.' % _FDA_RELLENOS),
            ("No por ahora: tienes la piel inflamada o con infección en la zona",
             'Según la <a href="%s">FDA</a>, el relleno se aplaza hasta controlar la inflamación. Si te salen fuegos (herpes labial), cuéntaselo a tu '
             'médica: la <a href="%s">información para pacientes</a> de un relleno de labios aprobado advierte que la inyección puede provocar un brote.' % (_FDA_RELLENOS, _FDA_FOLLETO_LABIOS)),
            ("Antes, cuéntale a tu médica: alergias o problemas de coagulación",
             'La <a href="%s">FDA</a> advierte que los rellenos pueden no ser adecuados para ti si tienes un trastorno de la coagulación o algunas alergias, '
             'y en su <a href="%s">página sobre rellenos</a> pide avisar si eres alérgica a la lidocaína u otros anestésicos locales.' % (_FDA_ES_RELLENOS, _FDA_RELLENOS)),
        ]) + '<p class="pista rev">Texto del equipo médico de noon.</p>', "", "", "para-quien"),
        ("Precio", "¿Cuánto cuestan los labios con ácido hialurónico?",
         '<p class="sub rev">%s</p><div class="botones izq rev"><a class="boton lleno" href="%s" target="_blank" rel="noopener">Pedir el valor por WhatsApp</a>'
         '<a class="boton" href="formas-de-pago.html">Cómo se paga</a></div>' % (
             _PRECIO_LABIOS, "https://wa.me/" + WHATSAPP + "?text=" + quote(MENSAJE_WA_VALOR % "los labios con ácido hialurónico")), "marfil", "", "precio"),
        ("Seguridad", "Cómo saber si te lo aplican <em>de forma segura</em>", lineas([
            ("Que lo aplique un profesional de la salud autorizado, en un entorno clínico",
             'La <a href="%s">FDA</a> pide que los rellenos los aplique un profesional de la salud autorizado, con aguja o cánula y en un entorno '
             'clínico, y la <a href="%s">AAD</a> advierte que los efectos graves son más probables cuando quien inyecta no tiene formación médica. '
             'En noon lo hace la <a href="especialistas.html#valeria-enciso">Dra. Valeria Enciso</a>, médica estética.' % (_FDA_PLUMAS, _AAD_RELLENOS)),
            ("Nunca con plumas sin aguja",
             'La <a href="%s">FDA</a> advirtió en 2021 que no se usen las llamadas plumas de hialurón ni otros aparatos sin aguja para rellenar '
             'labios: se han reportado lesiones graves, algunas permanentes, en la piel, los labios y los ojos. Tampoco hay rellenos aprobados para '
             'aplicarse en casa.' % _FDA_PLUMAS),
            ("Pide el nombre del producto y revisa su registro INVIMA",
             'En 2016 el <a href="%s">INVIMA</a> alertó por un ácido hialurónico falsificado detectado en Medellín y pidió exigir registro sanitario '
             'vigente, verificarlo en su <a href="%s">consulta de registros sanitarios</a> y no comprar rellenos por internet.' % (_INVIMA_AH, _INVIMA_REGISTROS)),
            ("Que te pregunten por tu salud y te expliquen los riesgos",
             'Según la <a href="%s/consultation">ASPS</a>, en la consulta te preguntan por tus enfermedades, alergias, medicamentos y rellenos '
             'anteriores, y antes del tratamiento firmas un <a href="%s/safety">consentimiento informado</a>.' % (_ASPS_RELLENOS, _ASPS_RELLENOS)),
            ("Señales que piden atención médica inmediata",
             'Dolor que aumenta en vez de bajar, cambios en la visión, piel blanca, gris o azulada cerca de la zona, o signos de derrame cerebral. '
             'Lo indican la <a href="%s">FDA</a> y la <a href="%s">información para pacientes</a> de un relleno de labios aprobado: '
             'en ese caso no esperes al control.' % (_FDA_RELLENOS, _FDA_FOLLETO_LABIOS)),
        ], numerar=True) + '<p class="pista rev">Esta lista te sirve para elegir dónde hacerte el tratamiento, sea en noon o en otro lugar.</p>', "", "", "seguro"),
    ],
    "faq": [
        ("¿Cuánto cuestan los labios con ácido hialurónico en Medellín?", _PRECIO_LABIOS_FAQ),
        ("¿Quién no debe ponerse ácido hialurónico en los labios?",
         'Conviene esperar si estás embarazada o lactando, porque la <a href="%s">FDA</a> aclara que no se conoce su seguridad en esa etapa, o si '
         'tienes la piel inflamada o con infección en la zona. Si tienes alergias o un trastorno de la coagulación, cuéntaselo a tu médica '
         'antes: la indicación la da ella en la valoración.' % _FDA_RELLENOS),
        ("¿Cómo sé si el ácido hialurónico que me van a poner es legal?",
         'Pide el nombre del producto y verifica su registro sanitario en la <a href="%s">consulta oficial del INVIMA</a>. El INVIMA recomienda no '
         'comprar rellenos por internet y que los aplique un profesional de la salud capacitado.' % _INVIMA_REGISTROS),
    ],
}
# T29b (17-dic-2026): /mamoplastia-de-aumento es la dueña de "aumento de senos en Medellín" (Google mostraba /mommy-makeover y la guía de EE. UU.).
# Precio: solo el de fin de año que noon ya publica (landing_promos.PROMOS, también en el bloque de precio de esta ficha) y solo mientras está vigente.
# Fuentes abiertas el 17-dic-2026 (WebFetch): FDA "Things to Consider…" (vigente 03/08/2023), FDA "Risks and Complications…" (vigente 12/15/2023),
# ASPS Breast Augmentation (introducción, candidates, safety). Ver _agencia-seo/hechos.md, bloque "Mamoplastia de aumento". Sin marcas de implantes.
import internacional as _INT_MAM, landing_promos as _LP_MAM
_FDA_IMPL_ANTES = "https://www.fda.gov/medical-devices/breast-implants/things-consider-getting-breast-implants"
_FDA_IMPL_RIESGOS = "https://www.fda.gov/medical-devices/breast-implants/risks-and-complications-breast-implants"
_ASPS_AUM = "https://www.plasticsurgery.org/cosmetic-procedures/breast-augmentation"
_PRECIO_MAM = ""
if _INT_MAM.promos_vigentes():
    _PRECIO_MAM = (" Precio de fin de año: <strong>%s</strong>, con los implantes incluidos, para cirugías antes del %s."
                   % (_LP_MAM.PROMOS["mamoplastia-de-aumento"]["precio"], _LP_MAM.VIGENCIA))
REFUERZO_FICHA["mamoplastia-de-aumento"] = {
    "h1": "Aumento de senos en <em>Medellín</em>",
    "intro": ("¿Sientes tus senos pequeños o perdieron volumen después de un embarazo? Para un aumento de senos en noon Clinic, en Medellín, el mismo especialista te valora y te opera: "
              "el Dr. Fernando Ruiz, cirujano plástico, en salas de cirugía habilitadas." + _PRECIO_MAM),
    # el plegable "Para quién no es" queda completo dentro de la sección nueva "Para quién sí y para quién no"
    "quitar_todo": ["Para quién no es"],
    "secciones": [
        ("Para quién", "Para quién sí y <em>para quién no</em>", lineas([
            ("Sí: sientes tus senos pequeños para tu cuerpo, o perdieron forma y volumen",
             'Después de un embarazo, al bajar de peso o con los años. También si un seno es más grande que el otro. Son los casos que describe la '
             '<a href="%s/candidates">ASPS</a>, la Sociedad Estadounidense de Cirujanos Plásticos.' % _ASPS_AUM),
            ("Sí: estás sana, tus senos ya terminaron de desarrollarse y esperas un cambio realista",
             'Así describe la <a href="%s/candidates">ASPS</a> a la buena candidata.' % _ASPS_AUM),
            ("No por ahora: estás embarazada o lactando",
             'Primero termina esa etapa: la <a href="%s/candidates">ASPS</a> pide no estar embarazada ni lactando. Si planeas un embarazo más adelante, cuéntaselo a tu cirujano en la valoración.' % _ASPS_AUM),
            ("Otra cirugía: lo que te molesta es que el seno está caído",
             'El implante da volumen, pero según la <a href="%s">ASPS</a> no corrige un seno muy caído: a veces hace falta un levantamiento, en la misma '
             'cirugía o en otra. Eso es la <a href="mastopexia.html">mastopexia</a>; si además quieres volumen, la '
             '<a href="mastopexia-con-implantes.html">mastopexia con implantes en Medellín</a>.' % _ASPS_AUM),
            ("No: lo haces por otra persona",
             'Tiene que ser una decisión tuya, aunque alguien más se ofrezca a pagarla. Así lo plantea la <a href="%s/candidates">ASPS</a>.' % _ASPS_AUM),
        ]) + '<p class="pista rev">Equipo médico de noon. La indicación final la da tu cirujano en la valoración.</p>', "", "", "para-quien"),
        ("Implantes", "Implantes: <em>lo que conviene saber</em>", lineas([
            ("No duran toda la vida",
             'La <a href="%s">FDA</a>, la agencia que regula los implantes en EE. UU., dice que no son dispositivos para toda la vida: entre más años los '
             'tienes, más probable es que haya que retirarlos o cambiarlos. La <a href="%s/safety">ASPS</a> agrega que puede hacer falta otra cirugía '
             'para cambiar uno o los dos.' % (_FDA_IMPL_ANTES, _ASPS_AUM)),
            ("Las complicaciones más comunes",
             'Según la <a href="%s">FDA</a>, son la contractura capsular (el seno se endurece alrededor del implante), volver a operarse '
             'y retirar el implante.' % _FDA_IMPL_ANTES),
            ("Controles aunque te sientas bien",
             'La mayoría de las rupturas de los implantes de silicona no dan síntomas y, por lo general, no cambian cómo se ve o se siente el implante. Por eso la '
             '<a href="%s">FDA</a> habla de controles con resonancia o ecografía: la resonancia es el método más efectivo para encontrarlas. '
             'Cuándo hacerlos te lo indica tu cirujano.' % _FDA_IMPL_RIESGOS),
            ("BIA-ALCL: qué es y qué vigilar",
             'Es un linfoma asociado a los implantes: según la <a href="%s">FDA</a>, un cáncer del sistema inmune. Aparece con más frecuencia con '
             'implantes texturizados que con lisos. Si notas hinchazón o dolor que no se quitan, habla con tu cirujano para que te revise. '
             'La <a href="%s/safety">ASPS</a> lo incluye en la lista de riesgos junto con otros cánceres muy raros en la cápsula del implante.' % (_FDA_IMPL_RIESGOS, _ASPS_AUM)),
        ], numerar=True) + '<p class="pista rev">El tipo, el tamaño y el perfil del implante los define tu cirujano contigo en la valoración, según tus medidas.</p>',
         "marfil", "", "implantes"),
    ],
    "fuentes": lineas([
        ('<a href="%s">FDA: Things to Consider Before Getting Breast Implants</a>' % _FDA_IMPL_ANTES, "Consultada el 17 de diciembre de 2026."),
        ('<a href="%s">FDA: Risks and Complications of Breast Implants</a>' % _FDA_IMPL_RIESGOS, "Consultada el 17 de diciembre de 2026."),
        ('<a href="%s">ASPS: Breast Augmentation</a>, <a href="%s/candidates">candidatas</a> y <a href="%s/safety">riesgos</a>' % (_ASPS_AUM, _ASPS_AUM, _ASPS_AUM),
         "Consultadas el 17 de diciembre de 2026."),
    ]),
    "faq": [
        ("¿El aumento de senos me levanta los senos caídos?",
         'No. Según la <a href="%s">ASPS</a>, el aumento no corrige un seno muy caído y a veces hace falta un levantamiento, en la misma cirugía o en '
         'otra. Si lo que te molesta es la caída, se evalúa la <a href="mastopexia.html">mastopexia</a>, con o sin implantes. Lo define tu cirujano '
         'al examinarte.' % _ASPS_AUM),
        ("¿Qué controles necesito si tengo implantes de silicona?",
         'Además de los controles después de la cirugía, la <a href="%s">FDA</a> explica que la resonancia o la ecografía sirven para buscar rupturas, porque la mayoría '
         'de las rupturas no dan síntomas. Cada cuánto, te lo indica tu cirujano.' % _FDA_IMPL_RIESGOS),
        ("¿Quién hace el aumento de senos en noon y dónde?",
         'El Dr. Fernando Ruiz, cirujano plástico. La valoración ($200.000) es con él, en persona, en la Torre Médica El Tesoro 2, en El Poblado (Medellín), '
         'y él mismo te opera en salas de cirugía habilitadas (Q2).'),
    ],
}
# T29c (18-dic-2026): /bichectomia es la dueña de "bichectomía en Medellín". Sin precio: noon no publica cifra de bichectomía (la promo dice
# "Precio según tu caso"); el bloque de precio explica de qué depende y lleva el botón de WhatsApp. Sin ReTHUS (decisión 15-dic).
# Fuentes abiertas el 18-dic-2026 (WebFetch): ASPS Buccal Fat Removal (introducción, candidates, safety, recovery, procedure), artículo ASPS
# "Hollow cheeks" (27-feb-2024) y 2 revisiones sistemáticas en PubMed Central (Med Oral Patol Oral Cir Bucal 2018 y 2021). Ver hechos.md.
_ASPS_BICH = "https://www.plasticsurgery.org/cosmetic-procedures/buccal-fat-removal"
_ASPS_BICH_PIEL = "https://www.plasticsurgery.org/news/articles/hollow-cheeks-a-focus-on-buccal-fat-removal"
_REV_BICH_2021 = "https://pmc.ncbi.nlm.nih.gov/articles/PMC8254881/"
_REV_BICH_2018 = "https://pmc.ncbi.nlm.nih.gov/articles/PMC6051676/"
REFUERZO_FICHA["bichectomia"] = {
    "intro": ("¿Te molestan los cachetes porque los sientes muy llenos? La bichectomía retira parte de la grasa de las bolas de Bichat, por dentro de la boca "
              "y sin cicatriz visible, para afinar las mejillas. Si tu cara ya es delgada, no es para ti. La recuperación es corta: de 3 a 5 días de incapacidad "
              "aproximada, comida blanda al comienzo y el resultado final entre los 3 y los 6 meses. En noon Clinic, en Medellín, te valora y te opera el "
              "Dr. Fernando Ruiz, cirujano plástico, en salas de cirugía habilitadas."),
    # los plegables "Para quién es y para quién no" y "Riesgos que debes conocer" quedan completos dentro de las 2 secciones nuevas
    "quitar_todo": ["Para quién es y para quién no", "Riesgos que debes conocer"],
    "secciones": [
        ("Para quién", "Para quién sí y <em>para quién no</em>", lineas([
            ("Sí: el volumen de tus mejillas te molesta",
             'Es uno de los criterios de la <a href="%s/candidates">ASPS</a>, la Sociedad Estadounidense de Cirujanos Plásticos.' % _ASPS_BICH),
            ("Sí: estás sana, con un peso estable, no fumas y esperas un cambio realista",
             'Son los otros criterios de la <a href="%s/candidates">ASPS</a>.' % _ASPS_BICH),
            ("No: tu cara ya es delgada o angosta",
             'Según la <a href="%s">ASPS</a>, la bichectomía no suele hacerse en caras delgadas y angostas, porque retirar esa grasa puede hacer que la cara '
             'se vea más demacrada con los años.' % _ASPS_BICH),
            ("Con lifting: tu piel ya perdió firmeza",
             'En un <a href="%s">artículo de la ASPS</a>, un cirujano plástico explica que funciona mejor cuando la grasa de Bichat se palpa y la piel tiene '
             'buena elasticidad. En personas mayores o con menos elasticidad hace falta combinarla con un <a href="lifting-facial.html">lifting facial</a>.' % _ASPS_BICH_PIEL),
            ("No: lo haces por otra persona o para parecerte a una imagen ideal",
             'Tiene que ser una decisión tuya. Así lo plantea la <a href="%s/candidates">ASPS</a>.' % _ASPS_BICH),
        ]) + '<p class="pista rev">Equipo médico de noon. Si no tienes claro en cuál de estos casos estás, para eso es la valoración.</p>',
         "", "", "para-quien"),
        ("Conviene saber", "Lo que <em>conviene saber</em>", lineas([
            ("Es una cirugía y tiene riesgos",
             'La <a href="%s/safety">ASPS</a> nombra los riesgos de la anestesia, sangrado, hematoma, acumulación de líquido (seroma), infección, mala '
             'cicatrización, asimetría, lesión de un conducto salival, lesión de ramas del nervio facial con debilidad temporal o permanente de músculos de '
             'la cara, adormecimiento u otros cambios de sensibilidad, dolor persistente, inflamación prolongada, trombosis venosa profunda y complicaciones '
             'del corazón y los pulmones, y un resultado con cambios mínimos que puede requerir otra cirugía. Antes de decidir te los explicamos uno a uno y '
             'firmas un consentimiento informado.' % _ASPS_BICH),
            ("Lo que muestran los estudios",
             'Una <a href="%s">revisión sistemática de 2021</a>, publicada en la revista Medicina Oral, Patología Oral y Cirugía Bucal, reunió 134 bichectomías '
             'y encontró 7 complicaciones. Las más comunes fueron dificultad para abrir la boca (trismo, 3 casos) y parálisis transitoria de una rama del '
             'nervio facial (2 casos). Los autores advierten que la evidencia sobre su eficacia es escasa y de baja calidad.' % _REV_BICH_2021),
            ("Cómo es la recuperación",
             'Los primeros días comes blando o líquido, según te indique tu cirujano: la <a href="%s/recovery">ASPS</a> habla de dieta líquida por varios '
             'días o más. La inflamación baja a lo largo de varias semanas.' % _ASPS_BICH),
        ], numerar=True) + '<p class="pista rev">Equipo médico de noon. Los tiempos exactos te los da tu cirujano según tu caso.</p>',
         "marfil", "", "conviene-saber"),
    ],
    "fuentes": lineas([
        ('<a href="%s">ASPS: Buccal Fat Removal</a>, <a href="%s/candidates">candidatos</a>, <a href="%s/safety">riesgos</a> y <a href="%s/recovery">recuperación</a>'
         % (_ASPS_BICH, _ASPS_BICH, _ASPS_BICH, _ASPS_BICH), "Consultadas el 18 de diciembre de 2026."),
        ('<a href="%s">ASPS: Hollow cheeks: A focus on buccal fat removal</a>' % _ASPS_BICH_PIEL, "Artículo del 27 de febrero de 2024. Consultado el 18 de diciembre de 2026."),
        ('<a href="%s">Traboulsi-Garet B. y otros. Buccal fat pad excision for cheek refinement: A systematic review</a>' % _REV_BICH_2021,
         "Med Oral Patol Oral Cir Bucal, 2021. Consultado el 18 de diciembre de 2026."),
        ('<a href="%s">Moura L. B. y otros. Buccal fat pad removal to improve facial aesthetics: an established technique?</a>' % _REV_BICH_2018,
         "Med Oral Patol Oral Cir Bucal, 2018. Consultado el 18 de diciembre de 2026."),
    ]),
    "faq": [
        ("¿La bichectomía puede dejar la cara hundida con los años?",
         'Depende de tu cara y de cuánto se retire. La <a href="%s">ASPS</a> explica que no suele hacerse en caras delgadas y angostas, porque la cara puede '
         'verse más demacrada con la edad, y una <a href="%s">revisión de 2018</a> advierte que retirar de más puede dar un resultado desfavorable y que el '
         'efecto a largo plazo no está claro. Por eso tu cirujano mira cuánta grasa tienes antes de decidir cuánto retirar, o si conviene operarte.'
         % (_ASPS_BICH, _REV_BICH_2018)),
        ("¿Quién hace la bichectomía en noon y dónde?",
         'El Dr. Fernando Ruiz, cirujano plástico. La valoración ($200.000) es con él, en persona, en la Torre Médica El Tesoro 2, en El Poblado (Medellín), '
         'y él mismo te opera en salas de cirugía habilitadas (Q2), nunca en un consultorio.'),
    ],
}
# T43 (20-dic-2026): /nutricion es la dueña de "nutrición personalizada medellín" (puesto 14,2, unas 60 apariciones en 4 semanas, Colombia).
# Sin precio: noon no publica cifra de nutrición. Fuente nueva (abierta el 20-dic-2026): NIMH, trastornos de la conducta alimentaria
# (ver _agencia-seo/hechos.md, bloque "Nutrición"). Lo demás remite a los bloques de «Todo sobre» que ya tienen sus fuentes.
_NIMH_TCA = "https://www.nimh.nih.gov/health/topics/eating-disorders"
_PRECIO_NUT = ('Cada plan cuesta distinto, porque cambia cuántas consultas necesitas y cada cuánto son los controles. '
               'Pregúntalo por WhatsApp y te decimos el valor antes de agendar.')
REFUERZO_FICHA["nutricion"] = {
    "intro": ("¿Quieres comer mejor sin dietas de moda, prepararte para una cirugía o mantener tu peso después de operarte? Con la nutrición personalizada "
              "de noon, la Dra. Valeria Enciso, médica estética, arma contigo en Medellín un plan de comidas que encaje con tu objetivo, tu salud y tus horarios."),
    "secciones": [
        ("Para quién", "Para quién sí y <em>para quién no</em>", lineas([
            ("Sí: quieres cambiar tus hábitos de comida y sostenerlos",
             'El plan sale de lo que comes hoy y de tus horarios, para que lo puedas seguir entre semana, con el almuerzo del trabajo, y también el fin de semana.'),
            ("Sí: te vas a operar o ya te operaste",
             'Si tienes una cirugía programada o te operaste hace poco, el objetivo del plan se fija alrededor de ella. Más abajo, en «Nutrición antes y '
             'después de una cirugía», está lo que dice la ASPS sobre comer bien y recuperarte.'),
            ("No es para ti si buscas bajar muchos kilos en pocas semanas",
             'Aquí el objetivo no es una cifra para una fecha, sino hábitos que puedas sostener. Si alguien te promete muchos kilos en pocas semanas, lee '
             'antes «Atajos que conviene evitar», más abajo.'),
            ("Busca apoyo especializado si la comida o el peso te angustian",
             'Si comer, dejar de comer o el miedo a subir de peso te ocupan buena parte del día, cuéntalo. El <a href="%s">Instituto Nacional de Salud Mental '
             'de EE. UU. (NIMH)</a> explica que los trastornos de la conducta alimentaria son enfermedades serias que se pueden tratar con éxito, y que detectarlos '
             'y tratarlos a tiempo es importante para recuperarse por completo. En ese caso un plan de alimentación solo no basta.' % _NIMH_TCA),
        ]) + '<p class="pista rev">Texto del equipo médico de noon.</p>', "", "", "para-quien"),
        ("Precio", "¿Cuánto cuesta la nutrición personalizada?",
         '<p class="sub rev">%s</p><div class="botones izq rev"><a class="boton lleno" href="%s" target="_blank" rel="noopener">Pedir el valor por WhatsApp</a>'
         '<a class="boton" href="formas-de-pago.html">Cómo se paga</a></div>' % (
             _PRECIO_NUT, "https://wa.me/" + WHATSAPP + "?text=" + quote(MENSAJE_WA_VALOR % "la nutrición personalizada")), "marfil", "", "precio"),
    ],
    "faq": [
        ("¿Cuánto cuesta la nutrición personalizada en Medellín?",
         'No hay una tarifa única para todos: cambia con el número de consultas y controles. El valor te lo damos por WhatsApp antes de que agendes, y en '
         '<a href="formas-de-pago.html">formas de pago</a> ves cómo se paga.'),
    ],
}
# T29d (21-dic-2026): /mentoplastia es la dueña de "mentoplastia en Medellín" (Search Console, Colombia, 23-nov a 20-dic: puesto 28 en /mentoplastia,
# 63 en /rinoplastia-y-mentoplastia; "mentoplastia medellin" caía en /menton-y-mandibula-con-acido-hialuronico, que no es cirugía).
# Sin precio de mentoplastia: noon no publica cifra (promos/mentoplastia dice «Precio según tu caso»); solo la valoración de $200.000. Sin ReTHUS (decisión 15-dic).
# Fuentes abiertas el 21-dic-2026 (WebFetch): ASPS Chin Surgery (introducción, candidates, safety, recovery, procedure), blog ASPS del Dr. Chidyllo
# (8-dic-2017), artículo ASPS de papada (2-sep-2025) y FDA Dermal Fillers (vigente 07/06/2023). Ver _agencia-seo/hechos.md, bloque "Mentoplastia en Medellín".
_ASPS_MENT = "https://www.plasticsurgery.org/cosmetic-procedures/chin-surgery"
_ASPS_MENT_BLOG = "https://www.plasticsurgery.org/news/blog/plastic-surgery-options-for-patients-with-a-small-or-recessed-chin"
_ASPS_PAPADA = "https://www.plasticsurgery.org/news/articles/double-chin-liposuction-the-key-to-a-chiseled-jawline"
_FDA_RELLENO = "https://www.fda.gov/medical-devices/aesthetic-cosmetic-devices/dermal-fillers-soft-tissue-fillers"
_TABLA_MENT = ('<div class="tabla-caja rev"><table><thead><tr><th>Opción</th><th>Qué hace</th><th>Cómo se hace</th><th>Incapacidad aprox.</th><th>Ten en cuenta</th></tr></thead><tbody>'
               '<tr><td>Mentoplastia con implante</td><td>Le da más proyección al mentón</td>'
               '<td>Cirugía. Un implante de silicona con forma se coloca sobre el hueso del mentón (<a href="%s">ASPS</a>), por una incisión dentro de la boca o bajo el mentón (<a href="%s/procedure">ASPS</a>)</td>'
               '<td>7 a 10 días</td>'
               '<td>Tiene riesgos propios del implante: que se desplace o que se forme tejido cicatricial grueso a su alrededor (<a href="%s/safety">ASPS</a>)</td></tr>'
               '<tr><td>Mentoplastia ósea (genioplastia)</td><td>Lleva el mentón hacia adelante, o lo reduce si sobresale de más</td>'
               '<td>Cirugía sobre tu propio hueso, sin implante (<a href="%s">ASPS</a>). Para llevarlo adelante, el hueso se corta desde dentro de la boca y se desliza (<a href="%s">blog de la ASPS</a>)</td>'
               '<td>7 a 10 días</td>'
               '<td>Es el camino para reducir un mentón. Frente al implante, la cirugía y el posoperatorio son más grandes, y puede quedar adormecimiento del labio, por lo general temporal (<a href="%s">blog de la ASPS</a>)</td></tr>'
               '<tr><td><a href="menton-y-mandibula-con-acido-hialuronico.html">Relleno con ácido hialurónico</a></td><td>Da algo de proyección sin cirugía. No reduce el mentón</td>'
               '<td>Sin cirugía: inyecciones, con la médica estética</td>'
               '<td>Puede quedar inflamación leve de 2 a 5 días</td>'
               '<td>El efecto es temporal: según la <a href="%s">FDA</a>, algunos rellenos el cuerpo los absorbe con el tiempo, y la <a href="%s">ASPS</a> dice que dura menos. El riesgo que más preocupa es inyectarlo sin querer dentro de un vaso sanguíneo (<a href="%s">FDA</a>)</td></tr>'
               '</tbody></table></div>') % (_ASPS_MENT, _ASPS_MENT, _ASPS_MENT, _ASPS_MENT, _ASPS_MENT_BLOG, _ASPS_MENT_BLOG, _FDA_RELLENO, _ASPS_MENT, _FDA_RELLENO)
REFUERZO_FICHA["mentoplastia"] = {
    "intro": ("¿Sientes que tu mentón se ve corto o que a tu perfil le falta proyección? La mentoplastia es la cirugía del mentón: le da proyección con un "
              "implante sobre el hueso, o mueve hacia adelante o reduce tu propio hueso. En noon Clinic te valora y te opera el Dr. Fernando Ruiz, "
              "cirujano plástico, en salas de cirugía habilitadas. Todo empieza con una valoración presencial en Medellín."),
    # "¿Implante o remodelar el hueso?" queda en la tabla nueva y "Riesgos que debes conocer" completo en "Riesgos, recuperación y tu decisión"
    "quitar_todo": ["¿Implante o remodelar el hueso?", "Riesgos que debes conocer"],
    "secciones": [
        ("Para quién", "Para quién sí y <em>para quién no</em>", lineas([
            ("Sí: te molesta tu mentón, o lo sientes corto o con poca proyección",
             'Y además estás sana o sano, con un peso estable, no fumas y esperas un cambio realista. Son los criterios de la <a href="%s/candidates">ASPS</a>, '
             'la Sociedad Estadounidense de Cirujanos Plásticos.' % _ASPS_MENT),
            ("A veces, junto con la nariz",
             'Si te vas a operar la nariz, tu cirujano puede recomendarte también el mentón: su tamaño puede hacer ver la nariz más grande o más pequeña '
             '(<a href="%s">ASPS</a>). Lo explicamos en <a href="rinoplastia-y-mentoplastia.html">rinoplastia y mentoplastia</a>.' % _ASPS_MENT),
            ("Otra cirugía: lo que más se nota es grasa en la papada",
             'La mentoplastia no retira grasa. Para eso está la <a href="lipopapada.html">lipopapada</a>. Un <a href="%s">artículo de la ASPS</a> cuenta que '
             'algunos cirujanos la hacen junto con el aumento de mentón.' % _ASPS_PAPADA),
            ("No: lo haces por otra persona o para parecerte a una imagen ideal",
             'Tiene que ser una decisión tuya. Así lo plantea la <a href="%s/candidates">ASPS</a>.' % _ASPS_MENT),
        ]) + '<p class="pista rev">Equipo médico de noon. Si no tienes claro en cuál de estos casos estás, para eso es la valoración.</p>',
         "", "", "para-quien"),
        ("Compara", "¿Implante, hueso <em>o relleno</em>?", _TABLA_MENT
         + '<p class="pista rev">Equipo médico de noon. Los tiempos de incapacidad son aproximados. Qué camino te sirve a ti lo decide tu cirujano en la valoración.</p>',
         "", "Hay tres caminos para cambiar el mentón: dos con cirugía y uno con inyecciones.", "compara"),
        ("Antes de operarte", "Riesgos, recuperación <em>y tu decisión</em>", lineas([
            ("Es una cirugía y tiene riesgos",
             'La <a href="%s/safety">ASPS</a> nombra estos riesgos. Generales: los de la anestesia, sangrado, hematoma, infección, trombosis venosa profunda y '
             'complicaciones del corazón y los pulmones. Del implante: que se desplace o que se forme tejido cicatricial grueso a su alrededor (contractura capsular). '
             'En la piel y los tejidos: acumulación de líquido (seroma), quistes de grasa, muerte de tejido graso (necrosis grasa), bultos, pérdida de piel, cambio '
             'de color de la piel o inflamación prolongada, y adormecimiento u otros cambios de sensibilidad. En la cicatriz: mala cicatrización y cicatrices '
             'desfavorables. Y además: asimetría, dolor persistente, un resultado que no queda como se esperaba y la posibilidad de otra cirugía. Antes de decidir '
             'te los explicamos uno a uno y firmas un consentimiento informado.' % _ASPS_MENT),
            ("Cómo es la recuperación",
             'Según la <a href="%s/recovery">ASPS</a>, puede que salgas con gasas o vendajes, o sin ellos, y después uses un vendaje elástico o una prenda de '
             'compresión. La cicatrización sigue por varias semanas mientras baja la inflamación. En noon, como guía, la incapacidad es de 7 a 10 días. Los cuidados '
             'día a día están más abajo, en «Cuidados después de la cirugía».' % _ASPS_MENT),
            ("Pon en la balanza el cambio y los riesgos",
             'Es una decisión muy personal: piensa si el cambio cumple lo que buscas y si sus riesgos te parecen aceptables (<a href="%s/safety">ASPS</a>).' % _ASPS_MENT),
        ], numerar=True) + '<p class="pista rev">Equipo médico de noon. Los tiempos exactos te los da tu cirujano según tu caso.</p>',
         "marfil", "", "conviene-saber"),
    ],
    "fuentes": lineas([
        ('<a href="%s">ASPS: Chin Surgery</a>, <a href="%s/candidates">candidatos</a>, <a href="%s/safety">riesgos</a>, <a href="%s/procedure">procedimiento</a> '
         'y <a href="%s/recovery">recuperación</a>' % (_ASPS_MENT, _ASPS_MENT, _ASPS_MENT, _ASPS_MENT, _ASPS_MENT), "Consultadas el 21 de diciembre de 2026."),
        ('<a href="%s">ASPS: Plastic surgery options for patients with a small or recessed chin</a>' % _ASPS_MENT_BLOG,
         "Blog del Dr. Stephen Chidyllo, 8 de diciembre de 2017. Consultado el 21 de diciembre de 2026."),
        ('<a href="%s">ASPS: Double chin liposuction: The key to a chiseled jawline</a>' % _ASPS_PAPADA,
         "Artículo del 2 de septiembre de 2025. Consultado el 21 de diciembre de 2026."),
        ('<a href="%s">FDA: Dermal Fillers (Soft Tissue Fillers)</a>' % _FDA_RELLENO, "Consultada el 21 de diciembre de 2026."),
    ]),
    "faq": [
        ("¿Se puede reducir un mentón que sobresale?",
         'Sí. Según la <a href="%s">ASPS</a>, cuando el mentón sobresale de más se puede retirar parte del hueso para reducirlo. Eso no se logra con un '
         'implante ni con un relleno, que suman volumen. En la valoración tu cirujano te dice si es tu caso.' % _ASPS_MENT),
        ("¿Cuánto cuesta una mentoplastia en Medellín?",
         'Depende de tu caso: si se hace con implante o trabajando el hueso, si se combina con otra cirugía como la rinoplastia o la lipopapada, la anestesia '
         'y el tiempo de quirófano. No hay un precio fijo publicado: después de la valoración presencial en Medellín recibes tu presupuesto por escrito, con '
         'todo lo que incluye. Te explicamos de qué depende en '
         '<a href="de-que-depende-el-precio-de-una-cirugia-plastica-en-colombia.html">precio de la cirugía plástica en Colombia</a>.'),
        ("¿Quién hace la mentoplastia en noon y dónde?",
         'El Dr. Fernando Ruiz, cirujano plástico de noon. La valoración ($200.000) es con él, en persona, en la Torre Médica El Tesoro 2, en El Poblado (Medellín), '
         'y él mismo te opera en salas de cirugía habilitadas (Q2), nunca en un consultorio.'),
    ],
}
# T29e (22-dic-2026): /braquioplastia es la dueña de "braquioplastia en Medellín" (Search Console, Colombia, 23-nov a 20-dic: "braquioplastia medellin"
# puesto 29,5 con 21 apariciones, "braquioplastia en medellin" 32,6, "braquioplastia rionegro" 42,3; todas en /braquioplastia).
# Sin precio de braquioplastia: noon no publica cifra (promos/braquioplastia dice «Precio según tu caso»); solo la valoración de $200.000. Sin ReTHUS (decisión 15-dic).
# Fuentes abiertas el 22-dic-2026 (WebFetch): ASPS Arm Lift (introducción, candidates, safety, procedure, recovery, preparation), artículo ASPS "Sleeveless season"
# (14-jul-2026), ASPS Body Contouring procedure, ASPS Liposuction procedure y la revisión de Sisti y otros (Acta Biomed 2017, PMC). Ver _agencia-seo/hechos.md,
# bloque "Braquioplastia en Medellín".
_ASPS_BRAQ = "https://www.plasticsurgery.org/cosmetic-procedures/arm-lift"
_ASPS_BRAQ_LIPO = "https://www.plasticsurgery.org/news/articles/sleeveless-season-arm-lift-vs-liposuction-for-the-upper-arms"
_ASPS_CONTORNO = "https://www.plasticsurgery.org/cosmetic-procedures/body-contouring/procedure"
_REV_BRAQ = "https://pmc.ncbi.nlm.nih.gov/articles/PMC6166161/"
_TABLA_BRAQ = ('<div class="tabla-caja rev"><table><thead><tr><th>Opción</th><th>Qué hace</th><th>Cicatriz</th><th>Para quién</th><th>Incapacidad aprox.</th></tr></thead><tbody>'
               '<tr><td><a href="liposuccion.html">Liposucción de brazos</a></td><td>Saca grasa. No retira la piel que sobra</td>'
               '<td>Incisiones pequeñas y poco visibles (<a href="%s">ASPS</a>)</td>'
               '<td>Sobra poca piel y es de buena calidad (<a href="%s">ASPS</a>)</td>'
               '<td>2 a 3 semanas (guía de la ficha de liposucción)</td></tr>'
               '<tr><td>Mini braquioplastia</td><td>Retira un poco de piel de la parte alta del brazo</td>'
               '<td>Limitada a la zona de la axila (<a href="%s">ASPS</a>)</td>'
               '<td>Sobra muy poca piel y solo en la parte alta del brazo. Es una indicación estrecha: la mayoría de las personas no son candidatas ideales (<a href="%s">ASPS</a>)</td>'
               '<td>Te la da tu cirujano según tu caso</td></tr>'
               '<tr><td>Braquioplastia</td><td>Retira la piel que cuelga, reafirma el tejido que da forma al brazo y reduce la grasa de la zona (<a href="%s">ASPS</a>)</td>'
               '<td>En la cara interna o en la parte de atrás del brazo; puede ir de la axila hasta justo encima del codo, o ser más corta (<a href="%s/procedure">ASPS</a>)</td>'
               '<td>Flacidez importante en la parte alta del brazo, con un peso relativamente estable (<a href="%s/candidates">ASPS</a>)</td>'
               '<td>Unas 2 semanas</td></tr>'
               '<tr><td><a href="cirugia-post-bariatrica.html">Cirugía tras gran pérdida de peso</a></td><td>Retira la piel que sobra en varias zonas; los brazos pueden ser una de ellas</td>'
               '<td>En los brazos, una incisión que parte de la axila (<a href="%s">ASPS</a>), más las de cada zona que se trate</td>'
               '<td>Bajaste mucho de peso y sobra piel en más de una zona. Suele hacerse por etapas (<a href="%s">ASPS</a>)</td>'
               '<td>3 a 4 semanas (guía de esa ficha)</td></tr>'
               '</tbody></table></div>') % ("https://www.plasticsurgery.org/cosmetic-procedures/liposuction/procedure", _ASPS_BRAQ_LIPO, _ASPS_BRAQ_LIPO, _ASPS_BRAQ_LIPO,
                                            _ASPS_BRAQ, _ASPS_BRAQ, _ASPS_BRAQ, _ASPS_CONTORNO, _ASPS_CONTORNO)
REFUERZO_FICHA["braquioplastia"] = {
    "intro": ("¿Te cuelga piel en la parte de atrás de los brazos y no se va con ejercicio? La braquioplastia, o lifting de brazos, es la cirugía que "
              "retira esa piel y la grasa sobrante entre la axila y el codo, a cambio de una cicatriz en el brazo. En noon Clinic te valora y te opera el "
              "Dr. Fernando Ruiz, cirujano plástico, en salas de cirugía habilitadas. Todo empieza con una valoración presencial en Medellín."),
    # los plegables "Para quién es y cuándo todavía no" y "Riesgos que debes conocer" quedan completos dentro de las 2 secciones nuevas
    "quitar_todo": ["Para quién es y cuándo todavía no", "Riesgos que debes conocer"],
    "secciones": [
        ("Para quién", "Para quién sí y <em>para quién no</em>", lineas([
            ("Sí: te cuelga piel en la parte alta del brazo",
             'Y además tu peso está relativamente estable, sin sobrepeso importante, estás sana o sano, no fumas y esperas un cambio realista. Son los criterios '
             'de la <a href="%s/candidates">ASPS</a>, la Sociedad Estadounidense de Cirujanos Plásticos.' % _ASPS_BRAQ),
            ("Otra cirugía: es sobre todo grasa y tu piel es firme",
             'Si sobra poca piel y es de buena calidad, con <a href="liposuccion.html">liposucción</a> suele bastar (<a href="%s">artículo de la ASPS</a>). '
             'En la tabla de abajo ves la diferencia.' % _ASPS_BRAQ_LIPO),
            ("Por etapas: bajaste mucho de peso y sobra piel en varias zonas",
             'Los brazos pueden ser parte de un plan de <a href="cirugia-post-bariatrica.html">cirugía tras gran pérdida de peso</a>, que según la '
             '<a href="%s">ASPS</a> suele hacerse por etapas. En ese mismo <a href="%s">artículo de la ASPS</a>, un cirujano advierte que tras una gran pérdida '
             'de peso la lipo muchas veces no funciona.' % (_ASPS_CONTORNO, _ASPS_BRAQ_LIPO)),
            ("Todavía no: sigues bajando de peso",
             'Por ejemplo, después de una manga gástrica o un bypass. Primero se estabiliza el peso, como pide la <a href="%s/candidates">ASPS</a>; si lo '
             'necesitas, con un <a href="manejo-medico-del-peso.html">plan médico</a>.' % _ASPS_BRAQ),
            ("Todavía no: fumas, tu salud no está en orden o no te has preparado para la recuperación",
             'Fumar o tener una condición que dificulte la cicatrización te deja por fuera de los candidatos de la <a href="%s/candidates">ASPS</a>. Y si no estás '
             'sana o todavía no tienes lista tu recuperación, lo prudente es aplazar la cirugía (<a href="%s">artículo de la ASPS</a>).' % (_ASPS_BRAQ, _ASPS_BRAQ_LIPO)),
        ]) + '<p class="pista rev">Equipo médico de noon. Si no tienes claro en cuál de estos casos estás, para eso es la valoración.</p>',
         "", "", "para-quien"),
        ("Compara", "¿Lipo de brazos, mini braquioplastia <em>o braquioplastia</em>?", _TABLA_BRAQ
         + '<p class="pista rev">Equipo médico de noon. Los tiempos de incapacidad son de guía, tomados de cada ficha. Qué camino te sirve a ti lo decide tu cirujano en la valoración.</p>',
         "", "Cuánta piel te sobra y qué tan firme está: con eso se escoge entre estas cuatro.", "compara"),
        ("Antes de operarte", "Riesgos, recuperación <em>y tu decisión</em>", lineas([
            ("Es una cirugía y tiene riesgos",
             'Según la <a href="%s/safety">ASPS</a>, pueden presentarse: los de la anestesia, sangrado, daño a estructuras profundas como nervios, vasos sanguíneos y músculos, '
             'muerte de parte de la grasa bajo la piel (necrosis grasa), acumulación de líquido (seroma), infección, adormecimiento u otros cambios de '
             'sensibilidad, dolor que puede persistir, mala cicatrización de la herida, la posible necesidad de otra cirugía, puntos que no se reabsorben y '
             'salen solos por la piel con irritación, secreción y enrojecimiento, y cicatrices poco estéticas. Antes de decidir te los explicamos uno a uno y '
             'firmas un consentimiento informado.' % _ASPS_BRAQ),
            ("Lo que muestran los estudios",
             'Una <a href="%s">revisión de la literatura</a> publicada en 2017 en la revista Acta Biomedica reunió 1.065 pacientes operados de braquioplastia: '
             '308 (28,9 %%) tuvieron alguna complicación. Las más frecuentes fueron la cicatriz gruesa (hipertrófica), el seroma y el hematoma. Hubo daño de '
             'nervio en 16 (1,5 %%), y la cirugía de revisión fue de 0 a 21 %% según el estudio. Los autores concluyen que las complicaciones menores son '
             'frecuentes, sea cual sea la técnica.' % _REV_BRAQ),
            ("Cómo es la recuperación",
             'Según la <a href="%s/recovery">ASPS</a>, te dan indicaciones para cuidar la herida y los drenes si los hay, qué medicamentos tomar, qué señales '
             'vigilar y cuándo es tu control. Los tiempos de incapacidad y de vuelta al ejercicio están en el paso a paso de aquí abajo, y los vendajes y el '
             'dren, en «Cómo prepararte y qué esperar después».' % _ASPS_BRAQ),
            ("Pon en la balanza el cambio y los riesgos",
             'La decisión es tuya: piensa si el cambio que buscas, con la cicatriz que siempre queda en el brazo, compensa los riesgos y las posibles '
             'complicaciones (<a href="%s/safety">ASPS</a>).' % _ASPS_BRAQ),
        ], numerar=True) + '<p class="pista rev">Equipo médico de noon. Los tiempos exactos te los da tu cirujano según tu caso.</p>',
         "marfil", "", "conviene-saber"),
    ],
    "fuentes": lineas([
        ('<a href="%s">ASPS: Arm Lift</a>, <a href="%s/candidates">candidatos</a>, <a href="%s/procedure">procedimiento</a>, <a href="%s/safety">riesgos</a>, '
         '<a href="%s/preparation">preparación</a> y <a href="%s/recovery">recuperación</a>' % ((_ASPS_BRAQ,) * 6), "Consultadas el 22 de diciembre de 2026."),
        ('<a href="%s">ASPS: Sleeveless season: Arm lift vs liposuction for the upper arms</a>' % _ASPS_BRAQ_LIPO,
         "Artículo del 14 de julio de 2026. Consultado el 22 de diciembre de 2026."),
        ('<a href="%s">ASPS: Body Contouring, procedimiento</a> y <a href="https://www.plasticsurgery.org/cosmetic-procedures/liposuction/procedure">'
         'ASPS: Liposuction, procedimiento</a>' % _ASPS_CONTORNO, "Consultadas el 22 de diciembre de 2026."),
        ('<a href="%s">Sisti A. y otros. Complications associated with brachioplasty: a literature review</a>' % _REV_BRAQ,
         "Acta Biomed, 2017. Consultado el 22 de diciembre de 2026."),
    ]),
    "faq": [
        ("¿Quién hace la braquioplastia en noon y dónde?",
         'El Dr. Fernando Ruiz, cirujano plástico de noon: te valora en persona en la Torre Médica El Tesoro 2, en El Poblado (Medellín), y él mismo '
         'te opera. La valoración cuesta $200.000.'),
        ("Vivo en Rionegro o en el Oriente antioqueño, ¿dónde me atienden?",
         'En Medellín: la valoración y los controles son en la Torre Médica El Tesoro 2, en El Poblado. Desde Rionegro, cuadra con tiempo quién te lleva y '
         'te recoge el día de la cirugía y quién se queda contigo al menos la primera noche, como pide la <a href="%s/preparation">ASPS</a>. Si te queda mejor '
         'organizar todo en pocos viajes, lo explicamos en <a href="otra-ciudad.html">operarte en Medellín si vienes de otra ciudad</a>.' % _ASPS_BRAQ),
        ("¿Qué le pregunto al cirujano sobre mi recuperación?",
         'La <a href="%s/recovery">ASPS</a> sugiere preguntar a dónde te llevan al terminar la cirugía, qué medicamentos te dan, si tendrás vendajes y cuándo '
         'te los quitan, si hay que retirar puntos y cuándo, cuándo puedes volver a tu actividad y al ejercicio, y cuándo son tus controles. En la '
         'valoración te respondemos cada una.' % _ASPS_BRAQ),
    ],
}
# T29f (23-dic-2026): /labioplastia es la dueña de "labioplastia en Medellín" (Search Console, Colombia, 23-nov a 21-dic: "labioplastia medellin" puesto 31,9
# con 21 apariciones, "ninfoplastia precio medellin" 26,8, "cirugia intima femenina medellin" 46,6, "labiaplasty medellin" 56; todas en /labioplastia).
# Sin precio de labioplastia: noon no publica cifra (promos/labioplastia dice «Precio según tu caso»; la promo es noindex); solo la valoración de $200.000.
# Sin ReTHUS (decisión 15-dic). ACOG no se usó: su página respondió 402 y no se pudo leer; su postura sobre menores se cita solo a través de la revisión de PMC.
# Fuentes abiertas el 23-dic-2026 (WebFetch): ASPS Labiaplasty, Clitoral Hood Reduction, Labia Majoraplasty, Vaginoplasty y Mommy Makeover; NHS Labiaplasty;
# Kalampalikis y Michala (Int J Impot Res 2021, PMC); Géczi y otros (Aesthet Surg J 2024, PMC); Declaración de Cartagena (Cureus 2026, PMC).
# Ver _agencia-seo/hechos.md, bloque "Labioplastia en Medellín".
_ASPS_GEN = "https://www.plasticsurgery.org/cosmetic-procedures/aesthetic-genital-plastic-surgery"
_ASPS_LABP = _ASPS_GEN + "/labiaplasty"
_NHS_LABP = "https://www.nhs.uk/tests-and-treatments/cosmetic-procedures/cosmetic-surgery/labiaplasty/"
_REV_MENORES = "https://pmc.ncbi.nlm.nih.gov/articles/PMC8522251/"
_META_LABP = "https://pmc.ncbi.nlm.nih.gov/articles/PMC11474617/"
_CARTAGENA = "https://pmc.ncbi.nlm.nih.gov/articles/PMC13880145/"
_TABLA_LABP = ('<div class="tabla-caja rev"><table><thead><tr><th>Lo que te molesta</th><th>Cómo se llama</th><th>Qué hace</th><th>Ten en cuenta</th></tr></thead><tbody>'
               '<tr><td>Los labios menores, los pliegues internos: se jalan, se tuercen, rozan o se irritan</td><td>Labioplastia (también la buscan como ninfoplastia)</td>'
               '<td>Reduce el largo de los labios menores. Es la cirugía estética genital que más se hace (<a href="%s">ASPS</a>)</td>'
               '<td>Se hace en recorte o en cuña (<a href="%s">ASPS</a>); cuál te sirve lo define tu cirujano al examinarte</td></tr>'
               '<tr><td>Pliegues que sobran en el capuchón del clítoris</td><td>Reducción del capuchón del clítoris</td>'
               '<td>Reduce esos pliegues. Casi siempre se hace junto con la labioplastia (<a href="%s/clitoral-hood-reduction">ASPS</a>)</td>'
               '<td>Suma riesgos propios: daño de nervios y retirar de menos o de más (<a href="%s/clitoral-hood-reduction">ASPS</a>)</td></tr>'
               '<tr><td>Los labios mayores, los externos, con vello</td><td>Labioplastia de labios mayores</td>'
               '<td>Reduce el tamaño de los labios mayores (<a href="%s/labia-majoraplasty">ASPS</a>)</td>'
               '<td>Es otro procedimiento: la labioplastia de labios menores no los cambia</td></tr>'
               '<tr><td>Sientes la vagina más amplia después de los partos</td><td>Vaginoplastia</td>'
               '<td>Busca estrechar la vagina (<a href="%s/vaginoplasty">ASPS</a>)</td>'
               '<td>La labioplastia no corrige esto</td></tr>'
               '<tr><td>Además, cambios en senos y abdomen después de la maternidad</td><td><a href="mommy-makeover.html">Mommy makeover</a></td>'
               '<td>Combina cirugías de senos y abdomen; puede incluir la labioplastia (<a href="https://www.plasticsurgery.org/cosmetic-procedures/mommy-makeover">ASPS</a>)</td>'
               '<td>Todo en una misma cirugía solo si tu salud lo permite; si no, por etapas</td></tr>'
               '</tbody></table></div>') % (_ASPS_LABP, _ASPS_LABP, _ASPS_GEN, _ASPS_GEN, _ASPS_GEN, _ASPS_GEN)
REFUERZO_FICHA["labioplastia"] = {
    "intro": ("¿Te duelen los labios menores cuando se tuercen o se jalan, se te irritan o te incomoda cómo se ven? La labioplastia, también llamada "
              "ninfoplastia, es la cirugía íntima que reduce su tamaño. En noon Clinic te valora y te opera el Dr. Fernando Ruiz, cirujano plástico, "
              "siempre en salas de cirugía habilitadas. El primer paso es una valoración con él, en persona, en Medellín."),
    # "Cuándo conviene otra opción" queda en la tabla nueva (con el enlace a mommy makeover) y "Riesgos que debes conocer" completo en la sección de riesgos
    "quitar_todo": ["Cuándo conviene otra opción", "Riesgos que debes conocer"],
    "secciones": [
        ("Para quién", "Para quién sí y <em>para quién no</em>", lineas([
            ("Sí: te molestan los labios menores en tu día a día",
             'Dolor al montar en bicicleta o en las relaciones, picazón, irritación o incomodidad con cómo se ven: son las razones que nombra la '
             '<a href="%s">ASPS</a>, la Sociedad Estadounidense de Cirujanos Plásticos.' % _ASPS_LABP),
            ("Primero: descartar otra causa",
             'Si lo que sientes es molestia, puede venir de una condición que tiene tratamiento. Por eso el servicio de salud del Reino Unido '
             '(<a href="%s">NHS</a>) aconseja consultarlo antes con tu médico.' % _NHS_LABP),
            ("Que los labios menores se noten es normal",
             'Según el <a href="%s">NHS</a>, es completamente normal tener pliegues visibles alrededor de la entrada de la vagina, y la mayoría de las veces '
             'no causan problemas. La forma y el tamaño varían mucho de una mujer a otra (<a href="%s">revisión de 2021</a>).' % (_NHS_LABP, _REV_MENORES)),
            ("No: si eres menor de edad",
             'El <a href="%s">NHS</a> indica que no debe hacerse antes de los 18 años, porque los labios siguen desarrollándose después de la pubertad, hasta '
             'el inicio de la adultez. Una <a href="%s">revisión publicada en 2021</a> recomienda con fuerza esperar a la edad adulta.' % (_NHS_LABP, _REV_MENORES)),
            ("No: si lo haces por presión de otra persona",
             'Tiene que ser una decisión tuya. La <a href="%s">Declaración de Cartagena sobre labioplastia</a> (2026) la firmaron la Asociación Colombiana de '
             'Ginecología Estética, Funcional y Regenerativa y grupos de la Sociedad Española de Menopausia. Nombra la presión de la pareja, de las redes '
             'sociales o de los propios médicos, y pide hablarlo en privado.' % _CARTAGENA),
            ("Con calma: si esperas que la cirugía cambie cómo te ves a ti misma",
             'El <a href="%s">NHS</a> advierte que no hay garantía de lograr el resultado que esperas y que tal vez no cambie cómo te sientes con tu cuerpo; '
             'a veces sugiere hablar antes con un psicólogo.' % _NHS_LABP),
        ]) + '<p class="pista rev">Equipo médico de noon. Si no tienes claro en cuál de estos casos estás, para eso es la valoración.</p>',
         "", "", "para-quien"),
        ("Compara", "¿Labioplastia u <em>otra cirugía íntima</em>?", _TABLA_LABP
         + '<p class="pista rev">Equipo médico de noon. Son los procedimientos que describe la ASPS. Cuál te conviene te lo dice tu cirujano cuando te examine.</p>',
         "", "«Cirugía íntima» agrupa varias cirugías distintas. Aquí la diferencia, según la zona que te molesta.", "compara"),
        ("Antes de operarte", "Riesgos, recuperación <em>y tu decisión</em>", lineas([
            ("Es una cirugía y tiene riesgos",
             'La <a href="%s">ASPS</a> nombra los de casi toda cirugía, como sangrado, hematoma e infección. La complicación más común es retirar más tejido de '
             'la cuenta, que puede dejar resequedad crónica, cicatrices en la entrada de la vagina o cerca de ella y dolor en las relaciones. Los problemas de '
             'cicatrización son más probables con la técnica en cuña, sobre todo si estás expuesta a sustancias que estrechan los vasos sanguíneos. El '
             '<a href="%s">NHS</a> añade la cicatriz y la disminución de la sensibilidad genital. Y, como en toda operación, hay un riesgo pequeño de '
             'coágulos en una vena y de reacción alérgica a la anestesia.' % (_ASPS_LABP, _NHS_LABP)),
            ("Lo que muestran los estudios",
             'Una <a href="%s">revisión con metaanálisis</a> publicada en 2024 en la revista Aesthetic Surgery Journal reunió estudios con 3.954 pacientes. En '
             'el cálculo conjunto, las complicaciones sumaron 8,9 %%: la herida se abrió (dehiscencia) en 5,9 %%, hubo hematoma en 3,3 %%, infección en 3,0 %% y '
             'sangrado en 2,2 %%. Con la técnica en cuña, la dehiscencia llegó a 8,4 %%. Los autores advierten que los datos todavía son escasos y muy '
             'distintos entre estudios.' % _META_LABP),
            ("Cómo es la recuperación",
             'La incapacidad aproximada es de 7 a 10 días; la primera semana es la de más inflamación. Las relaciones y el ejercicio se retoman cuando tu cirujano lo autoriza en el control; la '
             '<a href="%s">ASPS</a> habla de 4 a 6 semanas para las relaciones y el <a href="%s">NHS</a>, de al menos 4 semanas sin relaciones y 4 a 6 '
             'sin actividad física.' % (_ASPS_LABP, _NHS_LABP)),
            ("Piénsalo con tiempo",
             'Para el <a href="%s">NHS</a> es una decisión grande. Antes de que decidas, te explicamos los riesgos uno por uno, incluido lo que no se puede '
             'saber de antemano, como pide la <a href="%s">Declaración de Cartagena</a>. Después firmas un consentimiento informado.' % (_NHS_LABP, _CARTAGENA)),
        ], numerar=True) + '<p class="pista rev">Equipo médico de noon. Si algo de esto te genera dudas, anótalo y pregúntalo en la valoración.</p>',
         "marfil", "", "conviene-saber"),
    ],
    "fuentes": lineas([
        ('<a href="%s">ASPS: Labiaplasty</a>, <a href="%s/clitoral-hood-reduction">reducción del capuchón del clítoris</a>, '
         '<a href="%s/labia-majoraplasty">labios mayores</a>, <a href="%s/vaginoplasty">vaginoplastia</a> y '
         '<a href="https://www.plasticsurgery.org/cosmetic-procedures/mommy-makeover">mommy makeover</a>' % (_ASPS_LABP, _ASPS_GEN, _ASPS_GEN, _ASPS_GEN),
         "Consultadas el 23 de diciembre de 2026."),
        ('<a href="%s">NHS: Labiaplasty (vulval surgery)</a>' % _NHS_LABP, "Servicio Nacional de Salud del Reino Unido. Consultada el 23 de diciembre de 2026."),
        ('<a href="%s">Kalampalikis A., Michala L. Cosmetic labiaplasty on minors: a review of current trends and evidence</a>' % _REV_MENORES,
         "Int J Impot Res, 2021. Consultado el 23 de diciembre de 2026."),
        ('<a href="%s">Géczi A. M. y otros. Comprehensive Assessment of Labiaplasty Techniques and Tools, Satisfaction Rates, and Risk Factors: A Systematic '
         'Review and Meta-analysis</a>' % _META_LABP, "Aesthet Surg J, 2024. Consultado el 23 de diciembre de 2026."),
        ('<a href="%s">González-Isaza P. y otros. The Cartagena Declaration on Labiaplasty: A Joint Position Statement on Patient Safety and Surgical '
         'Competence</a>' % _CARTAGENA, "Cureus, 2026. Consultado el 23 de diciembre de 2026."),
    ]),
    "faq": [
        ("¿Labioplastia y ninfoplastia son lo mismo?",
         'Sí. Son dos nombres para la cirugía que reduce los labios menores; en inglés se dice labiaplasty. Si prefieres leer en inglés, está en '
         '<a href="labiaplasty-medellin.html" hreflang="en" lang="en">Labiaplasty in Medellín</a>.'),
        ("¿Cuánto cuesta una labioplastia en Medellín?",
         'Depende de tu caso: si se trabajan solo los labios menores o también el capuchón del clítoris, la técnica (recorte o cuña), si se combina con '
         'otra cirugía, la anestesia y el tiempo de quirófano. No publicamos un precio fijo. La valoración presencial en Medellín cuesta $200.000 y, '
         'después de ella, recibes tu presupuesto por escrito, con todo lo que incluye. Lo explicamos con más detalle en '
         '<a href="de-que-depende-el-precio-de-una-cirugia-plastica-en-colombia.html">de qué depende el precio de una cirugía plástica en Colombia</a>.'),
        ("¿Quién hace la labioplastia en noon y dónde?",
         'El Dr. Fernando Ruiz, cirujano plástico de noon. La valoración es con él, en persona, en la Torre Médica El Tesoro 2, en El Poblado (Medellín), '
         'y él mismo te opera, en las salas de cirugía habilitadas de Q2.'),
    ],
}
# T28d (24-dic-2026): /microagujas es la dueña de "microagujas medellin" (Search Console, Colombia, 25-nov a 22-dic: puesto 24,1, 9 apariciones)
# y de "microneedling medellin" (puesto 83, 22 apariciones, misma página).
# Sin cifra: noon no publica precio de microagujas (el de capacitacion.py es interno, no indexado) ni de la valoración de medicina estética
# (solo la de cirugía, $200.000). Fuentes abiertas el 24-dic-2026 (WebFetch): FDA Consumer Update y FDA Microneedling Devices (vigentes 10/15/2025),
# comunicado de seguridad de la FDA sobre microagujas con radiofrecuencia (15-oct-2025), AAD microneedling, AAD Chemical peels, ASPS Laser Skin
# Resurfacing y artículo ASPS de skinboosters (10-nov-2025). Ver _agencia-seo/hechos.md, bloques "Microagujas", "Peelings químicos", "Láser" y "Skinboosters".
# "Para quién no es, o cuándo conviene esperar" pasa a la sección nueva "Para quién sí y para quién no"; "Cuándo conviene otra opción", a la tabla.
_FDA_MICR_CONS = "https://www.fda.gov/consumers/consumer-updates/microneedling-devices-getting-point-benefits-risks-and-safety"
_FDA_MICR = "https://www.fda.gov/medical-devices/aesthetic-cosmetic-devices/microneedling-devices"
_FDA_MICR_RF = "https://www.fda.gov/medical-devices/safety-communications/potential-risks-certain-uses-radiofrequency-rf-microneedling-fda-safety-communication"
_AAD_MICR = "https://www.aad.org/public/cosmetic/scars-stretch-marks/microneedling-fade-scars"
_AAD_PEEL = "https://www.aad.org/public/cosmetic/younger-looking/chemical-peels-overview"
_ASPS_LASER = "https://www.plasticsurgery.org/cosmetic-procedures/laser-skin-resurfacing"
_ASPS_SKB = "https://www.plasticsurgery.org/news/articles/what-are-injectable-moisturizers-and-do-you-need-them"
_ASPS_PEEL = "https://www.plasticsurgery.org/news/blog/everything-you-need-to-know-about-chemical-peels"
_TABLA_MICR = ('<div class="tabla-caja rev"><table><thead><tr><th>Tratamiento</th><th>Qué trabaja, según la fuente</th><th>Cómo actúa</th><th>En noon</th></tr></thead><tbody>'
               '<tr><td>Microagujas (microneedling)</td>'
               '<td>Cicatrices de acné, poros grandes, textura y tono disparejos, manchas oscuras, flacidez, estrías y arrugas (<a href="%s">AAD</a>)</td>'
               '<td>Muchas agujas pequeñas y delgadas pinchan la piel (<a href="%s">FDA</a>); al reparar esos pequeños orificios, el cuerpo produce colágeno (<a href="%s">AAD</a>)</td>'
               '<td>3 a 4 sesiones. Enrojecimiento de 1 a 3 días</td></tr>'
               '<tr><td><a href="peelings.html">Peeling químico</a></td>'
               '<td>Algunos tipos de acné, manchas por la edad, tono disparejo, piel apagada, líneas finas, pecas, melasma, piel áspera y daño solar (<a href="%s">AAD</a>)</td>'
               '<td>Distintos tipos de ácidos que penetran la piel a distinta profundidad, según el peeling (<a href="%s">ASPS</a>)</td>'
               '<td>Serie de 3 a 6 sesiones. Descamación de 3 a 7 días</td></tr>'
               '<tr><td><a href="laser.html">Láser</a></td>'
               '<td>Líneas finas y arrugas alrededor de los ojos, la frente o la boca, cicatrices de acné o de varicela, piel envejecida o con daño solar y manchas de la edad (<a href="%s">ASPS</a>, láser de rejuvenecimiento)</td>'
               '<td>Retira la capa externa de la piel y calienta la de abajo, lo que estimula fibras nuevas de colágeno (<a href="%s">ASPS</a>)</td>'
               '<td>1 a 3 sesiones. Según el láser, de ninguna a 5 días de recuperación</td></tr>'
               '<tr><td><a href="skinboosters.html">Skinboosters</a></td>'
               '<td>Hidratan la piel: se ve más lisa y luminosa, con menos líneas finas. No dan volumen ni contorno (<a href="%s">ASPS</a>)</td>'
               '<td>Se inyectan justo debajo de la superficie de la piel del rostro o el cuello; muchos llevan ácido hialurónico (<a href="%s">ASPS</a>)</td>'
               '<td>2 a 3 sesiones. Pequeñas pápulas de 24 a 48 horas</td></tr>'
               '</tbody></table></div>') % (_AAD_MICR, _FDA_MICR_CONS, _AAD_MICR, _AAD_PEEL, _ASPS_PEEL, _ASPS_LASER, _ASPS_LASER, _ASPS_SKB, _ASPS_SKB)
_PRECIO_MICR = ('No hay un precio fijo en la web: el valor sale de tu plan de sesiones. Pídelo por WhatsApp y te respondemos.')
REFUERZO_FICHA["microagujas"] = {
    "intro": ("¿Te quedaron cicatrices de acné, tienes los poros abiertos o sientes la piel con textura irregular? Las microagujas, también llamadas "
              "microneedling, hacen microperforaciones controladas y, según la <a href=\"%s\">Academia Estadounidense de Dermatología (AAD)</a>, al "
              "repararlas el cuerpo produce colágeno. En noon Clinic te las hace la Dra. Valeria Enciso, médica estética, después de valorarte en persona "
              "en Medellín." % _AAD_MICR),
    "quitar_todo": ["Para quién no es, o cuándo conviene esperar", "Cuándo conviene otra opción"],
    "secciones": [
        ("Para quién", "Para quién sí y <em>para quién no</em>", lineas([
            ("Sí: tienes cicatrices de acné, poros grandes o textura dispareja",
             'Son algunos de los usos que nombra la <a href="%s">Academia Estadounidense de Dermatología (AAD)</a>.' % _AAD_MICR),
            ("No por ahora: estás bronceada, tienes una infección en la piel o granos dolorosos o con pus",
             'La <a href="%s">AAD</a> aconseja esperar en esos casos y también si tomaste isotretinoína, el medicamento oral para el acné, hace poco. La '
             '<a href="%s">FDA</a> suma el herpes labial activo y un brote o erupción activa en la cara.' % (_AAD_MICR, _FDA_MICR)),
            ("No por ahora: estás embarazada o lactando",
             'Está en la lista de la <a href="%s">FDA</a> de casos en los que el procedimiento puede no ser adecuado.' % _FDA_MICR),
            ("No: cicatrizas lento o mal, o tienes o tuviste queloides",
             'La <a href="%s">AAD</a> tampoco lo indica si tienes las defensas bajas por una enfermedad o un medicamento, si te tratan un cáncer de piel '
             'en la zona o si recibes radioterapia. La <a href="%s">FDA</a> añade la quimioterapia y los esteroides.' % (_AAD_MICR, _FDA_MICR)),
            ("Antes, cuéntale a tu médica",
             'Si tienes un trastorno de la coagulación, diabetes no controlada, eczema, psoriasis, vitiligo o una enfermedad autoinmune; si tomas '
             'anticoagulantes o aspirina, o si tienes alergia al acero inoxidable o a la anestesia para adormecer la piel. Todo eso está en la lista de la '
             '<a href="%s">FDA</a>.' % _FDA_MICR),
        ]) + '<p class="pista rev">Texto del equipo médico de noon. Si no tienes claro en cuál de estos casos estás, para eso es la valoración.</p>', "", "", "para-quien"),
        ("Compara", "¿Microagujas, peeling, láser <em>o skinboosters</em>?", _TABLA_MICR
         + '<p class="pista rev">Equipo médico de noon. Cada fila resume lo que nombra su fuente; que algo salga ahí no significa que ese tratamiento sea el indicado para ti. Si te '
           'preocupan sobre todo las manchas o el melasma, empieza por un <a href="manchas-y-melasma.html">plan para manchas y melasma</a>; si es la '
           'flacidez, se miran los <a href="bioestimuladores.html">bioestimuladores</a> o la <a href="radiofrecuencia.html">radiofrecuencia</a>.</p>',
         "", "Los cuatro trabajan la piel, cada uno a su manera. Lo que trata cada uno sale de su fuente; los tiempos son los de noon.", "compara"),
        ("Precio", "¿Cuánto cuestan las microagujas?",
         '<p class="sub rev">%s</p><div class="botones izq rev"><a class="boton lleno" href="%s" target="_blank" rel="noopener">Pedir el valor por WhatsApp</a>'
         '<a class="boton" href="formas-de-pago.html">Cómo se paga</a></div>' % (
             _PRECIO_MICR, "https://wa.me/" + WHATSAPP + "?text=" + quote(MENSAJE_WA_VALOR % "las microagujas")), "marfil", "", "precio"),
        ("Antes de tu sesión", "Preguntas para hacer <em>antes de tu sesión</em>", lineas([
            ("¿Quién me las hace y qué formación tiene?",
             'La <a href="%s">FDA</a> aconseja preguntarle al profesional por su formación y su experiencia con microagujas. En noon las hace la '
             '<a href="especialistas.html#valeria-enciso">Dra. Valeria Enciso</a>, médica estética.' % _FDA_MICR),
            ("¿El cartucho de agujas es nuevo? ¿Cómo limpian el equipo?",
             'Según la <a href="%s">FDA</a>, el cartucho debe ser nuevo para cada paciente y para cada sesión. Reutilizarlo no es seguro, aunque se limpie, '
             'porque puede pasar infecciones de una persona a otra. La <a href="%s">FDA</a> también sugiere preguntar cómo limpian el equipo entre un '
             'paciente y otro.' % (_FDA_MICR, _FDA_MICR_CONS)),
            ("¿Qué equipo van a usar? ¿Lleva radiofrecuencia?",
             'En octubre de 2025 la FDA <a href="%s">avisó</a> que tiene conocimiento de reportes de quemaduras, cicatrices, pérdida de grasa, desfiguración y '
             'daño de nervios con ciertos usos de los equipos de microagujas con radiofrecuencia. Pide que sea un profesional de la salud con licencia, formación '
             'y experiencia en ese equipo, y nunca en casa: la FDA lo llama un procedimiento médico, no un tratamiento cosmético.' % _FDA_MICR_RF),
            ("¿Cuántas sesiones voy a necesitar y qué puedo esperar?",
             'Pide que te digan cuántas sesiones te proponen y por qué. La <a href="%s">FDA</a> recuerda que puede hacer falta más de una.' % _FDA_MICR_CONS),
            ("Y tú, lleva tu lista",
             'Anota lo que tomas y lo que te aplicas en la piel, y llévalo a la cita.'),
        ], numerar=True) + '<p class="pista rev">Esta lista te sirve para elegir dónde hacerte las microagujas, sea en noon o en otro lugar.</p>', "", "", "seguro"),
    ],
    "fuentes": lineas([
        ('<a href="%s">FDA: Microneedling Devices: Getting to the Point on Benefits, Risks and Safety</a> y <a href="%s">Microneedling Devices</a>' % (_FDA_MICR_CONS, _FDA_MICR),
         "Agencia de Alimentos y Medicamentos de EE. UU. Contenido vigente al 15 de octubre de 2025. Consultadas el 24 de diciembre de 2026."),
        ('<a href="%s">FDA: Potential Risks with Certain Uses of Radiofrequency (RF) Microneedling</a>' % _FDA_MICR_RF,
         "Comunicado de seguridad del 15 de octubre de 2025. Consultado el 24 de diciembre de 2026."),
        ('<a href="%s">AAD: Microneedling can fade scars, uneven skin tone, and more</a> y <a href="%s">Chemical peels: Overview</a>' % (_AAD_MICR, _AAD_PEEL),
         "Academia Estadounidense de Dermatología. Consultadas el 24 de diciembre de 2026."),
        ('<a href="%s">ASPS: Laser Skin Resurfacing</a>, <a href="%s">What are injectable moisturizers, and do you need them?</a> y '
         '<a href="%s">Everything you need to know about chemical peels</a>' % (_ASPS_LASER, _ASPS_SKB, _ASPS_PEEL),
         "Sociedad Estadounidense de Cirujanos Plásticos. Consultadas el 24 de diciembre de 2026."),
    ]),
    "faq": [
        ("¿Cuánto cuestan las microagujas en Medellín?",
         'Depende de cuántas sesiones necesites, de la zona y de si conviene sumar algún activo o plasma rico en plaquetas. Por eso no hay un precio fijo '
         'en la web. Escríbenos por WhatsApp y te damos el valor; el plan con tus sesiones te lo entrega la Dra. Valeria Enciso en la valoración. En '
         '<a href="formas-de-pago.html">formas de pago</a> ves cómo se paga.'),
        ("¿Quién hace las microagujas en noon y dónde?",
         'La <a href="especialistas.html#valeria-enciso">Dra. Valeria Enciso</a>, médica estética de noon. Ella te valora en persona y te hace las sesiones '
         'en noon Clinic, en la Torre Médica El Tesoro 2, consultorio 1860 (Cra. 25A #1A Sur-45, El Poblado, Medellín). Atendemos de lunes a sábado, de 8 a. m. '
         'a 5 p. m., y la cita se agenda por WhatsApp.'),
    ],
}
# T29h (25-dic-2026): /mastopexia-con-implantes es la dueña de "mastopexia con implantes en Medellín" (Search Console, Colombia, 27-nov a 24-dic:
# "mastopexia rionegro" puesto 27,6 con 16 apariciones en esta ficha; "mastopexia sin implantes medellin" 66 en /mastopexia). Código de WhatsApp: NO-MAST.
# Precio: solo el de fin de año que noon ya publica para esta cirugía (landing_promos.PROMOS, "desde", y en el bloque de precio de esta ficha) y solo
# mientras está vigente (internacional.promos_vigentes); después, la respuesta vuelve a "de qué depende" + valoración de $200.000. Sin ReTHUS (decisión 15-dic).
# Fuentes abiertas el 25-dic-2026 (WebFetch): ASPS Breast Lift (introducción, candidates, procedure, safety, preparation, recovery, results), ASPS Breast
# Augmentation (introducción, candidates, safety), FDA "Things to Consider…" (vigente 03/08/2023) y "Risks and Complications…" (vigente 12/15/2023), NHS Breast
# enlargement (implants) y la nota de prensa de la ASPS del 2-ene-2013 sobre el estudio de Calobrace y colegas (Plast Reconstr Surg). La página del NHS sobre
# levantamiento de senos dio 404: no se cita. Ver _agencia-seo/hechos.md, bloque "Mastopexia con implantes en Medellín".
_ASPS_MAST = "https://www.plasticsurgery.org/cosmetic-procedures/breast-lift"
_NHS_IMPL = "https://www.nhs.uk/tests-and-treatments/cosmetic-procedures/cosmetic-surgery/breast-enlargement/"
_ASPS_MAST_ESTUDIO = "https://www.plasticsurgery.org/news/press-releases/combined-breast-lift-and-augmentation-is-safe-suggests-study-in-plastic-and-reconstructive-surgery"
_PROMO_MAST = _LP_MAM.PROMOS["mastopexia-con-implantes"]
_TABLA_MAST = ('<div class="tabla-caja rev"><table><thead><tr><th>Opción</th><th>Qué hace</th><th>Qué no hace</th><th>Implante</th><th>Cirugía e incapacidad aprox.</th></tr></thead><tbody>'
               '<tr><td><a href="mastopexia-sin-implantes.html">Mastopexia sin implantes</a></td>'
               '<td>Sube el seno, retira la piel que sobra y lleva la areola y el pezón más arriba (<a href="%s/procedure">ASPS</a>)</td>'
               '<td>No cambia de forma importante el tamaño ni llena la parte de arriba del seno (<a href="%s">ASPS</a>)</td>'
               '<td>No</td><td>3 a 5 horas · 2 a 3 semanas</td></tr>'
               '<tr><td><a href="mamoplastia-de-aumento.html">Aumento de senos con implantes</a></td>'
               '<td>Da volumen y proyección (<a href="%s">ASPS</a>)</td>'
               '<td>No corrige un seno muy caído (<a href="%s">ASPS</a>)</td>'
               '<td>Sí</td><td>1,5 a 2 horas · aprox. 1 semana</td></tr>'
               '<tr><td>Mastopexia con implantes</td>'
               '<td>Sube el seno y le da volumen. A menudo se hace en una sola cirugía; a veces pide una operación aparte (<a href="%s">ASPS</a>)</td>'
               '<td>No evita las cicatrices del levantamiento, que son permanentes y van aclarando con el tiempo (<a href="%s/procedure">ASPS</a>), ni que el seno siga '
               'cambiando con la edad (<a href="%s/results">ASPS</a>)</td>'
               '<td>Sí, con lo que eso implica: los implantes no son de por vida (<a href="%s">FDA</a>)</td><td>3 a 5 horas · 2 a 3 semanas</td></tr>'
               '</tbody></table></div>') % (_ASPS_MAST, _ASPS_MAST, _ASPS_AUM, _ASPS_AUM, _ASPS_AUM, _ASPS_MAST, _ASPS_MAST, _FDA_IMPL_ANTES)
_PRECIO_MAST_BASE = ("Depende de tu caso: cuánto hay que levantar, el implante que se escoja, si se combina con otra cirugía, la anestesia y el tiempo de quirófano. "
                     "La valoración presencial en Medellín cuesta $200.000 y, después de ella, recibes por escrito tu presupuesto final, con todo lo que incluye. "
                     'Te explicamos de qué depende en <a href="de-que-depende-el-precio-de-una-cirugia-plastica-en-colombia.html">precio de la cirugía plástica en Colombia</a>.')
if _INT_MAM.promos_vigentes():
    _PRECIO_MAST_FAQ = ("Para cirugías antes del %s tenemos precio de fin de año: desde <strong>%s</strong>, con los implantes incluidos (el detalle está en la "
                        '<a href="promos/mastopexia-con-implantes.html">promo</a>). ' % (_LP_MAM.VIGENCIA, _PROMO_MAST["precio"])) + _PRECIO_MAST_BASE.replace("Depende de tu caso:", "El valor final depende de tu caso:")
    _PRECIO_MAST_INTRO = (" Precio de fin de año: desde <strong>%s</strong>, con los implantes incluidos, para cirugías antes del %s."
                          % (_PROMO_MAST["precio"], _LP_MAM.VIGENCIA))
else:
    _PRECIO_MAST_FAQ = _PRECIO_MAST_BASE.replace("Depende de tu caso:", "No publicamos un precio fijo porque depende de tu caso:")
    _PRECIO_MAST_INTRO = ""
REFUERZO_FICHA["mastopexia-con-implantes"] = {
    "intro": ("¿El seno se te cayó y además lo sientes vacío en la parte de arriba? La mastopexia con implantes, o levantamiento de senos con implantes, "
              "hace las dos cosas en un mismo plan: sube el seno y le da volumen. En noon Clinic te valora y te opera el Dr. Fernando Ruiz, cirujano plástico, "
              "en salas de cirugía habilitadas; la primera cita es presencial, en Medellín." + _PRECIO_MAST_INTRO),
    # el bloque de precio ya muestra debajo la promo (precio_fin_de_ano) y la valoración (VALORACION_CX): ahí va la respuesta sin esas cifras, para no repetirlas
    "precio_bloque": _PRECIO_MAST_BASE.replace("La valoración presencial en Medellín cuesta $200.000 y, después de ella, recibes",
                                                "Después de la valoración presencial en Medellín recibes"),
    # los plegables "Para quién no es, o no todavía" y "Riesgos que debes conocer" quedan completos dentro de las 2 secciones nuevas
    "quitar_todo": ["Para quién no es, o no todavía", "Riesgos que debes conocer"],
    "secciones": [
        ("Para quién", "Para quién sí y <em>para quién no</em>", lineas([
            ("Sí: el seno cayó y además perdió volumen",
             'Es el caso de esta cirugía. El levantamiento solo no cambia de forma importante el tamaño ni llena la parte de arriba del seno, y para '
             'verlo más lleno la <a href="%s">ASPS</a>, la Sociedad Estadounidense de Cirujanos Plásticos, sugiere sumar un aumento.' % _ASPS_MAST),
            ("Sí: estás sana, con peso estable, no fumas y tus senos ya terminaron de desarrollarse",
             'Son los criterios de la ASPS para el <a href="%s/candidates">levantamiento</a> y para el <a href="%s/candidates">aumento</a>, que pide además '
             'expectativas realistas.' % (_ASPS_MAST, _ASPS_AUM)),
            ("Otra cirugía: te gusta tu tamaño y solo te molesta la caída",
             'Ahí se evalúa la <a href="mastopexia-sin-implantes.html">mastopexia sin implantes</a>, con tu propio tejido.'),
            ("Otra cirugía: te falta volumen, pero el seno no está caído",
             'Ahí se evalúa el <a href="mamoplastia-de-aumento.html">aumento de senos</a>.'),
            ("No por ahora: estás embarazada o lactando, o planeas más embarazos",
             'Para el aumento, la <a href="%s/candidates">ASPS</a> pide no estar embarazada ni lactando. Y si quieres más hijos, espera: un embarazo puede '
             'reducir o deshacer el levantamiento, y por eso la <a href="%s/results">misma sociedad</a> recomienda operarse cuando ya terminaste de tenerlos.' % (_ASPS_AUM, _ASPS_MAST)),
            ("No: lo haces por otra persona",
             'Tiene que ser una decisión tuya, como pide la <a href="%s/candidates">ASPS</a>.' % _ASPS_MAST),
            ("Con calma: si no quieres saber nada de otra cirugía más adelante",
             'Los implantes no duran toda la vida: entre más años los tienes, más probable es que haya que retirarlos o cambiarlos (<a href="%s">FDA</a>). '
             'El servicio de salud del Reino Unido (<a href="%s">NHS</a>) cuenta que algunas mujeres necesitan otra cirugía después de unos 10 años.' % (_FDA_IMPL_ANTES, _NHS_IMPL)),
        ]) + '<p class="pista rev">Equipo médico de noon. Si no tienes claro en cuál de estos casos estás, para eso es la valoración.</p>',
         "", "", "para-quien"),
        ("Compara", "¿Mastopexia sola, implantes solos <em>o las dos cosas</em>?", _TABLA_MAST
         + '<p class="pista rev">Duración e incapacidad son tiempos de guía de cada ficha. Qué camino te sirve lo decide tu cirujano al examinarte.</p>',
         "", "Lo que te molesta, la caída, el volumen o las dos cosas, define la cirugía.", "compara"),
        ("Antes de operarte", "Riesgos, implantes, recuperación <em>y tu decisión</em>", lineas([
            ("Se suman los riesgos del levantamiento y los del implante",
             'Del levantamiento, la <a href="%s/safety">ASPS</a> nombra los de la anestesia, sangrado o hematoma, asimetría e irregularidades en la forma, '
             'cambios en la sensibilidad del pezón o del seno que pueden ser temporales o permanentes, trombosis venosa profunda y complicaciones cardíacas y '
             'pulmonares, necrosis grasa, acumulación de líquido, infección, mala cicatrización, posible cirugía de revisión y pérdida parcial o total del '
             'pezón y la areola. Del implante, la <a href="%s/safety">ASPS</a> suma la contractura capsular (el tejido se endurece alrededor del implante), '
             'la fuga o ruptura, la mala posición del implante, arrugas en la piel sobre él y dolor persistente. Te los explicamos uno a uno y firmas un '
             'consentimiento informado.' % (_ASPS_MAST, _ASPS_AUM)),
            ("Lo que mostró un estudio",
             'En un estudio publicado en 2013 en la revista Plastic and Reconstructive Surgery, el grupo del Dr. Michael Bradley Calobrace revisó 430 '
             'levantamientos; en 332 se pusieron implantes en la misma cirugía. En ese grupo, las complicaciones rondaron el 23 %%, sobre todo contractura '
             'capsular, cicatrices y que el seno volviera a caer. Volvió a operarse por problemas del tejido cerca del 13 %%, frente a cerca del 10 %% con el '
             'levantamiento solo, una diferencia que no fue estadísticamente significativa. Los autores advierten que combinar las dos cirugías es técnicamente exigente y que hay que hablarlo antes con la paciente '
             '(<a href="%s">nota de prensa de la ASPS</a>).' % _ASPS_MAST_ESTUDIO),
            ("BIA-ALCL y controles del implante",
             'El BIA-ALCL es un linfoma, un cáncer del sistema inmune, asociado a los implantes; según la <a href="%s">FDA</a>, aparece con más frecuencia '
             'con implantes texturizados y, como aclara la misma agencia en su <a href="%s">guía para pacientes</a>, no es cáncer de seno. Si notas hinchazón o dolor que no se quitan, u otros cambios alrededor '
             'del implante, consulta. La mayoría de las rupturas de los implantes de silicona no dan síntomas: la resonancia es el método más efectivo para '
             'encontrarlas y la ecografía es una alternativa. Algunas pacientes cuentan además síntomas como cansancio, «niebla mental» o dolor de '
             'articulaciones, que la FDA describe como poco entendidos.' % (_FDA_IMPL_RIESGOS, _FDA_IMPL_ANTES)),
            ("Cómo es la recuperación",
             'Sales con vendajes y luego usas un vendaje elástico o un brasier de soporte que reduce la inflamación y sostiene el seno mientras sana; a veces '
             'se deja un tubo delgado para drenar líquido (<a href="%s/recovery">ASPS</a>). Pide desde ya en el trabajo las 2 a 3 semanas de incapacidad '
             'aproximada, y cuenta con al menos un mes sin cargar peso ni hacer ejercicio fuerte: es lo que aconseja el <a href="%s">NHS</a> para los implantes.' % (_ASPS_MAST, _NHS_IMPL)),
            ("Pon en la balanza el cambio y los riesgos",
             'Es una decisión muy personal: piensa si lo que buscas compensa los riesgos y las posibles complicaciones (<a href="%s/safety">ASPS</a>). El '
             '<a href="%s">NHS</a> lo resume así para los implantes: es una cirugía mayor y el resultado no está garantizado.' % (_ASPS_MAST, _NHS_IMPL)),
        ], numerar=True) + '<p class="pista rev">Si algo de esto te deja dudas, anótalo y llévalo a la valoración.</p>',
         "marfil", "", "conviene-saber"),
    ],
    "fuentes": lineas([
        ('<a href="%s">ASPS: Breast Lift</a>, <a href="%s/candidates">candidatas</a>, <a href="%s/procedure">procedimiento</a>, <a href="%s/safety">riesgos</a>, '
         '<a href="%s/preparation">preparación</a>, <a href="%s/recovery">recuperación</a> y <a href="%s/results">resultados</a>' % ((_ASPS_MAST,) * 7),
         "Consultadas el 25 de diciembre de 2026."),
        ('<a href="%s">ASPS: Breast Augmentation</a>, <a href="%s/candidates">candidatas</a> y <a href="%s/safety">riesgos</a>' % (_ASPS_AUM, _ASPS_AUM, _ASPS_AUM),
         "Consultadas el 25 de diciembre de 2026."),
        ('<a href="%s">FDA: Things to Consider Before Getting Breast Implants</a> y <a href="%s">FDA: Risks and Complications of Breast Implants</a>' % (_FDA_IMPL_ANTES, _FDA_IMPL_RIESGOS),
         "Consultadas el 25 de diciembre de 2026."),
        ('<a href="%s">NHS: Breast enlargement (implants)</a>' % _NHS_IMPL, "Servicio Nacional de Salud del Reino Unido. Consultada el 25 de diciembre de 2026."),
        ('<a href="%s">ASPS: Combined breast lift and augmentation is safe, suggests study in Plastic and Reconstructive Surgery</a>' % _ASPS_MAST_ESTUDIO,
         "Nota de prensa del 2 de enero de 2013 sobre el estudio de Calobrace y colegas. Consultada el 25 de diciembre de 2026."),
    ]),
    "faq": [
        ("¿Cuánto cuesta una mastopexia con implantes en Medellín?", _PRECIO_MAST_FAQ),
        ("Vivo en Rionegro o en el Oriente antioqueño, ¿dónde me atienden?",
         'En Medellín. La valoración y los controles son con el Dr. Fernando Ruiz en noon Clinic, Torre Médica El Tesoro 2, consultorio 1860 (Cra. 25A #1A Sur-45, '
         'El Poblado), de lunes a sábado, de 8 a. m. a 5 p. m.; la cirugía, en las salas de cirugía habilitadas de Q2. Para el día de la cirugía, deja '
         'listo desde antes quién te lleva, quién te recoge y quién se queda contigo al menos la primera noche, como pide la '
         '<a href="%s/preparation">ASPS</a>. Si prefieres juntar valoración, cirugía y controles en pocos viajes, mira '
         '<a href="otra-ciudad.html">operarte en Medellín si vienes de otra ciudad</a>.' % _ASPS_MAST),
    ],
}
# T29g (26-dic-2026): /ginecomastia es la dueña de "ginecomastia en Medellín" (Search Console, Colombia, 26-nov a 23-dic: "ginecomastia medellin" puesto 39,1
# con 31 apariciones y "ginecomastia en medellin" 29,0 con 6; las dos en /ginecomastia). Código de WhatsApp: NO-GINE.
# Sin precio de ginecomastia: noon no publica cifra (promos/ginecomastia dice «Precio según tu caso» y es noindex); solo la valoración de $200.000.
# Sin ReTHUS (decisión 15-dic). Fuentes abiertas el 26-dic-2026 (WebFetch): ASPS Gynecomastia Surgery (introducción, candidates, procedure, safety, preparation,
# recovery), artículo ASPS "How plastic surgeons help men with gynecomastia" (12-dic-2024), blog ASPS "Four tips to prepare for gynecomastia surgery"
# (30-nov-2018), NHS Gynaecomastia, Holzmer y otros (Plast Reconstr Surg Glob Open 2020, PMC) e Innocenti y otros (Aesthetic Plast Surg 2022, PMC).
# Ver _agencia-seo/hechos.md, bloque "Ginecomastia en Medellín".
_ASPS_GINE = "https://www.plasticsurgery.org/cosmetic-procedures/gynecomastia-surgery"
_ASPS_GINE_ART = "https://www.plasticsurgery.org/news/articles/how-plastic-surgeons-help-men-with-gynecomastia"
_ASPS_GINE_BLOG = "https://www.plasticsurgery.org/news/blog/four-tips-to-prepare-for-gynecomastia-surgery"
_NHS_GINE = "https://www.nhs.uk/conditions/gynaecomastia/"
_REV_GINE = "https://pmc.ncbi.nlm.nih.gov/articles/PMC7647635/"
_REV_GINE2 = "https://pmc.ncbi.nlm.nih.gov/articles/PMC9411245/"
_TABLA_GINE = ('<div class="tabla-caja rev"><table><thead><tr><th>Qué forma el volumen</th><th>Qué suele hacerse</th><th>Ten en cuenta</th></tr></thead><tbody>'
               '<tr><td>Sobre todo grasa</td>'
               '<td><a href="liposuccion.html">Liposucción</a> sola, con una cánula delgada por incisiones pequeñas (<a href="%s/procedure">ASPS</a>)</td>'
               '<td>Antes de operarte, mira el punto «Primero el peso» de arriba (<a href="%s">blog de la ASPS</a>)</td></tr>'
               '<tr><td>Tejido de la glándula</td>'
               '<td>Retirar la glándula cortándola, lo que se llama escisión (<a href="%s/procedure">ASPS</a>)</td>'
               '<td>Ni la dieta estricta ni el ejercicio intenso reducen este tejido (<a href="%s">ASPS</a>)</td></tr>'
               '<tr><td>Grasa y glándula</td>'
               '<td>Liposucción y escisión en la misma cirugía (<a href="%s/procedure">ASPS</a>)</td>'
               '<td>Una <a href="%s">revisión de 94 estudios</a> encontró que combinar las dos parece dar menos complicaciones que la escisión sola</td></tr>'
               '<tr><td>Además sobra piel, o la areola se estiró</td>'
               '<td>Escisión para retirar la piel; también hace falta si hay que reducir la areola o llevar el pezón a una posición más natural (<a href="%s/procedure">ASPS</a>)</td>'
               '<td>Pasa en los casos más marcados: el peso del tejido puede hacer caer el pecho y estirar la areola (<a href="%s">ASPS</a>)</td></tr>'
               '</tbody></table></div>') % (_ASPS_GINE, _ASPS_GINE_BLOG, _ASPS_GINE, _ASPS_GINE_ART, _ASPS_GINE, _REV_GINE2, _ASPS_GINE, _ASPS_GINE)
_PRECIO_GINE = ("No publicamos un precio fijo porque depende de tu caso: si basta la liposucción o también hay que retirar glándula o piel, si se combina con "
                "otra cirugía, la anestesia y el tiempo de quirófano. La valoración presencial en Medellín cuesta $200.000 y, después de ella, recibes por escrito "
                "tu presupuesto, con todo lo que incluye. Te explicamos de qué depende en "
                '<a href="de-que-depende-el-precio-de-una-cirugia-plastica-en-colombia.html">precio de la cirugía plástica en Colombia</a>.')
REFUERZO_FICHA["ginecomastia"] = {
    "intro": ("¿Te molesta el volumen del pecho y no se va con el gimnasio? La ginecomastia es el aumento del pecho en el hombre, por grasa, por glándula o por "
              "las dos, y se opera con liposucción, retirando la glándula o combinando las dos técnicas. En noon Clinic te valora y te opera el Dr. Fernando Ruiz, "
              "cirujano plástico, en salas de cirugía habilitadas; la primera cita es presencial, en Medellín."),
    # el bloque de precio ya muestra debajo la valoración (VALORACION_CX): ahí va la respuesta sin esa cifra, para no repetirla
    "precio_bloque": _PRECIO_GINE.replace("La valoración presencial en Medellín cuesta $200.000 y, después de ella, recibes",
                                          "Después de la valoración presencial en Medellín recibes"),
    # los 4 plegables quedan completos dentro de las 3 secciones nuevas (tabla, para quién y riesgos)
    "quitar_todo": ["¿Liposucción, retirar la glándula o ambas?", "¿Ejercicio, bajar de peso o cirugía?", "Para quién no es, o no todavía", "Riesgos que debes conocer"],
    "secciones": [
        ("Para quién", "Para quién sí y <em>para quién no</em>", lineas([
            ("Antes que nada: qué lo está causando",
             'El pecho puede crecer por cambios hormonales en la pubertad o después de los 50 años, por sobrepeso, por algunos medicamentos, por enfermedades '
             'como la tiroides hiperactiva, la enfermedad del riñón o la cirrosis, y por drogas como los esteroides anabólicos (<a href="%s">NHS</a>, el servicio '
             'de salud del Reino Unido). La <a href="%s/candidates">ASPS</a>, la Sociedad Estadounidense de Cirujanos Plásticos, reserva la cirugía para cuando '
             'no se puede corregir con otro tratamiento médico. Si tienes una bolita en el pecho o el pezón, dolor que no se quita, o secreción o sangre por el '
             'pezón, el <a href="%s">NHS</a> aconseja consultar al médico.' % (_NHS_GINE, _ASPS_GINE, _NHS_GINE)),
            ("Sí: estás sano, con un peso más o menos normal, y tu pecho ya dejó de cambiar",
             'Y además no fumas, no consumes drogas, te molesta sentir el pecho grande y esperas un cambio realista. Así describe la '
             '<a href="%s/candidates">ASPS</a> al buen candidato.' % _ASPS_GINE),
            ("Todavía no: usas anabólicos, o un suplemento o un medicamento que lo está causando",
             'Los anabólicos o el suplemento se suspenden antes de la cirugía (<a href="%s">blog de la ASPS</a>), y volver a ellos pone en riesgo el resultado. '
             'Si es un medicamento formulado, no lo cambies por tu cuenta: háblalo antes con tu médico (<a href="%s/recovery">ASPS</a>). Cuéntalo todo en la valoración.' % (_ASPS_GINE_BLOG, _ASPS_GINE)),
            ("Primero el peso: si lo que hay es sobre todo grasa",
             'Puede que con bajar de peso no necesites operarte (<a href="%s">blog de la ASPS</a>). Y si te operas, el resultado se conserva con un peso estable '
             '(<a href="%s/recovery">ASPS</a>). Si lo necesitas, te acompañamos con el <a href="manejo-medico-del-peso.html">manejo médico del peso</a> y la '
             '<a href="nutricion.html">nutrición</a>.' % (_ASPS_GINE_BLOG, _ASPS_GINE)),
            ("Con calma: si eres adolescente",
             'Cuando la causa es la pubertad, suele desaparecer sola con el tiempo (<a href="%s">NHS</a>). La <a href="%s/candidates">ASPS</a> dice que un '
             'adolescente puede beneficiarse de la cirugía, pero que si el pecho sigue desarrollándose puede hacer falta otro procedimiento más adelante.' % (_NHS_GINE, _ASPS_GINE)),
            ("No por ahora: fumas o tienes una enfermedad que afecta la cicatrización",
             'Fumar, consumir drogas o tener una enfermedad grave o que dificulte la cicatrización te saca, por ahora, de la lista de buenos candidatos de la '
             '<a href="%s/candidates">ASPS</a>. Dejar de fumar es parte de la <a href="%s/preparation">preparación</a>.' % (_ASPS_GINE, _ASPS_GINE)),
        ]) + '<p class="pista rev">Equipo médico de noon. Si no tienes claro en cuál de estos casos estás, para eso es la valoración.</p>',
         "", "", "para-quien"),
        ("Compara", "¿Grasa, glándula <em>o las dos</em>?", _TABLA_GINE
         + '<p class="pista rev">Equipo médico de noon. Qué hay en tu pecho, y qué técnica te sirve, lo define tu cirujano al examinarte en persona, como pide la '
           '<a href="%s">ASPS</a>.</p>' % _ASPS_GINE_BLOG,
         "", "Lo que forma el volumen de tu pecho define cómo se opera.", "compara"),
        ("Antes de operarte", "Riesgos, recuperación <em>y tu decisión</em>", lineas([
            ("Es una cirugía y tiene riesgos",
             'La <a href="%s/safety">ASPS</a> nombra varios. Los de la anestesia, el sangrado (hematoma), los coágulos, la trombosis venosa profunda y las complicaciones del '
             'corazón y los pulmones. En el pecho: asimetría o irregularidades en la forma, cambios en la sensibilidad del pezón o del pecho, temporales o '
             'permanentes, y daño a estructuras más profundas como nervios, vasos sanguíneos, músculos y pulmones. También muerte de parte de la grasa '
             '(necrosis grasa), acumulación de líquido (seroma), infección y dolor persistente. En la herida: mala cicatrización, cicatrices desfavorables y '
             'reacciones a cintas, suturas, pegantes o productos que se aplican. Y la posibilidad de otra cirugía. Antes de decidir te los explicamos uno a uno y firmas un consentimiento '
             'informado.' % _ASPS_GINE),
            ("Lo que muestran los estudios",
             'Una <a href="%s">revisión publicada en 2020</a> en la revista Plastic and Reconstructive Surgery Global Open reunió 17 estudios con 1.112 '
             'pacientes operados de ginecomastia: la tasa de complicaciones fue del 13,1 %%. La complicación mayor más frecuente fue el hematoma, en el 5,8 %% de '
             'los pacientes en los que se reportó, seguida del seroma (2,4 %%). En los 8 estudios que lo midieron, volvió a operarse entre el 0 y el 14,1 %%. '
             'Para los autores, la técnica se escoge según cada caso.' % _REV_GINE),
            ("Cómo es la recuperación",
             'Sales con vendajes y una prenda de soporte o un vendaje elástico que reduce la inflamación y sostiene el nuevo contorno del pecho; a veces se deja '
             'un tubo delgado por un tiempo para drenar líquido (<a href="%s/recovery">ASPS</a>). En noon, como guía, son de 7 a 10 días de incapacidad y compresión '
             'hasta la semana 4; abajo lo ves semana a semana. Si te falta el aire, te duele el pecho o sientes latidos raros, busca atención médica de '
             'inmediato (<a href="%s/recovery">ASPS</a>).' % (_ASPS_GINE, _ASPS_GINE)),
            ("Pon en la balanza el cambio y los riesgos",
             'Es una decisión muy personal (<a href="%s/safety">ASPS</a>): piensa si el cambio que buscas compensa los riesgos y la cicatriz, y llega a la '
             'valoración con tus preguntas.' % _ASPS_GINE),
        ], numerar=True) + '<p class="pista rev">Equipo médico de noon. Si alguna de estas cifras te preocupa, llévala anotada a la valoración.</p>',
         "marfil", "", "conviene-saber"),
    ],
    "fuentes": lineas([
        ('<a href="%s">ASPS: Gynecomastia Surgery</a>, <a href="%s/candidates">candidatos</a>, <a href="%s/procedure">procedimiento</a>, <a href="%s/safety">riesgos</a>, '
         '<a href="%s/preparation">preparación</a> y <a href="%s/recovery">recuperación</a>' % ((_ASPS_GINE,) * 6), "Consultadas el 26 de diciembre de 2026."),
        ('<a href="%s">ASPS: How plastic surgeons help men with gynecomastia</a>' % _ASPS_GINE_ART,
         "Artículo del 12 de diciembre de 2024. Consultado el 26 de diciembre de 2026."),
        ('<a href="%s">ASPS: Four tips to prepare for gynecomastia surgery</a>' % _ASPS_GINE_BLOG,
         "Blog del 30 de noviembre de 2018. Consultado el 26 de diciembre de 2026."),
        ('<a href="%s">NHS: Gynaecomastia</a>' % _NHS_GINE, "Servicio Nacional de Salud del Reino Unido. Consultada el 26 de diciembre de 2026."),
        ('<a href="%s">Holzmer S. W. y otros. Surgical Management of Gynecomastia: A Comprehensive Review of the Literature</a>' % _REV_GINE,
         "Plast Reconstr Surg Glob Open, 2020. Consultado el 26 de diciembre de 2026."),
        ('<a href="%s">Innocenti A. y otros. Incidence of Complications for Different Approaches in Gynecomastia Correction: A Systematic Review of the Literature</a>' % _REV_GINE2,
         "Aesthetic Plast Surg, 2022. Consultado el 26 de diciembre de 2026."),
    ]),
    "faq": [
        ("¿Dónde me atienden si quiero operarme la ginecomastia en Medellín?",
         'La valoración y los controles son con el Dr. Fernando Ruiz en noon Clinic, Torre Médica El Tesoro 2, consultorio 1860 (Cra. 25A #1A Sur-45, '
         'El Poblado), de lunes a sábado, de 8 a. m. a 5 p. m.; y la cirugía, en las salas habilitadas de Q2.'),
        ("Vivo en Rionegro o en el Oriente antioqueño, ¿tengo que ir a Medellín?",
         'Sí: la valoración es presencial, porque solo examinándote se sabe si hay grasa, glándula, piel o una mezcla (<a href="%s">blog de la ASPS</a>), y '
         'los controles también son en El Poblado. Si prefieres juntar valoración, cirugía y controles en pocos viajes, mira '
         '<a href="otra-ciudad.html">operarte en Medellín si vienes de otra ciudad</a>.' % _ASPS_GINE_BLOG),
    ],
}
# T29i (28-dic-2026): /lifting-de-muslos es la dueña de "lifting de muslos en Medellín" (Search Console, Colombia, 29-nov a 26-dic: "lifting de muslos medellin"
# puesto 29,1 con 14 apariciones, "cruroplastia medellin" 33,4 con 10 y "cirugia de muslos medellin" 39,8 con 10; todas en /lifting-de-muslos). Código: NO-MUSL.
# Sin precio de lifting de muslos: noon no publica cifra (promos/lifting-de-muslos dice «Precio en tu valoración» y es noindex); solo la valoración de $200.000.
# Sin ReTHUS (decisión 15-dic). Fuentes abiertas el 28-dic-2026 (WebFetch): ASPS Thigh Lift (candidates, procedure, safety, recovery, results), ASPS comunicado
# «Complications after thigh lift surgery common but usually minor» (1-ene-2015, estudio de Gusenoff en Plast Reconstr Surg) y Sisti y otros (J Cutan Aesthet
# Surg 2015, PMC4728900). Ver _agencia-seo/hechos.md, bloque "Lifting de muslos en Medellín".
_ASPS_MUSL = "https://www.plasticsurgery.org/cosmetic-procedures/thigh-lift"
_ASPS_MUSL_CP = ("https://www.plasticsurgery.org/news/press-releases/"
                 "complications-after-thigh-lift-surgery%E2%80%94common-but-usually-minor-reports-plastic-and-reconstructive-surgery")
_REV_MUSL = "https://pmc.ncbi.nlm.nih.gov/articles/PMC4728900/"
_TABLA_MUSL = ('<div class="tabla-caja rev"><table><thead><tr><th>Lo que hay en tus muslos</th><th>Qué suele hacerse</th><th>Ten en cuenta</th></tr></thead><tbody>'
               '<tr><td>Sobre todo grasa, y la piel conserva buena elasticidad</td>'
               '<td><a href="liposuccion.html">Liposucción</a> sola: la piel se acomoda al nuevo contorno (<a href="%s">ASPS</a>)</td>'
               '<td>No retira piel</td></tr>'
               '<tr><td>Piel floja en la parte alta de la cara interna</td>'
               '<td>Lifting con una incisión mínima, solo en la ingle (<a href="%s/procedure">ASPS</a>)</td>'
               '<td>Es la cicatriz más corta; si tu caso califica te lo dice tu cirujano</td></tr>'
               '<tr><td>Piel floja a lo largo de la cara interna, a veces hasta la rodilla</td>'
               '<td>Lifting con una incisión en la ingle que baja y rodea la parte de atrás del muslo, o que va por la cara interna hasta la rodilla (<a href="%s/procedure">ASPS</a>)</td>'
               '<td>La cicatriz es más larga, y en un estudio de 106 pacientes las complicaciones fueron más frecuentes cuanto más extensa era la cirugía (<a href="%s">ASPS</a>)</td></tr>'
               '<tr><td>Piel que sobra en la cara externa, o en varias zonas tras bajar mucho de peso</td>'
               '<td>Incisión que puede ir de la ingle, rodear la cadera y cruzar la espalda (<a href="%s/procedure">ASPS</a>), o un plan de '
               '<a href="cirugia-post-bariatrica.html">cirugía tras gran pérdida de peso</a> por etapas</td>'
               '<td>Es una cirugía más grande; si hay varias zonas, se ordenan contigo</td></tr>'
               '</tbody></table></div>') % (_ASPS_MUSL, _ASPS_MUSL, _ASPS_MUSL, _ASPS_MUSL_CP, _ASPS_MUSL)
_PRECIO_MUSL = ("No publicamos un precio fijo porque depende de tu caso: cuánta piel hay que retirar y dónde va la incisión, si se suma liposucción u otra "
                "cirugía, la anestesia y el tiempo de quirófano. La valoración presencial en Medellín cuesta $200.000 y, después de ella, recibes por escrito "
                "tu presupuesto, con todo lo que incluye. Te explicamos de qué depende en "
                '<a href="de-que-depende-el-precio-de-una-cirugia-plastica-en-colombia.html">precio de la cirugía plástica en Colombia</a>.')
REFUERZO_FICHA["lifting-de-muslos"] = {
    "intro": ("¿Te sobra piel en la cara interna de los muslos, se te rozan al caminar y el ejercicio no lo arregla? El lifting de muslos, también llamado "
              "cruroplastia, es la cirugía que retira esa piel y la grasa sobrante, a cambio de una cicatriz que empieza en la ingle y, según cuánta piel sobre, "
              "puede bajar por el muslo. En noon Clinic, en Medellín, te valora y te opera el mismo cirujano plástico, el Dr. Fernando Ruiz."),
    "precio_bloque": _PRECIO_MUSL.replace("La valoración presencial en Medellín cuesta $200.000 y, después de ella, recibes",
                                          "Después de la valoración presencial en Medellín recibes"),
    # los plegables "Cuándo basta la lipo…", "Para quién no es…" y "Riesgos…" quedan completos dentro de las 3 secciones nuevas
    "quitar_todo": ["Cuándo basta la lipo y cuándo hace falta más", "Para quién no es, o no todavía", "Riesgos que debes conocer",
                    "Ingle, cara interna o cara externa: dónde va la incisión"],
    "secciones": [
        ("Para quién", "Para quién sí y <em>para quién no</em>", lineas([
            ("Sí: te sobra piel en la cara interna o externa del muslo",
             'Y además tu peso está relativamente estable, tienes buena salud, no fumas, esperas un cambio realista y te comprometes a cuidar tu '
             'alimentación y tu actividad física. Así describe al buen candidato la <a href="%s/candidates">ASPS</a>, la Sociedad Estadounidense de Cirujanos '
             'Plásticos.' % _ASPS_MUSL),
            ("Otra cirugía: es sobre todo grasa y tu piel es firme",
             'Entonces puede bastar la <a href="liposuccion.html">liposucción</a> (<a href="%s">ASPS</a>). La diferencia la ves en la tabla de abajo.' % _ASPS_MUSL),
            ("Por etapas: bajaste mucho de peso y sobra piel en varias zonas",
             'Los muslos pueden ser parte de un plan de <a href="cirugia-post-bariatrica.html">cirugía tras gran pérdida de peso</a>, junto con la '
             '<a href="braquioplastia.html">braquioplastia en Medellín</a> o la <a href="abdominoplastia.html">abdominoplastia</a>. Qué va primero lo decides '
             'con tu cirujano.'),
            ("Todavía no: sigues bajando de peso",
             'Por ejemplo, después de una manga gástrica o un bypass. Primero se estabiliza el peso (<a href="%s/candidates">ASPS</a>); si necesitas ayuda '
             'para lograrlo, en noon está el <a href="manejo-medico-del-peso.html">manejo médico del peso</a>.' % _ASPS_MUSL),
            ("No por ahora: fumas o tienes una condición que dificulta la cicatrización",
             'La <a href="%s/candidates">ASPS</a> describe al buen candidato como alguien que no fuma y no tiene condiciones médicas que dificulten la '
             'cicatrización o aumenten el riesgo de la cirugía.' % _ASPS_MUSL),
            ("No es para ti si esperas que no quede marca",
             'La <a href="%s/results">ASPS</a> aclara que quedan cicatrices visibles.' % _ASPS_MUSL),
        ]) + '<p class="pista rev">Equipo médico de noon. Si no tienes claro en cuál de estos casos estás, para eso es la valoración.</p>',
         "", "", "para-quien"),
        ("Compara", "¿Lipo, lifting corto <em>o lifting completo</em>?", _TABLA_MUSL
         + '<p class="pista rev">Equipo médico de noon. Tu cirujano lo define al examinarte en persona.</p>',
         "", "Cuánta piel te sobra y dónde: con eso se escoge la incisión.", "compara"),
        ("Antes de operarte", "Riesgos <em>y tu decisión</em>", lineas([
            ("Es una cirugía y tiene riesgos",
             'La <a href="%s/safety">ASPS</a> nombra, entre otros: los de la anestesia, sangrado, infección, acumulación de líquido (seroma), muerte de parte de la '
             'grasa (necrosis grasa), trombosis venosa profunda y complicaciones del corazón o los pulmones, mala cicatrización, separación importante de la herida '
             'o pérdida de piel, cambios en la sensibilidad, dolor que persiste, cambio de color o inflamación de la piel, asimetría, cicatrices desfavorables, que '
             'la piel vuelva a aflojarse, puntos que salen a la superficie y la posibilidad de otra cirugía. Antes de decidir te los explicamos uno a uno y firmas '
             'un consentimiento informado.' % _ASPS_MUSL),
            ("Lo que muestran los estudios",
             'Una <a href="%s">revisión publicada en 2015</a> en el Journal of Cutaneous and Aesthetic Surgery reunió 16 estudios con 447 pacientes operados de '
             'lifting de la cara interna del muslo: el 42,7 %% tuvo alguna complicación. Las más frecuentes fueron que la herida se abriera (18,3 %%) y el seroma '
             '(8,1 %%), y no se reportaron complicaciones mayores como trombosis o infección generalizada. En otro estudio, de 106 pacientes que habían bajado mucho de peso, el 68 %% '
             'tuvo alguna complicación: los problemas de la herida fueron frecuentes, pero en su mayoría menores y manejables sin volver '
             'a operar, y el 6 %% necesitó otra cirugía por una complicación (<a href="%s">ASPS</a>).' % (_REV_MUSL, _ASPS_MUSL_CP)),
            ("Pon en la balanza el cambio y los riesgos",
             'Piensa si el cambio que buscas compensa la cicatriz y los riesgos. Lleva anotado a la valoración lo que quieres saber: cuánta piel te sobra, dónde '
             'quedaría tu incisión y qué riesgos pesan más en tu caso.'),
        ], numerar=True) + '<p class="pista rev">Equipo médico de noon. Tu cirujano te explica cuáles pesan más en tu caso.</p>',
         "marfil", "", "conviene-saber"),
    ],
    "fuentes": lineas([
        ('<a href="%s">ASPS: Thigh Lift</a>, <a href="%s/candidates">candidatos</a>, <a href="%s/procedure">procedimiento</a>, <a href="%s/safety">riesgos</a>, '
         '<a href="%s/recovery">recuperación</a> y <a href="%s/results">resultados</a>' % ((_ASPS_MUSL,) * 6), "Consultadas el 28 de diciembre de 2026."),
        ('<a href="%s">ASPS: Complications after thigh lift surgery, common but usually minor</a>' % _ASPS_MUSL_CP,
         "Comunicado del 1 de enero de 2015 sobre el estudio de Gusenoff y otros en Plastic and Reconstructive Surgery. Consultado el 28 de diciembre de 2026."),
        ('<a href="%s">Sisti A. y otros. Complications Associated With Medial Thigh Lift: A Comprehensive Literature Review</a>' % _REV_MUSL,
         "J Cutan Aesthet Surg, 2015. Consultado el 28 de diciembre de 2026."),
    ]),
    "faq": [
        ("¿Cuánto cuesta el lifting de muslos en Medellín?",
         "No hay un precio fijo publicado: el valor depende de cuánta piel se retira, dónde va la incisión, si se suma liposucción u otra cirugía, la anestesia "
         "y el tiempo de quirófano. Lo que sí tiene precio fijo es la valoración presencial en Medellín: $200.000. Después de ella recibes tu presupuesto por "
         'escrito, con todo lo que incluye. Más detalle en <a href="de-que-depende-el-precio-de-una-cirugia-plastica-en-colombia.html">precio de la cirugía '
         'plástica en Colombia</a>.'),
        ("¿Dónde me atienden si quiero operarme los muslos en Medellín?",
         'La valoración y los controles son con el Dr. Fernando Ruiz en noon Clinic, Torre Médica El Tesoro 2, consultorio 1860 (Cra. 25A #1A Sur-45, '
         'El Poblado), de lunes a sábado, de 8 a. m. a 5 p. m.; y la cirugía, en las salas habilitadas de Q2.'),
        ("¿El lifting de muslos y la cruroplastia son lo mismo?",
         'Sí, son la misma cirugía: cruroplastia es el nombre médico. Lo que cambia de una persona a otra es dónde va la incisión, y eso lo ves en la tabla de arriba.'),
    ],
}
# T28c (29-dic-2026): /hifu es la dueña de "hifu medellin" (Search Console, Colombia, 1 a 28-dic-2026: puesto 16,0 con 4 apariciones en esta ficha).
# Código de WhatsApp: NO-HIFU. Sin cifra: noon no publica precio de HIFU ni de la valoración de medicina estética (solo la de cirugía, $200.000).
# Fuentes abiertas el 29-dic-2026 (WebFetch): AAD "Many ways to firm sagging skin"; FDA guía "Focused Ultrasound Stimulator System for Aesthetic Use"
# (vigente 03/23/2018); FDA 510(k) K180623 (PDF leído; la marca no se nombra); ASPS "Say goodbye to turkey neck" (25-nov-2025); ASPS Thread Lift y blog
# "What you need to know about thread lifts" (31-jul-2018); ASPS Facelift (introducción y safety); INVIMA alerta 151-2024: el PDF viejo de app.invima.gov.co
# ahora redirige al listado de alertas, así que se enlaza el PDF nuevo (www.invima.gov.co/alertas-sanitarias/12475/pdf, leído: nombra los ultrasonidos).
# Ver _agencia-seo/hechos.md, bloque "HIFU en Medellín, ficha dueña". "Para quién no es" pasa a "Para quién sí y para quién no"; "Lo que puede hacer y cuándo
# conviene otra opción", a la tabla y su nota; "El equipo y su registro en Colombia", a "Preguntas para hacer antes de tu sesión". Los tiempos de la columna
# "En noon" son los de datos_noon.py (campo "datos" de hifu, radiofrecuencia, hilos-tensores y lifting-facial).
_AAD_HIFU = "https://www.aad.org/public/cosmetic/younger-looking/firm-sagging-skin"
_FDA_HIFU = ("https://www.fda.gov/medical-devices/guidance-documents-medical-devices-and-radiation-emitting-products/"
             "focused-ultrasound-stimulator-system-aesthetic-use-class-ii-special-controls-guidance-industry-and")
_FDA_HIFU_510K = "https://www.accessdata.fda.gov/cdrh_docs/pdf18/k180623.pdf"
_FDA_RF_HIFU = "https://www.fda.gov/medical-devices/aesthetic-cosmetic-devices/non-invasive-body-contouring-technologies"
_ASPS_CUELLO = "https://www.plasticsurgery.org/news/articles/say-goodbye-to-turkey-neck-reclaiming-your-neckline-with-plastic-surgery"
_ASPS_HILOS = "https://www.plasticsurgery.org/cosmetic-procedures/thread-lift"
_ASPS_HILOS_BLOG = "https://www.plasticsurgery.org/news/blog/what-you-need-to-know-about-thread-lifts"
_ASPS_LIFT = "https://www.plasticsurgery.org/cosmetic-procedures/facelift"
_INVIMA_151 = "https://www.invima.gov.co/alertas-sanitarias/12475/pdf"
_INVIMA_CONSULTA = "https://www.invima.gov.co/consulta-registros-sanitarios"
_TABLA_HIFU = ('<div class="tabla-caja rev"><table><thead><tr><th>Opción</th><th>Qué hace, según la fuente</th><th>Su límite</th><th>En noon</th></tr></thead><tbody>'
               '<tr><td>HIFU (ultrasonido focalizado)</td>'
               '<td>Lleva calor a las capas profundas de la piel, y ese calor puede hacer que el cuerpo produzca más colágeno. Con una sesión, la mayoría ve un '
               'levantamiento y una firmeza modestos (<a href="%s">AAD</a>)</td>'
               '<td>Los cambios son temporales (<a href="%s">FDA</a>). Si hay mucha piel suelta, puede no ayudar (<a href="%s">AAD</a>)</td>'
               '<td>1 sesión de 60 a 90 minutos, con refuerzo anual. Sin incapacidad. Efecto progresivo en 2 a 3 meses</td></tr>'
               '<tr><td><a href="radiofrecuencia.html">Radiofrecuencia</a></td>'
               '<td>Un equipo apoyado sobre la piel calienta el tejido de abajo (<a href="%s">AAD</a>)</td>'
               '<td>Con mucha piel caída puede no ayudar (<a href="%s">AAD</a>). No se usa con marcapasos u otro implante activo, con metal bajo la piel ni sobre '
               'tatuajes con tinta que lleva metal (<a href="%s">FDA</a>)</td>'
               '<td>4 a 8 sesiones de 30 a 45 minutos. Sin incapacidad. Efecto progresivo</td></tr>'
               '<tr><td><a href="hilos-tensores.html">Hilos tensores</a></td>'
               '<td>Suturas reabsorbibles con púas que pueden levantar el tejido donde se colocan y estimulan la producción de colágeno (<a href="%s">ASPS</a>)</td>'
               '<td>Encajan mejor en la flacidez leve a moderada que en la severa (<a href="%s">ASPS</a>)</td>'
               '<td>1 sesión de 45 a 60 minutos. Recuperación de 3 a 7 días</td></tr>'
               '<tr><td><a href="lifting-facial.html">Lifting facial y de cuello</a></td>'
               '<td>Es la cirugía que mejora los signos visibles del envejecimiento en la cara y el cuello (<a href="%s">ASPS</a>). Un lifting quirúrgico da los '
               'resultados más marcados (<a href="%s">AAD</a>)</td>'
               '<td>Es una cirugía, con riesgos que la ASPS describe como poco frecuentes, entre ellos los de la anestesia, el sangrado, la infección y la lesión del '
               'nervio facial (<a href="%s/safety">ASPS</a>). Tampoco detiene el envejecimiento (<a href="%s">ASPS</a>)</td>'
               '<td>3 a 5 horas, con anestesia general o sedación. Incapacidad de 2 a 3 semanas. Resultado final en 3 a 6 meses. La hace el cirujano plástico</td></tr>'
               '</tbody></table></div>') % (_AAD_HIFU, _FDA_HIFU, _AAD_HIFU, _AAD_HIFU, _AAD_HIFU, _FDA_RF_HIFU, _ASPS_HILOS, _ASPS_HILOS_BLOG,
                                            _ASPS_LIFT, _AAD_HIFU, _ASPS_LIFT, _ASPS_LIFT)
_PRECIO_HIFU = ("No hay un precio fijo en la web: el valor depende de las zonas que se traten (rostro, papada, cuello) y de lo que defina tu médica al "
                "valorarte. Pídelo por WhatsApp y te respondemos.")
REFUERZO_FICHA["hifu"] = {
    "intro": ("¿Sientes la cara o el cuello un poco más flojos y no quieres operarte? El HIFU es ultrasonido focalizado: calienta capas profundas de la piel, "
              "lo que puede hacer que el cuerpo produzca más colágeno, y, según la <a href=\"%s\">Academia Estadounidense de Dermatología (AAD)</a>, la mayoría ve un levantamiento modesto. "
              "En noon Clinic te lo hace la Dra. Valeria Enciso, médica estética, después de valorarte en persona en Medellín." % _AAD_HIFU),
    "quitar_todo": ["Para quién no es", "Lo que puede hacer y cuándo conviene otra opción", "El equipo y su registro en Colombia"],
    "secciones": [
        ("Para quién", "Para quién sí y <em>para quién no</em>", lineas([
            ("Sí: tu flacidez es poca, en la cara, la papada o el cuello",
             'Según la <a href="%s">AAD</a>, es más probable lograr los mejores resultados si se tiene poca flacidez. Los hábitos que ayudan están más abajo, '
             'en cómo prepararte.' % _AAD_HIFU),
            ("Otra opción: te sobra mucha piel",
             'Con mucha piel suelta, el tensado puede no ayudar (<a href="%s">AAD</a>). Para el cuello, la <a href="%s">ASPS</a> explica que algunos tratamientos sin '
             'cirugía pueden dar cambios sutiles, que son temporales y no igualan la mejoría de la flacidez que logra una cirugía. En ese caso, tu valoración puede llevarte al '
             '<a href="lifting-facial.html">lifting facial y de cuello</a>.' % (_AAD_HIFU, _ASPS_CUELLO)),
            ("Otra opción: lo que te molesta en la papada es grasa",
             'El HIFU trabaja la firmeza. Si es grasa acumulada, se evalúa la <a href="lipopapada.html">lipopapada</a>; también puedes mirar las opciones de '
             '<a href="papada-sin-cirugia.html">papada sin cirugía</a>.'),
            ("No por ahora: estás embarazada o tienes una infección en la piel",
             'Un tratamiento para tensar la piel no es para ti en esos casos, según la <a href="%s">AAD</a>.' % _AAD_HIFU),
            ("No en esa zona: heridas abiertas o lesiones, incluido el acné severo o quístico, o implantes metálicos o activos",
             'La <a href="%s">FDA</a> indica no usar el equipo sobre heridas o lesiones, sobre implantes metálicos ni sobre un dispositivo implantado activo, '
             'como un marcapasos o un desfibrilador.' % _FDA_HIFU),
            ("Antes, cuéntale a tu médica qué medicamentos tomas",
             'La <a href="%s">AAD</a> advierte que el tensado no es para quien toma ciertos medicamentos. Lleva tu lista a la valoración.' % _AAD_HIFU),
        ]) + '<p class="pista rev">Equipo médico de noon. Si no tienes claro en cuál de estos casos estás, para eso es la valoración.</p>', "", "", "para-quien"),
        ("Compara", "¿HIFU, radiofrecuencia, hilos <em>o lifting</em>?", _TABLA_HIFU
         + '<p class="pista rev">Equipo médico de noon. Cada fila resume lo que dice su fuente; los tiempos son los que publica noon. Que una opción aparezca en '
           'la tabla no quiere decir que sea la indicada para ti. Para la flacidez leve también están los <a href="bioestimuladores.html">bioestimuladores</a>. En la '
           'valoración te decimos cuál te conviene.</p>',
         "", "Los cuatro buscan firmeza en la cara y el cuello, con distinta fuerza. Lo que más pesa al elegir es cuánta piel te sobra.", "compara"),
        ("Precio", "¿Cuánto cuesta el HIFU?",
         '<p class="sub rev">%s</p><div class="botones izq rev"><a class="boton lleno" href="%s" target="_blank" rel="noopener">Pedir el valor por WhatsApp</a>'
         '<a class="boton" href="formas-de-pago.html">Cómo se paga</a></div>' % (
             _PRECIO_HIFU, "https://wa.me/" + WHATSAPP + "?text=" + quote(MENSAJE_WA_VALOR % "una sesión de HIFU")), "marfil", "", "precio"),
        ("Antes de tu sesión", "Preguntas para hacer <em>antes de tu sesión</em>", lineas([
            ("¿El equipo tiene registro sanitario del INVIMA?",
             'En Colombia, la aparatología estética necesita registro sanitario o permiso de comercialización del INVIMA. En la '
             '<a href="%s">alerta 151 de 2024</a>, el instituto advirtió sobre equipos de uso estético, entre ellos ultrasonidos, que se venden por internet sin ese '
             'registro. Pide el número y verifícalo tú en la <a href="%s">consulta pública del INVIMA</a>.' % (_INVIMA_151, _INVIMA_CONSULTA)),
            ("¿El equipo deja ver la profundidad?",
             'Hay equipos de HIFU con imagen de ultrasonido para ver las capas de la piel y confirmar la profundidad del tratamiento, por ejemplo para no llegar al '
             'hueso, como consta en una <a href="%s">autorización de la FDA</a>. Qué profundidad y qué zonas se tratan lo define tu médica en la valoración, '
             'según tu piel.' % _FDA_HIFU_510K),
            ("¿Quién me lo aplica?",
             'Entre los riesgos de estos equipos, la <a href="%s">FDA</a> nombra la lesión por calor, la lesión en los ojos y los errores de uso. En noon lo hace '
             'la <a href="especialistas.html#valeria-enciso">Dra. Valeria Enciso</a>.' % _FDA_HIFU),
            ("¿Cuántas sesiones voy a necesitar y cuánto dura?",
             'En noon se plantea 1 sesión con un refuerzo anual. Pregunta por qué te proponen ese plan y cuándo tocaría repetir: '
             'el efecto es temporal, según la <a href="%s">FDA</a>.' % _FDA_HIFU),
        ], numerar=True) + '<p class="pista rev">Esta lista te sirve para elegir dónde hacerte el HIFU, sea en noon o en otro lugar.</p>', "", "", "seguro"),
    ],
    "fuentes": lineas([
        ('<a href="%s">AAD: Many ways to firm sagging skin</a>' % _AAD_HIFU,
         "Academia Estadounidense de Dermatología. Consultada el 29 de diciembre de 2026."),
        ('<a href="%s">FDA: Focused Ultrasound Stimulator System for Aesthetic Use, Class II Special Controls Guidance</a> y <a href="%s">resumen 510(k) K180623</a>'
         % (_FDA_HIFU, _FDA_HIFU_510K),
         "Agencia de Alimentos y Medicamentos de EE. UU. Guía con contenido vigente al 23 de marzo de 2018; autorización del 4 de mayo de 2018. Consultadas el 29 de diciembre de 2026."),
        ('<a href="%s">FDA: Non-Invasive Body Contouring Technologies</a>' % _FDA_RF_HIFU,
         "Sección de radiofrecuencia. Consultada el 29 de diciembre de 2026."),
        ('<a href="%s">ASPS: Say goodbye to turkey neck</a>, <a href="%s">Thread Lift</a>, <a href="%s">What you need to know about thread lifts</a>, '
         '<a href="%s">Facelift</a> y <a href="%s/safety">riesgos del lifting</a>' % (_ASPS_CUELLO, _ASPS_HILOS, _ASPS_HILOS_BLOG, _ASPS_LIFT, _ASPS_LIFT),
         "Sociedad Estadounidense de Cirujanos Plásticos. Consultadas el 29 de diciembre de 2026."),
        ('<a href="%s">INVIMA: alerta sanitaria 151-2024</a> y <a href="%s">consulta de registros sanitarios</a>' % (_INVIMA_151, _INVIMA_CONSULTA),
         "Instituto Nacional de Vigilancia de Medicamentos y Alimentos, 5 de junio de 2024. Consultadas el 29 de diciembre de 2026."),
    ]),
    "faq": [
        ("¿Cuánto cuesta el HIFU en Medellín?",
         'Cambia según las zonas (rostro, papada, cuello) y lo que defina tu médica al valorarte, así que '
         'lo damos por WhatsApp; tu plan te lo entrega la Dra. Valeria Enciso en la valoración. En <a href="formas-de-pago.html">formas de pago</a> ves cómo se paga.'),
        ("¿Quién hace el HIFU en noon y dónde?",
         'La <a href="especialistas.html#valeria-enciso">Dra. Valeria Enciso</a>, médica estética de noon. Ella te valora en persona y te hace la sesión '
         'en noon Clinic, en la Torre Médica El Tesoro 2, consultorio 1860 (Cra. 25A #1A Sur-45, El Poblado, Medellín). Atendemos de lunes a sábado, de 8 a. m. '
         'a 5 p. m., y la cita se agenda por WhatsApp.'),
    ],
}
# T55 (1-ene-2027): /rinoplastia es la dueña de "rinoplastia en Medellín" (Search Console, Colombia, 2 a 29-dic-2026: "rinoplastia medellin" puesto 7,0 pero
# con la página en inglés /rhinoplasty-and-chin-surgery-medellin; /rinoplastia en el puesto 80-115 para "rinoplastia medellin", "rinoplastia ultrasonica
# medellin" (19 apariciones, 86,6), "cirugia de nariz ultrasonica medellin", "rinoplastia ultrasonica precio medellin", "rinoplastia rionegro" (20, 45,5) y
# "rinoplastia ultrasonica hombres medellin"). Código: NO-RINO.
# Sin precio de rinoplastia: noon no publica cifra (promos/rinoplastia dice «Precio según tu caso» y es noindex; los USD 7.637 de hechos.md son el honorario
# promedio del cirujano en EE. UU. según la ASPS, no un precio de noon). Solo la valoración de $200.000, que sí está publicada.
# Rinoplastia ultrasónica (piezoeléctrica): se explica con 3 revisiones de estudios, sin decir que noon la hace (no está en hechos.md ni en la web):
# la técnica la define el cirujano en la valoración. Rionegro: noon no publica cirugía en Rionegro; la respuesta dice que todo es en Medellín.
# Sin ReTHUS (decisión 15-dic). Fuentes abiertas el 1-ene-2027 (WebFetch): ASPS Rhinoplasty (candidates), ASPS blog cosmetic vs functional, ASPS artículo
# de rinoplastia en hombres (18-abr-2025), Safia y otros (J Clin Med 2024, PMC11242129), Khajuria y otros (PRS Global Open 2022, PMC9699654) y Kisel y otros
# (Aesthetic Plast Surg 2022, PMC10229687). Ver _agencia-seo/hechos.md, bloque "Rinoplastia en Medellín (T55)".
_ASPS_RINO = "https://www.plasticsurgery.org/cosmetic-procedures/rhinoplasty"
_ASPS_RINO_FUN = "https://www.plasticsurgery.org/news/blog/two-types-of-rhinoplasty-explained-cosmetic-vs-functional"
_ASPS_RINO_LIQ = "https://www.plasticsurgery.org/news/articles/the-nonsurgical-nose-job-an-in-depth-examination-of-liquid-rhinoplasty"
_ASPS_RINO_HOM = "https://www.plasticsurgery.org/news/articles/understanding-the-key-difference-in-rhinoplasty-for-men-and-women"
_ASPS_RINO_MENTON = "https://www.plasticsurgery.org/cosmetic-procedures/chin-surgery"
_PIEZO_2024 = "https://pmc.ncbi.nlm.nih.gov/articles/PMC11242129/"
_PIEZO_PRS = "https://pmc.ncbi.nlm.nih.gov/articles/PMC9699654/"
_PIEZO_APS = "https://pmc.ncbi.nlm.nih.gov/articles/PMC10229687/"
_TABLA_RINO = ('<div class="tabla-caja rev"><table><thead><tr><th>Opción</th><th>Qué cambia</th><th>Qué no cambia</th><th>Cómo se hace</th><th>Recuperación de guía</th></tr></thead><tbody>'
               '<tr><td>Rinoplastia</td>'
               '<td>La forma, el tamaño o la proporción de la nariz: la giba, la punta, el ancho del dorso, las fosas nasales (<a href="%s">ASPS</a>)</td>'
               '<td>No deja una nariz perfectamente simétrica: toda cara tiene algo de asimetría (<a href="%s">ASPS</a>)</td>'
               '<td>Cirugía de 2 a 3 horas con anestesia general, en salas de cirugía habilitadas (Q2)</td>'
               '<td>10 a 15 días de incapacidad; resultado final hasta 12 meses</td></tr>'
               '<tr><td>Septoplastia</td>'
               '<td>Endereza el tabique para respirar mejor (<a href="%s">ASPS</a>)</td>'
               '<td>En principio, la forma: se hace para respirar mejor, aunque a veces corregir lo de adentro también se nota afuera (<a href="%s">ASPS</a>)</td>'
               '<td>Cirugía; tu cirujano te dice si tu caso es solo el tabique</td>'
               '<td>Te la da tu cirujano según tu caso</td></tr>'
               '<tr><td>Rinoseptoplastia</td>'
               '<td>Las dos cosas en la misma cirugía: la forma de la nariz y el tabique</td>'
               '<td>Lo mismo que la rinoplastia</td>'
               '<td>Cirugía con anestesia general, como la rinoplastia</td>'
               '<td>Tu cirujano confirma si suma días a los de la rinoplastia</td></tr>'
               '<tr><td><a href="rinomodelacion.html">Rinomodelación con ácido hialurónico</a></td>'
               '<td>Suma volumen: disimula una giba pequeña o mejora el contorno de la punta (<a href="%s">ASPS</a>)</td>'
               '<td>No reduce la nariz, no le quita nada y no mejora la respiración (<a href="%s">ASPS</a>)</td>'
               '<td>Sin cirugía: 1 sesión de 30 a 60 minutos, con la médica estética</td>'
               '<td>Inflamación leve de 2 a 5 días; el efecto es temporal</td></tr>'
               '</tbody></table></div>') % (_ASPS_RINO, _ASPS_RINO, _ASPS_RINO_FUN, _ASPS_RINO_FUN, _ASPS_RINO_LIQ, _ASPS_RINO_LIQ)
_PRECIO_RINO = ("No publicamos un precio fijo porque depende de tu caso: qué tanto hay que cambiar en la nariz, si hace falta corregir el tabique "
                "(rinoseptoplastia), si se suma otra cirugía como la mentoplastia, la técnica que defina tu cirujano, la anestesia y el tiempo de quirófano. "
                "La valoración presencial en Medellín cuesta $200.000 y, después de ella, recibes por escrito tu presupuesto, con todo lo que incluye. "
                'Te explicamos de qué depende en <a href="de-que-depende-el-precio-de-una-cirugia-plastica-en-colombia.html">precio de la cirugía plástica en Colombia</a>.')
REFUERZO_FICHA["rinoplastia"] = {
    "intro": ("¿Quieres cambiar tu nariz o respirar mejor? La rinoplastia cambia su forma, su tamaño o su proporción y, "
              "si el tabique desviado te dificulta respirar, puede sumar una septoplastia. En noon Clinic, en Medellín, te valora y te opera el mismo cirujano "
              "plástico, el Dr. Fernando Ruiz. Todo empieza con una valoración presencial."),
    "precio_bloque": _PRECIO_RINO.replace("La valoración presencial en Medellín cuesta $200.000 y, después de ella, recibes",
                                          "Después de la valoración presencial en Medellín recibes"),
    # los plegables "Cuándo conviene otra opción" y "Para quién no es…" quedan completos dentro de "Para quién" y de la tabla
    "quitar_todo": ["Cuándo conviene otra opción", "Para quién no es, o no todavía"],
    "secciones": [
        ("Para quién", "Para quién sí y <em>para quién no</em>", lineas([
            ("Sí: te molesta cómo se ve tu nariz frente al resto de tu cara",
             'Una giba en el dorso, una punta ancha, caída o bulbosa, fosas nasales anchas o una nariz asimétrica. Y además tu cara ya terminó de crecer, tienes '
             'buena salud, no fumas y esperas un cambio realista. Así describe al buen candidato la <a href="%s/candidates">ASPS</a>, la Sociedad Estadounidense '
             'de Cirujanos Plásticos.' % _ASPS_RINO),
            ("Sí, y además respiras mal por el tabique",
             'El tabique se puede enderezar en la misma cirugía: eso es la rinoseptoplastia. En la tabla de abajo ves en qué se diferencia de la septoplastia '
             '(<a href="%s">ASPS</a>).' % _ASPS_RINO_FUN),
            ("Otra opción: quieres un cambio pequeño y sin cirugía",
             'La <a href="rinomodelacion.html">rinomodelación con ácido hialurónico</a> solo suma volumen: no reduce la nariz ni mejora la respiración '
             '(<a href="%s">ASPS</a>).' % _ASPS_RINO_LIQ),
            ("Otra opción: el problema también es el mentón",
             'Un mentón pequeño puede hacer ver la nariz más grande (<a href="%s">ASPS</a>). Ahí se evalúa la '
             '<a href="rinoplastia-y-mentoplastia.html">rinoplastia y mentoplastia</a> en la misma cirugía.' % _ASPS_RINO_MENTON),
            ("Todavía no: tu cara sigue creciendo",
             'Primero tiene que haber terminado el crecimiento de la cara, como pide la ASPS. Eso lo revisa tu cirujano.'),
            ("No por ahora: fumas y no lo vas a dejar, o tu salud todavía no lo permite",
             '<a href="seguridad.html">Si tus exámenes no están en regla, la cirugía se aplaza</a>.'),
            ("No es para ti si esperas una nariz idéntica a una foto",
             'La <a href="%s">ASPS</a> recuerda que toda cara tiene algo de asimetría, así que el resultado puede no ser simétrico del todo.' % _ASPS_RINO),
        ]) + '<p class="pista rev">Equipo médico de noon. Si no tienes claro en cuál de estos casos estás, para eso es la valoración.</p>',
         "", "", "para-quien"),
        ("Técnica", "¿Rinoplastia <em>ultrasónica</em>?",
         '<p class="sub rev">La rinoplastia ultrasónica, también llamada piezoeléctrica o «piezo», es la misma rinoplastia con un cambio: el hueso de '
         'la nariz se corta con un instrumento que vibra con ultrasonido, en lugar de limas y osteotomos (una especie de cincel). Una revisión de '
         'estudios la describe como «una técnica que usa vibraciones ultrasónicas para cortar hueso» (<a href="%s">Safia y otros, 2024</a>).</p>'
         % _PIEZO_2024
         + lineas([
             ("Lo que dicen los estudios",
              'Esa revisión, publicada en 2024 en el Journal of Clinical Medicine, reunió 12 ensayos clínicos. Con ultrasonido hubo menos inflamación (a los 2 y '
              'a los 7 días), menos morados (a los 2, 4 y 7 días) y menos dolor que con la técnica convencional. El tiempo de cirugía no fue distinto de forma '
              'significativa (<a href="%s">Safia y otros</a>). Otra revisión, de 2022 en Plastic and Reconstructive Surgery Global Open, con 10 estudios y 554 '
              'pacientes, encontró algo parecido (<a href="%s">Khajuria y otros</a>).' % (_PIEZO_2024, _PIEZO_PRS)),
             ("Lo que todavía no se sabe",
              'Los mismos autores advierten que la certeza de la evidencia es baja, que la inflamación y los morados se midieron de forma subjetiva y que '
              'faltan estudios a largo plazo (<a href="%s">Safia y otros</a>). La revisión de 2022 califica su apoyo de «débil, por evidencia de baja calidad». '
              'Tampoco puede decir si la ventaja se mantiene a mediano o largo plazo: en general, los pacientes se siguieron solo en los primeros días '
              '(<a href="%s">Khajuria y otros</a>). Una tercera revisión suma desventajas reportadas: más tiempo de cirugía cuando el cirujano tiene poca '
              'experiencia con la técnica y un equipo más costoso (<a href="%s">Kisel y otros, 2022</a>).' % (_PIEZO_2024, _PIEZO_PRS, _PIEZO_APS)),
             ("Qué significa para ti",
              'Menos inflamación y menos morados los primeros días no es lo mismo que «sin morados», y ninguno de estos estudios mide si la nariz queda mejor. '
              'Si te interesa esta técnica, pregúntala en la valoración. Al examinar tu nariz, el Dr. Fernando Ruiz define si hace falta trabajar el hueso, '
              'con qué instrumentos y si la cirugía es abierta o cerrada.'),
         ], numerar=True) + '<p class="pista rev">Equipo médico de noon. La técnica se escoge según tu nariz.</p>',
         "marfil", "", "ultrasonica"),
        ("Compara", "¿Rinoplastia, septoplastia <em>o rinomodelación</em>?", _TABLA_RINO
         + '<p class="pista rev">Equipo médico de noon. Son tiempos de guía de las fichas de noon; los exactos te los da tu cirujano en la valoración.</p>',
         "", "Cuatro nombres que se confunden. Lo que cambia y lo que no con cada uno.", "compara"),
    ],
    "fuentes": lineas([
        ('<a href="%s">ASPS: Rhinoplasty</a>, <a href="%s/candidates">candidatos</a>, <a href="%s/procedure">procedimiento</a>, <a href="%s/safety">riesgos</a> '
         'y <a href="%s/recovery">recuperación</a>' % ((_ASPS_RINO,) * 5), "Sociedad Estadounidense de Cirujanos Plásticos. Candidatos reabierta el 1 de enero de 2027."),
        ('<a href="%s">ASPS: Two types of rhinoplasty explained: cosmetic vs functional</a>' % _ASPS_RINO_FUN,
         "Laura Gowen, MD, 23 de julio de 2019. Consultada el 1 de enero de 2027."),
        ('<a href="%s">ASPS: Understanding the key difference in rhinoplasty for men and women</a>' % _ASPS_RINO_HOM,
         "Ariel Frankeny, 18 de abril de 2025. Consultada el 1 de enero de 2027."),
        ('<a href="%s">ASPS: The nonsurgical nose job</a> y <a href="%s">Chin Surgery</a>' % (_ASPS_RINO_LIQ, _ASPS_RINO_MENTON),
         "Consultadas en octubre de 2026."),
        ('<a href="%s">Safia A. y otros. Is Piezosurgery Associated with Improved Patient Outcomes Compared to Conventional Osteotomy in Rhinoplasty? '
         'A Systematic Review and Meta-Analysis of RCTs</a>' % _PIEZO_2024, "J Clin Med, 2024. Consultada el 1 de enero de 2027."),
        ('<a href="%s">Khajuria A. y otros. Piezoelectric Osteotomy versus Conventional Osteotomy in Rhinoplasty: A Systematic Review and Meta-analysis</a>' % _PIEZO_PRS,
         "Plast Reconstr Surg Glob Open, 2022. Consultada el 1 de enero de 2027."),
        ('<a href="%s">Kisel J. y otros. A Comparison Between Piezosurgery and Conventional Osteotomies in Rhinoplasty on Post-Operative Oedema and '
         'Ecchymosis: A Systematic Review</a>' % _PIEZO_APS, "Aesthetic Plast Surg, 2022. Consultada el 1 de enero de 2027."),
    ]),
    "faq": [
        ("¿Cuánto cuesta una rinoplastia en Medellín?",
         "No hay un precio fijo publicado: depende de qué tanto hay que cambiar en la nariz, si hace falta corregir el tabique, si se suma otra cirugía como la "
         "mentoplastia, la técnica, la anestesia y el tiempo de quirófano. "
         "Lo que sí tiene precio fijo es la valoración presencial en Medellín: $200.000. Después de ella recibes tu presupuesto por escrito, con "
         'todo lo que incluye. Más detalle en <a href="de-que-depende-el-precio-de-una-cirugia-plastica-en-colombia.html">precio de la cirugía plástica en Colombia</a>.'),
        ("¿En noon hacen rinoplastia ultrasónica?",
         'Pregúntaselo al Dr. Fernando Ruiz en la valoración: al examinar tu nariz define si hace falta trabajar el hueso y con qué instrumentos. '
         'Las revisiones de estudios sugieren menos inflamación y menos morados los primeros días con '
         'esa técnica, pero con evidencia de baja calidad y sin datos a largo plazo (<a href="%s">Khajuria y otros</a>). Lo explicamos arriba, en '
         '<a href="#ultrasonica">rinoplastia ultrasónica</a>.' % _PIEZO_PRS),
        ("¿La rinoplastia en hombres es diferente?",
         'En un artículo de la <a href="%s">ASPS</a>, el cirujano plástico Richard Reish explica que los hombres suelen buscar una nariz relativamente más recta, '
         'no tan definida como la de una mujer, y que se les siga viendo masculina. Suelen tener la piel de la punta más gruesa, y la inflamación les dura más. '
         'Además, sus pacientes hombres le hablan a menudo de fracturas de nariz previas, y los problemas para respirar antes de operarse son algo más comunes. '
         'Si es tu caso, cuéntalo en la valoración.' % _ASPS_RINO_HOM),
        ("Vivo en Rionegro o en el Oriente antioqueño, ¿dónde me atienden?",
         'En Medellín. La valoración y los controles son con el Dr. Fernando Ruiz en noon Clinic, Torre Médica El Tesoro 2, consultorio 1860 (Cra. 25A #1A Sur-45, '
         'El Poblado), de lunes a sábado, de 8 a. m. a 5 p. m.; la cirugía, en las salas de cirugía habilitadas de Q2. Para el día de la cirugía, deja listo '
         'desde antes quién te lleva, quién te recoge y quién se queda contigo al menos la primera noche, como pide la <a href="%s/preparation">ASPS</a>.' % _ASPS_RINO),
    ],
}
for _s, _r in REFUERZO_FICHA.items():
    _p = CX_N.get(_s) or TR_N[_s]  # 16-dic-2026: también fichas de medicina estética
    _p["faq_nuevas"] = list(_p.get("faq_nuevas", [])) + _r["faq"]
    _p.update({k: v for k, v in _r.items() if k not in ("faq", "quitar_todo")})
    if _r.get("quitar_todo"):
        _p["todo"] = [t for t in _p.get("todo", []) if t[0] not in _r["quitar_todo"]]
# T29b: /mommy-makeover le pasa a /mamoplastia-de-aumento el enlace "aumento de senos en Medellín" (aquí y no en datos_noon.py, para no cambiar la huella ?v=).
CX_N["mommy-makeover"]["todo"] = [(h, t.replace('Senos con poco volumen: <a href="mamoplastia-de-aumento.html">aumento con implantes</a>.',
                                                 'Senos con poco volumen: <a href="mamoplastia-de-aumento.html">aumento de senos en Medellín</a>, con implantes.'))
                                  for h, t in CX_N["mommy-makeover"]["todo"]]
# T29c (18-dic-2026): 4 fichas de rostro le pasan a /bichectomia el enlace "bichectomía en Medellín" (aquí y no en datos_noon*.py, para no cambiar la huella ?v=).
def _enlace_bich(slug, campo, viejo, nuevo):
    _x = CX_N[slug]
    _hecho = [(a, b.replace(viejo, nuevo)) for a, b in _x[campo]]
    assert _hecho != _x[campo], "T29c: no se encontró el texto en %s" % slug
    _x[campo] = _hecho
_enlace_bich("lipopapada", "faq_nuevas", "para afinar el tercio medio del rostro. En la valoración se mira de dónde viene lo que te molesta.",
             'para afinar el tercio medio del rostro. Si el volumen está en los cachetes, mira la <a href="bichectomia.html">bichectomía en Medellín</a>. '
             'En la valoración se mira de dónde viene lo que te molesta.')
_enlace_bich("mentoplastia", "todo", '<li>Si lo que te molesta es la nariz, se evalúa la <a href="rinoplastia.html">rinoplastia</a>',
             '<li>Si lo que te molesta son las mejillas llenas, se evalúa la <a href="bichectomia.html">bichectomía en Medellín</a>, que no es para todas las caras.</li>'
             '<li>Si lo que te molesta es la nariz, se evalúa la <a href="rinoplastia.html">rinoplastia</a>')
_enlace_bich("lifting-facial", "todo", 'Si conviene combinarlos en la misma cirugía lo decide tu cirujano.',
             'La <a href="https://www.plasticsurgery.org/cosmetic-procedures/buccal-fat-removal/procedure">ASPS</a> explica también que a veces la grasa de las '
             'mejillas (bolsa de Bichat) se retira durante un lifting, sin incisión dentro de la boca; si eso es lo que buscas, mira la '
             '<a href="bichectomia.html">bichectomía en Medellín</a>. Si conviene combinarlos en la misma cirugía lo decide tu cirujano.')
_enlace_bich("rinoplastia-y-mentoplastia", "faq_nuevas", "Se puede evaluar, pero no es un paquete fijo. La bichectomía afina las mejillas",
             'Se puede evaluar, pero no es un paquete fijo. La <a href="bichectomia.html">bichectomía en Medellín</a> afina las mejillas')
# T29d (21-dic-2026): fichas hermanas le pasan a /mentoplastia el enlace "mentoplastia en Medellín" (aquí y no en datos_noon*.py, para no cambiar la huella ?v=).
# /rinoplastia-y-mentoplastia ya lo tenía (ver_tambien "¿Solo te molesta el mentón? Mentoplastia en Medellín"); su título no se toca.
def _cambiar(dic, slug, campo, viejo, nuevo):
    _x = dic[slug]
    _hecho = [tuple(b.replace(viejo, nuevo) if isinstance(b, str) else b for b in it) for it in _x[campo]]
    assert _hecho != [tuple(it) for it in _x[campo]], "T29d: no se encontró el texto en %s" % slug
    _x[campo] = _hecho
_cambiar(TR_N, "menton-y-mandibula-con-acido-hialuronico", "ver_tambien",
         "¿Buscas un cambio en la estructura del mentón?",
         "¿Buscas un cambio en la estructura del mentón? La mentoplastia es la cirugía; el ácido hialurónico es otra opción, sin cirugía.")
_cambiar(TR_N, "menton-y-mandibula-con-acido-hialuronico", "ver_tambien", "Conoce la mentoplastia", "Mentoplastia en Medellín")
_cambiar(TR_N, "menton-y-mandibula-con-acido-hialuronico", "todo",
         'La <a href="mentoplastia.html">mentoplastia</a> es otra cosa: una cirugía de 1 a 2 horas que cambia la estructura,',
         'La <a href="mentoplastia.html">mentoplastia</a> es otra cosa: es la cirugía del mentón, y el relleno es la opción sin cirugía. La cirugía dura de 1 a 2 horas, cambia la estructura')
_cambiar(CX_N, "lipopapada", "todo",
         'Por eso la lipopapada se combina a menudo con la <a href="mentoplastia.html">mentoplastia</a>,',
         'Por eso la lipopapada se combina a menudo con la cirugía del mentón (mira la <a href="mentoplastia.html">mentoplastia en Medellín</a>),')
# La pregunta vieja "¿Se puede hacer sin cirugía?" de /mentoplastia: con fuente y con el enlace a la ficha del relleno.
CX_N["mentoplastia"]["faq"] = [(q, 'En algunos casos, sí. La <a href="%s">ASPS</a> explica que el cirujano puede proponer un relleno como alternativa, con un efecto '
                                   'que dura menos, y la <a href="%s">FDA</a> explica que algunos rellenos el cuerpo los absorbe con el tiempo. En noon es el '
                                   '<a href="menton-y-mandibula-con-acido-hialuronico.html">mentón con ácido hialurónico</a>, con la médica estética. El relleno '
                                   'suma volumen: para reducir un mentón que sobresale, el camino es la cirugía.' % (_ASPS_MENT, _FDA_RELLENO))
                               if q == "¿Se puede hacer sin cirugía?" else (q, r) for q, r in CX_N["mentoplastia"]["faq"]]
# T29e (22-dic-2026): fichas hermanas le pasan a /braquioplastia el enlace "braquioplastia en Medellín" (aquí y no en datos_noon*.py, para no cambiar la huella ?v=).
_cambiar(CX_N, "liposuccion", "todo",
         '<li>Si cuelga piel en brazos o muslos: <a href="braquioplastia.html">braquioplastia</a> o',
         '<li>Si cuelga piel en brazos o muslos: <a href="braquioplastia.html">braquioplastia en Medellín</a> (brazos) o')
# (28-dic-2026, T29i: ese plegable de /lifting-de-muslos se quitó; el enlace «braquioplastia en Medellín» va ahora en su sección «Para quién».)
_cambiar(CX_N, "cirugia-post-bariatrica", "todo",
         '<li>Los brazos, con una <a href="braquioplastia.html">braquioplastia</a>.</li>',
         '<li>Los brazos, con una <a href="braquioplastia.html">braquioplastia en Medellín</a>.</li>')
# La pregunta de precio de /braquioplastia (datos_noon_seo.py, _PRESUPUESTO) suma el valor publicado de la valoración; sin cifra de la cirugía.
_cambiar(CX_N, "braquioplastia", "faq_nuevas",
         "Por eso no publicamos un precio fijo: después de la valoración presencial en Medellín recibes",
         "Por eso no publicamos un precio fijo: la valoración presencial en Medellín cuesta $200.000 y, después de ella, recibes")
# La pregunta vieja "¿Se puede hacer solo con lipo?" de /braquioplastia: con fuente y con el enlace a la ficha de liposucción.
CX_N["braquioplastia"]["faq"] = [(q, 'A veces. Si sobra poca piel y es de buena calidad, la <a href="liposuccion.html">liposucción</a> sola suele bastar; si sobra piel, '
                                     'la lipo sola puede quedarse corta e incluso, en algunas personas, hacer que la flacidez se vea peor. Así lo explican cirujanos '
                                     'plásticos en un <a href="%s">artículo de la ASPS</a>. Lo define tu cirujano al examinarte.' % _ASPS_BRAQ_LIPO)
                                 if q == "¿Se puede hacer solo con lipo?" else (q, r) for q, r in CX_N["braquioplastia"]["faq"]]
# T29f: la pregunta vieja "¿Afecta la sensibilidad?" de /labioplastia decía "La técnica cuida la sensibilidad" sin fuente; ahora dice lo que dicen el NHS y la ASPS.
CX_N["labioplastia"]["faq"] = [(q, 'Puede. El <a href="%s">NHS</a> incluye la disminución de la sensibilidad genital entre las posibles complicaciones, y si también se '
                                   'reduce el capuchón del clítoris, la <a href="%s/clitoral-hood-reduction">ASPS</a> suma el daño de nervios. En la valoración tu '
                                   'cirujano te dice cuánto pesa este riesgo en tu caso.' % (_NHS_LABP, _ASPS_GEN))
                               if q == "¿Afecta la sensibilidad?" else (q, r) for q, r in CX_N["labioplastia"]["faq"]]
# T29f (verificador 23-dic): el paso "Semanas 2 a 4: relaciones y ejercicio según indicación" de datos_noon.py chocaba con la ASPS (relaciones a las 4-6 semanas)
# y el NHS (al menos 4 semanas sin relaciones, 4-6 sin actividad física). Se sobrescribe solo para /labioplastia, sin tocar datos_noon.py.
CX_N["labioplastia"]["recuperacion"] = [("Semana 1", "Inflamación y cuidados locales."),
                                        ("Semanas 2 a 4", "Regreso gradual a tu rutina; todavía sin relaciones ni ejercicio."),
                                        ("Mes 1 a 3", "Relaciones y ejercicio cuando tu cirujano lo autorice, en general no antes de 4 a 6 semanas. Resultado final.")]
# T28d (24-dic-2026): el plegable "Cómo prepararte y cuidados después" de /microagujas repetía lo del cartucho, que ahora va en "Preguntas para hacer antes de tu sesión".
_cambiar(TR_N, "microagujas", "todo",
         ' La <a href="https://www.fda.gov/consumers/consumer-updates/microneedling-devices-getting-point-benefits-risks-and-safety">FDA</a> sugiere preguntar si usan un cartucho de agujas nuevo para cada paciente y cada sesión.',
         '')
# T28d (Inspector, 1.ª vuelta): la FDA no nombra el cuello; y "Cómo prepararte" ya no repite lo que pide "Antes, cuéntale a tu médica".
_cambiar(TR_N, "microagujas", "todo",
         'las arrugas del rostro y el cuello y las cicatrices de cirugía en el abdomen',
         'las arrugas de la cara y las cicatrices en el abdomen')
_cambiar(TR_N, "microagujas", "todo",
         'Cuéntale a tu médica qué medicamentos tomas, sobre todo anticoagulantes o aspirina, si tienes alergia a la anestesia tópica y si te suele salir herpes labial. ',
         'Si te suele salir herpes labial, díselo a tu médica. ')
# T28c (29-dic-2026): /radiofrecuencia y /lifting-facial le pasan a /hifu el enlace "HIFU en Medellín" (aquí y no en datos_noon.py, para no cambiar la huella ?v=).
_cambiar(TR_N, "radiofrecuencia", "todo",
         'Tensar rostro y cuello con otra tecnología: <a href="hifu.html">HIFU</a>.',
         'Tensar rostro y cuello con otra tecnología: <a href="hifu.html">HIFU en Medellín</a>, con ultrasonido focalizado.')
_cambiar(CX_N, "lifting-facial", "todo",
         'o el <a href="hifu.html">HIFU</a>, aunque la ASPS aclara',
         'o el <a href="hifu.html">HIFU en Medellín</a>, aunque la ASPS aclara')
# T29h (25-dic-2026): /mastopexia le pasa a /mastopexia-con-implantes el enlace "mastopexia con implantes en Medellín" (aquí y no en datos_noon.py,
# para no cambiar la huella ?v=), y la ficha con implantes enlaza la sin implantes a su propia página.
_cambiar(CX_N, "mastopexia", "todo",
         "Por eso, si además quieres volumen, se puede combinar con implantes.",
         'Por eso, si además quieres volumen, se puede combinar con implantes: es la <a href="mastopexia-con-implantes.html">mastopexia con implantes en Medellín</a>.')
_cambiar(CX_N, "mastopexia-con-implantes", "todo",
         'puede bastar la <a href="mastopexia.html">mastopexia</a> sin implantes.',
         'puede bastar la <a href="mastopexia-sin-implantes.html">mastopexia sin implantes</a>.')
# T35 (26-dic-2026): sin «bótox» en títulos, encabezados ni preguntas de la ficha (REGLAS §2.4, Res. 1896/2023). Se deja la explicación de que Botox® es una
# marca y el nombre de la guía de la FDA (es su nombre oficial). Aquí y no en datos_noon.py, para no cambiar la huella ?v= de toda la web.
_cambiar(TR_N, "toxina-botulinica", "todo", "Bótox y toxina botulínica: cuál es la diferencia", "Toxina botulínica y nombres de marca: cuál es la diferencia")
_cambiar(TR_N, "toxina-botulinica", "faq_nuevas", "¿Me puedo aplicar bótox si estoy embarazada o lactando?", "¿Me puedo aplicar toxina botulínica si estoy embarazada o lactando?")
_cambiar(TR_N, "toxina-botulinica", "faq_nuevas", "¿Cuántas unidades de bótox necesito?", "¿Cuántas unidades de toxina botulínica necesito?")
_cambiar(TR_N, "toxina-botulinica", "faq_nuevas", "¿Cómo sé que el bótox que me aplican es original?", "¿Cómo sé que la toxina botulínica que me aplican es original?")
# T29g (26-dic-2026): la pregunta de precio de /ginecomastia (datos_noon_seo.py, _PRESUPUESTO) dice de qué depende en esta cirugía y suma el valor publicado
# de la valoración; sin cifra de la cirugía. Y 3 fichas hermanas le pasan el enlace "ginecomastia en Medellín" (aquí y no en datos_noon*.py, para no cambiar la huella ?v=).
CX_N["ginecomastia"]["faq_nuevas"] = [(q, _PRECIO_GINE if q == "¿Cuánto cuesta la cirugía de ginecomastia en Medellín?" else r)
                                      for q, r in CX_N["ginecomastia"]["faq_nuevas"]]
assert sum(r == _PRECIO_GINE for q, r in CX_N["ginecomastia"]["faq_nuevas"]) == 1, "T29g: no se encontró la pregunta de precio de ginecomastia"
_cambiar(CX_N, "mamoplastia-de-reduccion", "todo",
         'Eres hombre y te molesta el volumen del pecho: lo que se valora es la cirugía de <a href="ginecomastia.html">ginecomastia</a>.',
         'Eres hombre y te molesta el volumen del pecho: lo que se valora es la cirugía de <a href="ginecomastia.html">ginecomastia en Medellín</a>.')
_cambiar(TR_N, "nutricion", "todo",
         'Si en un hombre el pecho crece por la glándula: <a href="ginecomastia.html">ginecomastia</a>.',
         'Si en un hombre el pecho crece por la glándula: la cirugía de <a href="ginecomastia.html">ginecomastia en Medellín</a>.')
_cambiar(CX_N, "liposuccion", "todo",
         '<li>Si es una zona puntual y prefieres no operarte: <a href="criolipolisis.html">criolipólisis</a>.</li>',
         '<li>Si es una zona puntual y prefieres no operarte: <a href="criolipolisis.html">criolipólisis</a>.</li>'
         '<li>Si eres hombre y el volumen está en el pecho: <a href="ginecomastia.html">ginecomastia en Medellín</a>. Cuando es sobre todo grasa puede bastar la '
         'liposucción; si hay que retirar tejido de la glándula, se quita cortándolo, lo que se llama escisión (<a href="https://www.plasticsurgery.org/cosmetic-procedures/gynecomastia-surgery/procedure">ASPS</a>).</li>')
# T29g (26-dic-2026): lo que pidió el Inspector en la ficha de ginecomastia (frases viejas de datos_noon.py sin fuente o que sonaban a resultado
# permanente, y el cuidado después que ahora repetía la sección nueva). Aquí y no en datos_noon.py, para no cambiar la huella ?v=.
_cambiar(CX_N, "ginecomastia", "faq_nuevas",
         "explica que la sustancia que la causa hay que suspenderla antes de operarte; los esteroides y algunos suplementos, además, pueden aumentar el sangrado. Para conservar el resultado hay que mantenerse lejos de esa sustancia.",
         "explica que, si la causa es un suplemento, un medicamento o una droga, hay que suspenderlo antes de operarte. Para conservar el resultado hay que mantenerse libre de esa sustancia.")
_cambiar(CX_N, "ginecomastia", "faq",
         "El tejido retirado no vuelve, pero cambios de peso o ciertos medicamentos pueden influir.",
         'Puede volver si se mantiene lo que la causó. Para conservar el resultado, la <a href="https://www.plasticsurgery.org/cosmetic-procedures/gynecomastia-surgery/recovery">ASPS</a> '
         'explica que hay que estar libre del medicamento o la sustancia que la produjo, incluidos los esteroides, y mantener un peso estable.')
_cambiar(CX_N, "ginecomastia", "todo",
         "Después usas el chaleco de compresión, que ayuda a reducir la inflamación, y a veces un drenaje delgado temporal. Recibes indicaciones para cuidar la herida y el drenaje, y vienes a tus controles. Si sientes falta de aire, dolor en el pecho o latidos irregulares, busca atención médica de inmediato.",
         "Después recibes indicaciones para cuidar la herida y vienes a tus controles.")
# T29i (28-dic-2026): fichas hermanas le pasan a /lifting-de-muslos el enlace "lifting de muslos en Medellín" (aquí y no en datos_noon*.py, para no cambiar la huella ?v=).
_cambiar(CX_N, "liposuccion", "todo",
         '(brazos) o <a href="lifting-de-muslos.html">lifting de muslos</a>',
         '(brazos) o <a href="lifting-de-muslos.html">lifting de muslos en Medellín</a>')
_cambiar(CX_N, "cirugia-post-bariatrica", "todo",
         '<li>La cara interna de los muslos, con un <a href="lifting-de-muslos.html">lifting de muslos</a>.</li>',
         '<li>La cara interna de los muslos, con un <a href="lifting-de-muslos.html">lifting de muslos en Medellín</a>.</li>')
# T55 (1-ene-2027): /rinoplastia-y-mentoplastia le pasa a /rinoplastia el enlace "rinoplastia en Medellín" (aquí y no en datos_noon*.py, para no cambiar la huella ?v=).
_cambiar(CX_N, "rinoplastia-y-mentoplastia", "ver_tambien", "Conoce la rinoplastia", "Rinoplastia en Medellín")
# T29b: la ficha de aumento de senos muestra el precio de fin de año; la respuesta de precio ya no dice "no publicamos un precio fijo" (sin cifra aquí).
CX_N["mamoplastia-de-aumento"]["faq_nuevas"] = [(q, r.replace("Por eso no publicamos un precio fijo: después de la valoración presencial en Medellín recibes un presupuesto por escrito con todo lo que incluye.",
                                                              "Después de la valoración presencial en Medellín recibes por escrito tu presupuesto final, con todo lo que incluye.")
                                                 if q.startswith("¿Cuánto cuesta") else r) for q, r in CX_N["mamoplastia-de-aumento"]["faq_nuevas"]]

for c in CIRUGIAS_NOON:
    cat_n, cat_d, f = CAT_CX[c["cat"]]
    f = FONDO_ITEM[c["slug"]]
    d = c["datos"]
    otras = [x for x in CIRUGIAS_NOON if x["cat"] == c["cat"] and x["slug"] != c["slug"]]
    msj = "Hola, quiero agendar mi valoración para %s en noon Clinic." % c["nombre"].lower()
    pagina(c["slug"] + ".html", c["nombre"], c["corto"],
           hero(f, "Cirugía plástica · " + cat_n, c.get("h1") or c["nombre"] + " en <em>Medellín</em>", c.get("intro") or c["corto"], "alto", accion_hero(c, True, "Dr. Fernando Ruiz", msj))
           + datos_barra([("Duración", d[0]), ("Anestesia", d[1]), ("Incapacidad aprox.", d[2]), ("Resultado final", d[3])])
           + subnav([("que-es", "Qué es"), ("para-ti", "Para ti")] + [(x[5], x[0]) for x in c.get("secciones", [])] + [("recuperacion", "Recuperación")] + ([("todo", "Antes de decidir")] if c.get("todo") else []) + [("precio", "Precio"), ("especialista", "Especialista"), ("preguntas", "Preguntas")])
           + corto_cx(c)
           + frase("El procedimiento", c["que_es"][0], c["que_es"][1] if len(c["que_es"]) > 1 else "", "media", sid="que-es")
           + seccion("Es para ti si", "Lo que buscas", lineas([(x,) for x in c["ideal"]]) + '<p class="pista rev">La indicación final la da tu cirujano en la valoración.</p>' + ver_tambien(c), sid="para-ti")
           + "".join(seccion(*x) for x in c.get("secciones", []))
           + seccion("Recuperación", "Paso a paso", linea_tiempo(c["recuperacion"]) + '<p class="pista rev">Tiempos de guía. Tu cirujano te da los exactos.</p>', sid="recuperacion")
           + todo_sobre(c)
           + bloque_precio(c)
           + bloque_especialista("cirugia", c.get("texto_especialista") or "Tu valoración de %s es con el especialista que te opera." % c["nombre"].lower())
           + seccion("Preguntas", "Sobre " + c["nombre"].lower(), faq([("", q, r, []) for q, r in preguntas_cx(c)]) + '<a class="enlace rev" href="preguntas-frecuentes.html">Todas las preguntas</a>' + ACTUALIZADO, "marfil", sid="preguntas")
           + (seccion("Fuentes", "Fuentes", c["fuentes"], sid="fuentes") if c.get("fuentes") else "")  # T29b (17-dic-2026)
           + G.bloque_lecturas(G.de_procedimiento(GUIAS, c["slug"]), "Blog", "Lecturas <em>relacionadas</em>.", sid="lecturas")
           + (seccion("También en " + cat_n.lower(), "Otras cirugías", catalogo(otras, "cx")) if otras else "")
           + cierre(c["nombre"], c.get("cierre_txt", "Todo empieza con tu valoración presencial en Medellín: te decimos si es para ti y recibes tu plan por escrito."),
                    '<a class="boton lleno" href="valoracion.html?cx=%s">Agendar mi valoración</a><a class="boton" href="%s" target="_blank" rel="noopener">Escribir por WhatsApp</a>' % (c["slug"], wa(msj)), fondo=f)
           + barra_cta(c["nombre"], "Valoración con " + ESPECIALISTAS[0]["nombre"], c["slug"], msj),
           esquema=esquema_ficha(c, cat_n, "cirugia-plastica", "Cirugía plástica", "MedicalProcedure", preguntas_cx(c)), og_tipo="website", alterna=FE.en_de(c["slug"]), tema=G.minus(c["nombre"]))

# ================================================================ MEDICINA ESTÉTICA (hub)
FILA_CRIO = ('<li class="rev" data-q="criolipolisis criolipólisis crio frio frío congelar grasa localizada abdomen flancos papada brazos muslos sin cirugia">'
             '<a href="criolipolisis.html" data-img="%s"><b>Criolipólisis</b><span class="c">Grasa localizada que se elimina con frío, sin cirugía ni incapacidad.</span>'
             '<span class="m">1 a 3 sesiones por zona · Sin incapacidad</span><span class="fl" aria-hidden="true">→</span></a></li>') % img("seda-noche")
bloques_me = ""
for k, n, d, f in CATEGORIAS_ME:
    lista = [t for t in TRATAMIENTOS if t["cat"] == k]
    cat_html = catalogo(lista, "me")
    if k == "tecnologias":  # la landing de criolipólisis no está en el catálogo: se suma como una fila más
        cat_html = cat_html.replace("</ul>", FILA_CRIO + "</ul>")
    bloques_me += '<section class="sec cat-bloque" id="%s"><div class="sec-in"><header class="sec-cab"><p class="ceja rev">Medicina estética</p><h2 class="rev">%s</h2><p class="sub rev">%s</p></header><div class="sec-cuerpo">%s</div></div></section>' % (k, n, d, cat_html)
# T28a (15-dic-2026): /medicina-estetica para "medicina estética en Medellín": para quién sí y para quién no, cada dato con su fuente.
_FDA_RELLENOS = "https://www.fda.gov/medical-devices/aesthetic-cosmetic-devices/dermal-fillers-soft-tissue-fillers"
_AAD_FIRMEZA = "https://www.aad.org/public/cosmetic/younger-looking/firm-sagging-skin"
PARA_QUIEN_ME = lineas([
    ("Sí: buscas un cambio sutil, sin cirugía",
     'Suavizar líneas de expresión, devolver volumen o mejorar la calidad de tu piel. La <a href="https://www.plasticsurgery.org/cosmetic-procedures/botulinum-toxin">ASPS</a> '
     'explica que la toxina botulínica reduce de forma temporal las líneas finas, y la <a href="https://www.fda.gov/consumers/articulos-para-el-consumidor-en-espanol/que-hacer-y-que-no-hacer-con-los-rellenos-dermicos-para-las-arrugas-los-labios-y-otras-partes">FDA</a>, '
     'la agencia de salud de EE. UU., recuerda que el ácido hialurónico es un relleno temporal.'),
    ("Sí: estás sana, no fumas y esperas resultados realistas",
     'Es el perfil que describe la <a href="https://www.plasticsurgery.org/cosmetic-procedures/dermal-fillers/candidates">ASPS</a> para los rellenos. Si buscas tensar la piel, '
     'la <a href="%s">AAD</a> dice que el resultado es mejor si mantienes un peso saludable, te proteges del sol y la flacidez es poca.' % _AAD_FIRMEZA),
    ("No por ahora: estás embarazada o lactando",
     'La <a href="%s">FDA</a> aclara que no se conoce la seguridad de los rellenos en esa etapa, y la '
     '<a href="https://www.aad.org/public/cosmetic/wrinkles/botulinum-toxin-preparation">AAD</a> pide contarle al médico si hay embarazo antes de la toxina botulínica.' % _FDA_RELLENOS),
    ("No por ahora: tienes la piel inflamada o con infección en la zona",
     'Según la <a href="%s">FDA</a>, el relleno se aplaza hasta controlar la inflamación.' % _FDA_RELLENOS),
    ("Otra opción: lo que te molesta es mucha piel suelta",
     'La <a href="%s">AAD</a> advierte que el tensado sin cirugía puede no servir, y la '
     '<a href="https://www.plasticsurgery.org/news/articles/say-goodbye-to-turkey-neck-reclaiming-your-neckline-with-plastic-surgery">ASPS</a> explica que los tratamientos '
     'no invasivos dan resultados sutiles que no igualan a la cirugía. En ese caso te valora el <a href="especialistas.html#fernando-ruiz">Dr. Fernando Ruiz</a>, cirujano plástico.' % _AAD_FIRMEZA),
    ("Siempre: con médico y producto con registro",
     'Los <a href="https://www.cdc.gov/botulism/prevention/botulinum-toxin-injections.html">CDC</a> piden que la toxina botulínica la aplique un profesional de la salud '
     'con licencia y que el producto venga de una fuente autorizada; en Colombia, el <a href="https://www.invima.gov.co/alertas-sanitarias/botulinum-toxin-type-a-cosmetic">INVIMA</a> '
     'pide verificar el registro sanitario antes de usarlo.'),
])
pagina("medicina-estetica.html", "Medicina estética", "Medicina estética en noon Clinic: toxina botulínica, ácido hialurónico, bioestimuladores, piel, láser, HIFU y bienestar.",
       hero("seda-champan", "Medicina estética", "Medicina estética<br>en <em>Medellín</em>.",
            "Tratamientos médicos sin cirugía para el rostro, la piel y el cuerpo, con la Dra. Valeria Enciso. Son para ti si buscas un cambio sutil; "
            "si lo que quieres corregir pide cirugía, te lo decimos.", "alto",
            '<div class="botones izq rev"><a class="boton lleno" href="%s" target="_blank" rel="noopener">Quiero mi valoración</a></div>' % wa())
       + en_corto("Medicina estética, <em>en corto</em>.",
                  "En noon Clinic, en Medellín, los tratamientos de medicina estética los valora y los hace la Dra. Valeria Enciso, médica estética: %d tratamientos "
                  "sin cirugía (inyectables, piel, tecnologías y bienestar), además de criolipólisis. Atiende en la %s. Cada tratamiento empieza con "
                  "una valoración para definir qué necesita tu piel y qué no; si un tratamiento no tiene sentido para ti, te lo decimos." % (len(TRATAMIENTOS), SEDE_CORTA))
       + seccion("Para quién", "Para quién sí y <em>para quién no</em>.", PARA_QUIEN_ME
                 + '<p class="pista rev">Equipo médico de noon. La indicación final la da tu médica en la valoración.</p>', sid="para-quien")
       + filtro_hub(CATEGORIAS_ME, "Busca un tratamiento: toxina botulínica, manchas, láser…")
       + cinta([t["nombre"] for t in TRATAMIENTOS], "suave")
       + bloques_me
       + bloque_especialista("estetica", "Cada tratamiento empieza con una valoración para definir qué necesita tu piel y qué no.")
       + G.lista_madre(GUIAS, "medicina-estetica.html", "Guías de medicina estética", "Para leer <em>antes de decidir</em>.")
       + cierre(fondo="seda-champan"), alterna=FE.HUB_ME if FE.FICHAS_EN else None)

# ================================================================ UNA PÁGINA POR TRATAMIENTO
for t in TRATAMIENTOS:
    cat_n, cat_d, f = CAT_ME[t["cat"]]
    f = FONDO_ITEM[t["slug"]]
    d = t["datos"]
    otras = [x for x in TRATAMIENTOS if x["cat"] == t["cat"] and x["slug"] != t["slug"]]
    msj = "Hola, quiero agendar una valoración para %s en noon Clinic." % t["nombre"].lower()
    pagina(t["slug"] + ".html", t["nombre"], t["corto"],
           hero(f, "Medicina estética · " + cat_n, t.get("h1") or t["nombre"] + " en <em>Medellín</em>", t.get("intro") or t["corto"], "medio", accion_hero(t, False, "Dra. Valeria Enciso", msj))
           + datos_barra([("Sesiones", d[0]), ("Duración", d[1]), ("Recuperación", d[2]), ("Resultado", d[3])])
           + subnav([("que-es", "Qué es"), ("para-ti", "Indicado para")] + ([("test", "¿Soy candidata?")] if t["slug"] in TESTS_CANDIDATA else []) + [(x[5], x[0]) for x in t.get("secciones", [])] + [("especialista", "Especialista"), ("preguntas", "Preguntas")])
           + corto_me(t)
           + frase("El tratamiento", t["que_es"][0], t["que_es"][1] if len(t["que_es"]) > 1 else "", "media", sid="que-es")
           + seccion("Indicado para", "Lo que buscas", lineas([(x,) for x in t["ideal"]]) + '<p class="pista rev">La indicación final la da tu médica en la valoración.</p>' + ver_tambien(t), sid="para-ti")
           + test_candidata(t["slug"], G.minus(t["nombre"]))
           + "".join(seccion(*x) for x in t.get("secciones", []))
           + bloque_especialista("estetica", "Tu valoración y tu tratamiento de %s los realiza la médica estética de noon." % t["nombre"].lower())
           + todo_sobre(t)
           + seccion("Preguntas", "Sobre " + t["nombre"].lower(), faq([("", q, r, []) for q, r in list(t["faq"]) + list(t.get("faq_nuevas", []))]) + ACTUALIZADO, "marfil", sid="preguntas")
           + (seccion("Fuentes", "Fuentes", t["fuentes"], sid="fuentes") if t.get("fuentes") else "")  # T28d (24-dic-2026)
           + G.bloque_lecturas(G.de_procedimiento(GUIAS, t["slug"], relleno=False), "Blog", "Lecturas <em>relacionadas</em>.", sid="lecturas")
           + (seccion("También en " + cat_n.lower(), "Otros tratamientos", catalogo(otras, "me")) if otras else "")
           + cierre(t["nombre"], t.get("cierre_txt", "Agenda tu valoración en Medellín y armamos contigo el plan que tu piel necesita."),
                    '<a class="boton lleno" href="valoracion.html?cx=%s">Agendar mi valoración</a><a class="boton" href="%s" target="_blank" rel="noopener">Escribir por WhatsApp</a>' % (t["slug"], wa(msj)), fondo=f)
           + barra_cta(t["nombre"], "Valoración con " + ESPECIALISTAS[1]["nombre"], t["slug"], msj),
           esquema=esquema_ficha(t, cat_n, "medicina-estetica", "Medicina estética", "MedicalProcedure"), og_tipo="website", alterna=FE.en_de(t["slug"]), tema=G.minus(t["nombre"]))

# ================================================================ ABOUT (inglés): ficha de datos de noon para pacientes extranjeros y buscadores con IA
NOMBRE_EN = {
    "blefaroplastia": "Eyelid surgery (blepharoplasty)", "rinoplastia": "Rhinoplasty (nose surgery)", "lifting-facial": "Facelift and neck lift",
    "bichectomia": "Buccal fat removal", "mentoplastia": "Chin surgery (mentoplasty)", "otoplastia": "Ear surgery (otoplasty)",
    "lipopapada": "Chin and neck liposuction", "mamoplastia-de-aumento": "Breast augmentation", "mastopexia": "Breast lift",
    "mamoplastia-de-reduccion": "Breast reduction", "recambio-de-implantes": "Breast implant exchange or removal", "ginecomastia": "Gynecomastia surgery",
    "liposuccion": "Liposuction", "lipotransferencia-glutea": "Brazilian butt lift (BBL, fat transfer)", "abdominoplastia": "Tummy tuck (abdominoplasty)",
    "mini-abdominoplastia": "Mini tummy tuck", "braquioplastia": "Arm lift", "lifting-de-muslos": "Thigh lift",
    "cirugia-post-bariatrica": "Body contouring after major weight loss", "mommy-makeover": "Mommy makeover", "labioplastia": "Labiaplasty",
    "toxina-botulinica": "Botulinum toxin", "acido-hialuronico": "Hyaluronic acid fillers", "bioestimuladores": "Collagen biostimulators",
    "hilos-tensores": "Thread lift", "skinboosters": "Skin boosters", "plasma-rico-en-plaquetas": "Platelet-rich plasma (PRP)",
    "peelings": "Chemical peels", "microagujas": "Microneedling", "limpieza-facial-medica": "Medical facial", "manchas-y-melasma": "Dark spots and melasma",
    "laser": "Laser skin treatments", "depilacion-laser": "Laser hair removal", "hifu": "HIFU", "radiofrecuencia": "Radiofrequency skin tightening",
    "tratamientos-corporales": "Body treatments", "sueroterapia": "IV therapy", "manejo-medico-del-peso": "Medical weight management", "nutricion": "Nutrition",
}
NOMBRE_EN['lipo-360'] = 'Lipo 360'
NOMBRE_EN['lipoabdominoplastia-con-transferencia-glutea'] = 'Tummy Tuck and BBL'
NOMBRE_EN['rinoplastia-y-mentoplastia'] = 'Rhinoplasty and Chin Surgery'
NOMBRE_EN['mastopexia-con-implantes'] = 'Breast Lift with Implants'
NOMBRE_EN['mastopexia-sin-implantes'] = 'Breast Lift Without Implants'
NOMBRE_EN['labios-con-acido-hialuronico'] = 'Lip filler'
NOMBRE_EN['ojeras-con-acido-hialuronico'] = 'Under-eye filler'
NOMBRE_EN['rinomodelacion'] = 'Nonsurgical rhinoplasty'
NOMBRE_EN['menton-y-mandibula-con-acido-hialuronico'] = 'Chin and jawline filler'
NOMBRE_EN['papada-sin-cirugia'] = 'Nonsurgical double chin treatment'
TEL_VISIBLE = "+57 302 249 1937"
DATOS_EN = [
    ("Where", "Torre Médica El Tesoro 2, office 1860, Cra. 25A #1A Sur-45, El Poblado, Medellín, Antioquia, Colombia."),
    ("Hours", "Monday to Saturday, 8 a.m. to 5 p.m. (Colombia time)."),
    ("Specialists", "Dr. Fernando Ruiz, plastic surgeon, and Dra. Valeria Enciso, aesthetic physician."),
    ("Where surgery happens", "In licensed operating rooms (Q2), never in a doctor's office. Pre-op tests are mandatory."),
    ("First step", "An in-person consultation in Medellín with the specialist who would treat you. WhatsApp is for questions and booking, not for diagnosis."),
    ("Once you are back home", "Follow-up by WhatsApp or video call. It does not replace the in-person check-ups your specialist sets before you fly."),
    ("Prices", "Not published online: you get a written plan and quote after your consultation."),
    ("Contact", 'WhatsApp and phone <a href="%s" target="_blank" rel="noopener">%s</a>' % ("https://wa.me/" + WHATSAPP + "?text=" + quote(MENSAJE_WA), TEL_VISIBLE)),
]


def lista_en(slugs):
    return '<ul class="lineas">%s</ul>' % "".join(('<li class="rev"><b><a href="%s">%s</a></b></li>' % (FE.en_de(s), NOMBRE_EN[s])) if FE.en_de(s) else
                                                 ('<li class="rev"><b><a href="%s.html" hreflang="es">%s</a></b></li>' % (s, NOMBRE_EN[s])) for s in slugs)


pagina("about-noon-clinic.html", "Plastic surgery clinic in Medellín, Colombia",
       "noon Clinic is a plastic surgery and aesthetic medicine clinic in Medellín, Colombia. Surgery in licensed operating rooms. WhatsApp " + TEL_VISIBLE + ".",
       hero("seda-noche", "About noon Clinic", "Plastic surgery in <em>Medellín</em>, Colombia.",
            "A plastic surgery and aesthetic medicine clinic for patients from Colombia and abroad. WhatsApp " + TEL_VISIBLE + ".", "medio")
       + en_corto("noon Clinic, <em>in short</em>.",
                  "noon Clinic is a plastic surgery and aesthetic medicine clinic in El Poblado, Medellín, Colombia. Its two doctors are Dr. Fernando Ruiz, "
                  "plastic surgeon, who sees and operates on surgical patients, and Dra. Valeria Enciso, aesthetic physician, who provides the non-surgical "
                  "treatments. Everything starts with an in-person consultation and a written plan.", ceja="In short")
       + seccion("Quick facts", "noon Clinic <em>at a glance</em>.", lineas(DATOS_EN) + '<a class="enlace rev" href="why-noon-clinic.html">Why patients choose noon</a>')
       + seccion("Plastic surgery", "Surgical <em>procedures</em>.", lista_en([c["slug"] for c in CIRUGIAS_NOON]) + ('' if FE.FICHAS_EN else '<p class="pista rev">Procedure pages are in Spanish.</p>'), "marfil")
       + seccion("Aesthetic medicine", "Non-surgical <em>treatments</em>.", lista_en([t["slug"] for t in TRATAMIENTOS]) + '<p class="pista rev">Also: <a href="criolipolisis.html" hreflang="es">cryolipolysis (fat freezing)</a>%s.</p>' % (" (page in Spanish)" if FE.FICHAS_EN else ". Treatment pages are in Spanish"))
       + seccion("Traveling for surgery", "Plan your <em>trip</em>.", lineas([
           ('<a href="plastic-surgery-medellin.html">Plastic surgery in Medellín, Colombia</a>', "The complete guide for international patients: doctors, procedures, trip, stay, safety and cost."),
           ('<a href="plastic-surgery-in-colombia-facts-and-figures.html">Plastic surgery in Colombia: 2026 facts and figures</a>', "ISAPS, Migración Colombia and ASPS figures, each with its source."),
           ('<a href="international-patients.html">International patients</a>', "How a trip to Medellín for surgery works, step by step."),
           ('<a href="plastic-surgery-in-medellin-from-aruba-and-curacao.html">Plastic surgery in Medellín from Aruba and Curaçao</a>', "Nonstop from Aruba, usually one connection from Curaçao: dates, stay and who operates."),
           ('<a href="is-it-safe-to-get-plastic-surgery-in-colombia.html">Is it safe to get plastic surgery in Colombia?</a>', "What to check before you choose a clinic."),
           ('<a href="how-to-choose-a-plastic-surgeon-in-medellin.html">How to choose a plastic surgeon in Medellín</a>', "Credentials, operating rooms and red flags."),
           ('<a href="how-long-to-stay-in-colombia-after-plastic-surgery.html">How long to stay after surgery</a>', "Recovery time before you fly home."),
           ('<a href="red-flags-medical-tourism-plastic-surgery.html">Red flags in medical tourism</a>', "Warning signs before you book surgery abroad."),
           ('<a href="plastic-surgery-in-colombia-cost-what-the-price-depends-on.html">What the price of plastic surgery in Colombia depends on</a>', "What a written quote should include."),
           ('<a href="where-to-stay-in-medellin-to-recover-after-surgery.html">Where to stay in Medellín to recover</a>', "Choosing a place for your first days after surgery."),
           ('<a href="what-to-pack-for-plastic-surgery-in-colombia.html">What to pack for surgery in Colombia</a>', "A short list for your trip."),
           ('<a href="when-can-i-fly-after-liposuction.html">When can I fly after liposuction?</a>', "Your surgeon clears you to fly; here is what that depends on."),
           ('<a href="guides.html">All guides</a>', "")]), "marfil")
       + cierre("Talk to <em>us</em>", "Message us on WhatsApp at " + TEL_VISIBLE + " and we will plan your consultation, procedure and follow-up dates with you.",
                '<a class="boton lleno" href="%s" target="_blank" rel="noopener">WhatsApp %s</a>' % (wa(), TEL_VISIBLE), fondo="seda-oscura", nota=NOTA_WA_EN),
       lang="en", foto="seda-noche", og_tipo="website", alterna="que-es-noon-clinic.html",
       esquema=[{"@context": "https://schema.org", "@type": "AboutPage", "url": DOMINIO + "/about-noon-clinic", "inLanguage": "en-US",
                 "about": {"@id": DOMINIO + "/#clinica"}, "mainEntity": {"@id": DOMINIO + "/#clinica"}}],
       etiquetas={"seccion": "internacional", "tipo": "about"})


# ================================================================ ESPECIALISTAS
# Plan orgánico del 13-nov-2026: /especialistas es de las pocas páginas que Google ya muestra en primera página (por la marca) y no
# enlazaba ninguna ficha. Van las 10 en seguimiento (_agencia-seo/seguimiento-fichas.md), con el texto de la búsqueda.
FICHAS_ESPECIALISTAS = [(x, n, "Con %s. %s" % ("el Dr. Fernando Ruiz" if x in CX_N else "la Dra. Valeria Enciso", (CX_N.get(x) or TR_N[x])["corto"])) for x, n in [
    ("liposuccion", "Liposucción en Medellín"), ("abdominoplastia", "Abdominoplastia en Medellín"),
    ("mamoplastia-de-aumento", "Mamoplastia de aumento en Medellín"), ("mastopexia-sin-implantes", "Mastopexia sin implantes en Medellín"),
    ("lipotransferencia-glutea", "Lipotransferencia glútea en Medellín"), ("mentoplastia", "Mentoplastia en Medellín"),
    ("rinoplastia-y-mentoplastia", "Mentoplastia y rinoplastia en la misma cirugía"), ("otoplastia", "Otoplastia en Medellín"),
    ("braquioplastia", "Braquioplastia en Medellín"), ("nutricion", "Nutrición personalizada en Medellín")]]
# Noche IA 29-nov-2026: lo que hace cada especialista, con frases que ya están publicadas en las fichas, en /seguridad y en
# /por-que-noon (sin formación, registros ni años de experiencia: eso espera la confirmación de Laura).
DETALLE_ESP = {
    "fernando-ruiz": ["Valora y opera las %d cirugías plásticas de noon Clinic: rostro, senos, contorno corporal, combinadas e íntima." % len(CIRUGIAS_NOON),
                      "Te valora y te opera el mismo especialista, que te acompaña desde la primera consulta hasta el alta.",
                      "Opera solo en salas de cirugía habilitadas (%s), nunca en un consultorio, y con exámenes previos obligatorios." % SEDE_QX],
    "valeria-enciso": ["Valora y hace los %d tratamientos de medicina estética de noon Clinic: inyectables, piel, tecnologías y bienestar, y criolipólisis." % len(TRATAMIENTOS),
                       "Cada tratamiento empieza con una valoración para definir qué necesita tu piel y qué no.",
                       "Tratamientos médicos no quirúrgicos: resultados naturales, con criterio clínico."],
}
FAQ_ESP = [
    ("¿Quién es el cirujano plástico de noon Clinic?",
     "El Dr. Fernando Ruiz, cirujano plástico de noon Clinic en Medellín. Valora y opera las cirugías plásticas de la clínica (rostro, senos, contorno corporal, "
     "combinadas e íntima). Es el mismo especialista desde la primera consulta hasta el alta, y opera solo en salas de cirugía habilitadas (%s), nunca en un consultorio." % SEDE_QX),
    ("¿Quién hace los tratamientos de medicina estética?",
     "La Dra. Valeria Enciso, médica estética de noon Clinic. Valora y hace los tratamientos sin cirugía: toxina botulínica, ácido hialurónico, bioestimuladores, "
     "hilos, piel, láser, HIFU, radiofrecuencia, bienestar y criolipólisis. Cada tratamiento empieza con una valoración para definir qué necesita tu piel y qué no."),
    ("¿Dónde atienden los especialistas de noon Clinic?",
     "En la Torre Médica El Tesoro 2, consultorio 1860, Cra. 25A #1A Sur-45, El Poblado, Medellín, de lunes a sábado de 8 a. m. a 5 p. m. "
     "Las valoraciones son presenciales; las cirugías se hacen en salas de cirugía habilitadas (%s). Por WhatsApp resolvemos dudas y agendamos." % SEDE_QX),
    ("¿Puedo escoger con qué especialista me valoro?",
     "La valoración es con el especialista del área: el Dr. Fernando Ruiz si lo que buscas es una cirugía, y la Dra. Valeria Enciso si es un tratamiento de medicina "
     "estética. Si no sabes cuál te conviene, escríbenos por WhatsApp con lo que quieres mejorar y te orientamos para agendar con quien corresponde."),
]
VALERIA_PRINCIPAL = DOMINIO + "/especialistas#valeria-enciso"   # 12-dic-2026: su ficha en noon (noon y The Skin Haus son empresas distintas; no se enlazan)


def persona_ld(e):
    """Médico de noon como Person (+ IndividualPhysician el cirujano: el médico como persona, no el consultorio). Solo lo publicado:
    nombre, rol, foto, sede, teléfono y lo que hace; sin registros, formación ni años. 7-dic-2026: tipo de médico, especialidad
    (solo cirugía plástica, que es una especialidad de schema.org), practicesAt, dirección y ciudad, para las búsquedas por nombre."""
    cx = e["area"] == "cirugia"  # 7-dic-2026: solo el Dr. Fernando Ruiz se refuerza; la Dra. Valeria queda como estaba (decide Laura)
    return {"@type": TIPO_MEDICO if cx else "Person", "@id": DOMINIO + "/especialistas#" + e["slug"], "name": e["nombre"], "jobTitle": e["rol"],
            "url": DOMINIO + "/especialistas#" + e["slug"], "worksFor": {"@id": DOMINIO + "/#clinica"},
            **({"practicesAt": {"@id": DOMINIO + "/#clinica"}, "medicalSpecialty": "https://schema.org/PlasticSurgery", "address": CLINICA_LD["address"],
                "telephone": TELEFONO, "areaServed": {"@type": "City", "name": "Medellín"}} if cx else {}),
            "description": "%s de noon Clinic en Medellín. %s" % (e["rol"], " ".join(DETALLE_ESP.get(e["slug"], [])[:1])),
            "workLocation": {"@type": "Place", "name": "noon Clinic · Torre Médica El Tesoro 2, consultorio 1860", "address": CLINICA_LD["address"]},
            "knowsAbout": [x["nombre"] for x in (CIRUGIAS_NOON if e["area"] == "cirugia" else TRATAMIENTOS)],
            **({"image": DOMINIO + "/" + "assets/equipo/%s.jpg" % e["slug"]} if os.path.exists(os.path.join(AQUI, "assets", "equipo", e["slug"] + ".jpg")) else {}),
            # 12-dic-2026: su página principal es su ficha en noon y sameAs solo sus perfiles personales (Laura, 11-dic: noon y The Skin Haus son empresas distintas).
            **({"mainEntityOfPage": DOMINIO + "/especialistas", "sameAs": ["https://www.instagram.com/dra.valeriaenciso/"]} if not cx else {})}


def lo_que_hace(e):
    """7-dic-2026: cada cirugía enlazada desde la ficha del Dr. Fernando Ruiz (y cada ficha de cirugía enlaza de vuelta a él)."""
    if e["area"] != "cirugia":
        return ""  # la Dra. Valeria queda como estaba
    return ('<p class="pista">Cirugías que valora y opera: %s.</p>' % ", ".join('<a href="%s.html">%s</a>' % (c["slug"], c["nombre"]) for c in CIRUGIAS_NOON)
            + '<p class="pista">También recibe pacientes de fuera de Colombia: <a href="cirugia-plastica-en-medellin-desde-aruba-y-curazao.html">cirugía plástica en Medellín desde Aruba y Curazao</a>.</p>')


fichas = ""
for i, e in enumerate(ESPECIALISTAS):
    area = ("cirugia-plastica.html", "Ver cirugías") if e["area"] == "cirugia" else ("medicina-estetica.html", "Ver tratamientos")
    fichas += '''<section class="esp-ficha%s" id="%s"><figure class="rev">%s</figure><div class="texto rev">
  <p class="ceja">%s</p><h2>%s</h2><p class="sub">%s</p>%s%s
  <div class="botones izq"><a class="boton lleno" href="%s" target="_blank" rel="noopener">Agendar con %s</a><a class="boton" href="%s">%s</a></div>
</div></section>''' % (" inv" if i % 2 else "", e["slug"], foto_esp(e), e["rol"], e["nombre"], e["bio"], lineas([(x,) for x in (e["detalle"] or DETALLE_ESP.get(e["slug"], []))]) if (e["detalle"] or DETALLE_ESP.get(e["slug"])) else "",
                       lo_que_hace(e), wa("Hola, quiero agendar una valoración con %s en noon Clinic." % e["nombre"]), e["nombre"].split()[0] + " " + e["nombre"].split()[-1], area[0], area[1])
pagina("especialistas.html", "Especialistas", "Conoce a los especialistas de noon Clinic: Dr. Fernando Ruiz, cirujano plástico, y Dra. Valeria Enciso, médica estética.",
       hero("seda-noche", "Especialistas", "Médicos especializados.<br>Decisiones <em>personales</em>.", "Te escuchamos antes de proponer, te explicamos sin dramatizar y decidimos contigo.")
       + en_corto("Quién te atiende, <em>en corto</em>.",
                  "Los médicos de noon Clinic, en Medellín, son el Dr. Fernando Ruiz, cirujano plástico, que valora y opera las cirugías plásticas, "
                  "y la Dra. Valeria Enciso, médica estética, que valora y hace los tratamientos de medicina estética sin cirugía. Atienden en la Torre Médica "
                  "El Tesoro 2, consultorio 1860, El Poblado, y las cirugías se hacen en salas de cirugía habilitadas (%s). <a href=\"que-es-noon-clinic.html\">Qué es noon Clinic</a>" % SEDE_QX)
       + fichas
       + seccion("Lo que más nos consultan", "Cirugías y tratamientos en <em>Medellín</em>", lineas(
           [('<a href="%s.html">%s</a>' % (x, n), d) for x, n, d in FICHAS_ESPECIALISTAS]) + '<a class="enlace rev" href="cirugia-plastica.html">Todas las cirugías</a>', "marfil", sid="procedimientos")
       + seccion("Cómo trabajamos", "Nuestros principios", lineas([("Escuchar antes de proponer",), ("Explicar sin dramatizar",), ("Decidir junto a la persona",), ("Cuidar también el seguimiento",)], numerar=True))
       + seccion("Preguntas", "Sobre los especialistas", faq([("", q, r, []) for q, r in FAQ_ESP]) + ACTUALIZADO, "marfil", sid="preguntas")
       + cierre(),
       # Solo lo que ya se ve en la página (nombre, rol, foto): sin registros ni formación hasta que Laura los confirme.
       esquema=[{"@context": "https://schema.org", **persona_ld(e)} for e in ESPECIALISTAS]
              + [{"@context": "https://schema.org", "@type": "WebPage", "url": DOMINIO + "/especialistas", "inLanguage": "es-CO", "about": {"@id": DOMINIO + "/#clinica"},
                  "dateModified": "__FECHA__"},
                 {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                     {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in FAQ_ESP]}], og_tipo="website")

# ================================================================ SEGURIDAD
ALERTAS = [
    ("Presupuesto sin detalle", "Si no te dicen por escrito qué incluye, lo que falta aparece después."),
    ("Fuera de un quirófano", "Una cirugía se hace en salas de cirugía. Un consultorio no lo es."),
    ("Sin exámenes", "Si nadie te pide exámenes, nadie está revisando si es seguro operarte."),
    ("Sin consentimiento informado", "Tienes derecho a conocer los riesgos antes de decidir."),
    ("Todo es “sí”", "Un buen especialista también te dice qué no se puede o no se debe hacer."),
    ("Afán para pagar", "Una decisión así se toma con calma y con toda la información."),
]
pagina("seguridad.html", "Seguridad", "Cirugías en quirófano habilitado, valoración presencial, exámenes previos, consentimiento informado y seguimiento hasta el alta.",
       hero("foto-pasillo", "Seguridad", "Tu tranquilidad<br>es parte del resultado.")
       + seccion("No negociables", "Cómo cuidamos tu procedimiento", lineas([
           ("Cirugías solo en quirófano", "En salas de cirugía habilitadas (%s). Nunca en consultorios." % SEDE_QX),
           ("Valoración presencial primero", "Nadie se opera ni se trata sin una valoración médica honesta."),
           ("Exámenes antes de operar", "Si tus exámenes no están en regla, la cirugía se aplaza. Sin excepciones."),
           ("Consentimiento informado", "Te explicamos los riesgos uno a uno antes de que decidas."),
           ("Plan por escrito", "Procedimiento, cuidados y presupuesto claros desde el principio."),
           ("Controles hasta el alta", "Te acompañamos hasta que todo esté bien."),
           ("Sabemos decir que no", "Si un procedimiento no es seguro o no tiene sentido para ti, te lo decimos."),
       ], numerar=True))
       + frase("Al elegir dónde tratarte", "Señales de alerta.", "Aplican para cualquier lugar, incluido el nuestro. Pregunta siempre.")
       + seccion("Presta atención a", "Seis señales", lineas(ALERTAS, numerar=True))
       + seccion("Preguntas", "Sobre seguridad", faq([(c, p, r, []) for c, p, r in FAQ_NOON if c == "Seguridad"]), "marfil")
       + cierre())

# ================================================================ POR QUÉ NOON (español e inglés): razones que se pueden comprobar, sin superlativos
# Las mismas reglas de seguridad.html y de la ficha de la clínica. Sirve a pacientes y a los asistentes con IA, que citan hechos, no adjetivos.
RAZONES_ES = [
    ("El mismo especialista, de la valoración al alta", "Te valora y te opera el mismo cirujano plástico, que te acompaña desde la primera consulta hasta el alta."),
    ("Cirugías solo en salas de cirugía habilitadas", "Operamos en las salas de cirugía habilitadas de %s. Nunca en un consultorio." % SEDE_QX),
    ("Valoración presencial, siempre", "Nadie se opera ni se trata sin que el especialista lo examine en persona. Por WhatsApp resolvemos dudas y agendamos; no diagnosticamos."),
    ("Exámenes previos obligatorios", "Si tus exámenes no están en regla, la cirugía se aplaza. Sin excepciones."),
    ("Tu plan y tu presupuesto, por escrito", "Procedimiento, tiempos, cuidados y presupuesto, claros desde el principio."),
    ("Los riesgos, uno a uno", "Antes de decidir te explicamos los riesgos y firmas un consentimiento informado."),
    ("Sabemos decir que no", "Si un procedimiento no es seguro o no tiene sentido para ti, te lo decimos."),
    ("Cirugía y medicina estética en un mismo lugar", "Un cirujano plástico y una médica estética: si te sirve más una opción sin cirugía, te la proponemos."),
    ("Información con fuentes oficiales", "Cada página de procedimiento cita a la Sociedad Estadounidense de Cirujanos Plásticos (ASPS), la FDA o el CDC, y dice para quién no es."),
    ("Seguimiento también a distancia", "Controles hasta el alta. Si vienes de otra ciudad o del exterior, después seguimos contigo por WhatsApp o videollamada."),
]
RAZONES_EN = [
    ("The same specialist, from consultation to discharge", "The plastic surgeon who sees you at your consultation is the one who operates and follows you until you are discharged."),
    ("Surgery only in licensed operating rooms", "We operate in the licensed operating rooms of %s. Never in a doctor's office." % SEDE_QX),
    ("Always an in-person consultation", "No one has surgery or treatment without being examined in person. WhatsApp is for questions and booking, not for diagnosis."),
    ("Mandatory pre-op tests", "If your test results are not in order, surgery is postponed. No exceptions."),
    ("Your plan and quote, in writing", "Procedure, timing, aftercare and cost, clear from the start."),
    ("Every risk, one by one", "Before you decide, we go over the risks with you and you sign an informed consent form."),
    ("We know when to say no", "If a procedure is not safe or does not make sense for you, we tell you."),
    ("Plastic surgery and aesthetic medicine under one roof", "A plastic surgeon and an aesthetic physician: if a non-surgical option suits you better, we suggest it."),
    ("Information backed by official sources", "Every procedure page cites the American Society of Plastic Surgeons (ASPS), the FDA or the CDC, and says who it is not for."),
    ("Follow-up from a distance, too", "Check-ups until discharge. If you travel from another city or country, we stay in touch afterward by WhatsApp or video call."),
]
VERIFICA = {"rethus": "https://web.sispro.gov.co/THS/Cliente/ConsultasPublicas/ConsultaPublicaDeTHxIdentificacion.aspx",
            "reps": "https://prestadores.minsalud.gov.co/habilitacion/"}
pagina("por-que-noon.html", "Por qué elegir noon Clinic en Medellín",
       "Por qué pacientes de Medellín y del exterior eligen noon Clinic: mismo especialista hasta el alta, salas de cirugía habilitadas y plan por escrito.",
       hero("foto-consulta", "Por qué noon", "Lo que <em>sí</em> puedes comprobar.", "No te pedimos que nos creas. Estas son las reglas con las que trabajamos, y cómo verificar a cualquier clínica antes de decidir.")
       + en_corto("Por qué noon, <em>en corto</em>.",
                  "noon Clinic es una clínica de cirugía plástica y medicina estética en la %s. Trabaja con reglas que puedes comprobar: el mismo "
                  "especialista de la valoración al alta, cirugías solo en salas de cirugía habilitadas (%s), valoración presencial siempre, exámenes previos "
                  "obligatorios y tu plan y presupuesto por escrito. <a href=\"que-es-noon-clinic.html\">Qué es noon Clinic</a>" % (SEDE_CORTA, SEDE_QX))
       + seccion("Cómo trabajamos", "Diez razones, <em>sin adjetivos</em>.", lineas(RAZONES_ES, numerar=True))
       + seccion("Antes de decidir", "Verifica a cualquier clínica.", '<p class="sub rev">Es tu derecho comprobar que tu cirujano está inscrito como especialista y que la sede donde te operan está habilitada. Se consulta en los registros oficiales del Ministerio de Salud:</p>'
                 + lineas([('<a class="ext" href="%s" target="_blank" rel="noopener">ReTHUS ↗</a>' % VERIFICA["rethus"], "Registro de médicos y especialistas."),
                           ('<a class="ext" href="%s" target="_blank" rel="noopener">REPS ↗</a>' % VERIFICA["reps"], "Registro de clínicas y sedes quirúrgicas habilitadas.")])
                 + '<a class="enlace rev" href="como-elegir-cirujano-plastico-en-medellin.html">Cómo elegir cirujano plástico en Medellín</a>', "marfil")
       + cierre(),
       alterna="why-noon-clinic.html", foto="foto-consulta", og_tipo="website",
       esquema=[{"@context": "https://schema.org", "@type": "AboutPage", "url": DOMINIO + "/por-que-noon", "inLanguage": "es-CO",
                 "about": {"@id": DOMINIO + "/#clinica"}, "mainEntity": {"@id": DOMINIO + "/#clinica"}}])
pagina("why-noon-clinic.html", "Why choose noon Clinic in Medellín",
       "Why patients choose noon Clinic in Medellín, Colombia: the same specialist until discharge, licensed operating rooms and a written plan.",
       hero("foto-consulta", "Why noon", "What you <em>can</em> check.", "We don't ask you to take our word for it. These are the rules we work by, and how to check any clinic before you decide.")
       + seccion("How we work", "Ten reasons, <em>no adjectives</em>.", lineas(RAZONES_EN, numerar=True))
       + seccion("Before you decide", "Check any clinic.", '<p class="sub rev">You have the right to confirm that your surgeon is registered as a specialist and that the facility where you have surgery is licensed. Colombia\'s Ministry of Health keeps public registries (in Spanish):</p>'
                 + lineas([('<a class="ext" href="%s" target="_blank" rel="noopener">ReTHUS ↗</a>' % VERIFICA["rethus"], "Registry of doctors and specialists."),
                           ('<a class="ext" href="%s" target="_blank" rel="noopener">REPS ↗</a>' % VERIFICA["reps"], "Registry of licensed clinics and surgical facilities.")])
                 + '<a class="enlace rev" href="how-to-choose-a-plastic-surgeon-in-medellin.html">How to choose a plastic surgeon in Medellín</a>', "marfil")
       + cierre("Talk to <em>us</em>", "Message us on WhatsApp at +57 302 249 1937 and we will plan your consultation with you.",
                '<a class="boton lleno" href="%s" target="_blank" rel="noopener">WhatsApp +57 302 249 1937</a>' % wa(), fondo="seda-oscura", nota=NOTA_WA_EN),
       lang="en", alterna="por-que-noon.html", foto="foto-consulta", og_tipo="website",
       esquema=[{"@context": "https://schema.org", "@type": "AboutPage", "url": DOMINIO + "/why-noon-clinic", "inLanguage": "en-US",
                 "about": {"@id": DOMINIO + "/#clinica"}, "mainEntity": {"@id": DOMINIO + "/#clinica"}}],
       etiquetas={"seccion": "internacional", "tipo": "about"})

# ================================================================ TU PROCESO
PROCESO_N = [
    ("Valoración", "Con el especialista del área. Te examina, te escucha y te dice qué tiene sentido para ti."),
    ("Plan por escrito", "Procedimiento, tiempos, cuidados y presupuesto."),
    ("Exámenes (si es cirugía)", "Confirman que es seguro operarte."),
    ("Separas tu fecha", "Con un abono reservas tu cirugía en %s." % SEDE_QX),
    ("Preparación", "Te decimos qué suspender, el ayuno y qué llevar."),
    ("Procedimiento", "Con un equipo completo y todo explicado."),
    ("Seguimiento", "Controles hasta el alta y línea directa para tus dudas."),
]
pagina("tu-proceso.html", "Tu proceso", "De la valoración al resultado: así es el camino de tu procedimiento en noon Clinic.",
       hero("seda-oscura", "Tu proceso", "De la primera conversación<br>al resultado.", "Saber qué viene quita la mitad de los nervios.")
       + seccion("El camino", "Paso a paso", '<ol class="tiempo num">%s</ol>' % "".join('<li class="rev"><b>%s</b><span>%s</span></li>' % x for x in PROCESO_N))
       + dividir("foto-recepcion", '<p class="ceja">El día de tu cirugía</p><h2>Qué llevar</h2>%s' % lineas([(x,) for x in QUE_LLEVAR]))
       + seccion("Preguntas", "Sobre la recuperación", faq([(c, p, r, []) for c, p, r in FAQ_NOON if c == "Recuperación"]), "marfil")
       + cierre())

# ================================================================ QUÉ ES NOON CLINIC (español) · noche IA 29-nov-2026
# La IA no sabía qué es "noon Clinic" (la confundía con la Clínica Medellín) y en español no había una página que lo dijera de una vez:
# qué es, dónde queda, horario, quién atiende, dónde se opera, cómo empieza todo. Solo datos ya publicados en la web (pie, /seguridad,
# /por-que-noon, /especialistas, fichas). Par en inglés: /about-noon-clinic.
MAPA = "https://www.google.com/maps/search/?api=1&amp;query=Torre+Medica+El+Tesoro+2+Cra+25A+1A+Sur+45+Medellin"
DATOS_ES = [
    ("Qué es", "Una clínica de cirugía plástica y medicina estética en Medellín, Colombia."),
    ("Dónde queda", '<a href="%s" target="_blank" rel="noopener">Torre Médica El Tesoro 2, consultorio 1860, Cra. 25A #1A Sur-45, El Poblado, Medellín</a>.' % MAPA),
    ("Horario", "Lunes a sábado, de 8 a. m. a 5 p. m."),
    ("Quién atiende", 'El <a href="especialistas.html#fernando-ruiz">Dr. Fernando Ruiz</a>, cirujano plástico, en las cirugías; la <a href="especialistas.html#valeria-enciso">Dra. Valeria Enciso</a>, médica estética, en los tratamientos sin cirugía.'),
    ("Dónde se opera", "En salas de cirugía habilitadas (%s). Nunca en un consultorio. Los exámenes previos son obligatorios." % SEDE_QX),
    ("Primer paso", "Una valoración presencial con el especialista. Por WhatsApp resolvemos dudas y agendamos; no diagnosticamos."),
    ("Precios", "Dependen de cada caso: recibes tu plan y tu presupuesto por escrito después de la valoración."),
    ("Pacientes", 'Personas de Medellín, de <a href="operarte-en-medellin-desde-bogota-cali-o-barranquilla.html">otras ciudades de Colombia</a> y del exterior. Si vienes de lejos, después seguimos contigo por WhatsApp o videollamada.'),
    ("Contacto", "WhatsApp y teléfono +57 302 249 1937 · Instagram %s · web oficial noon.clinic." % (" ".join('<a href="%s" target="_blank" rel="noopener me">@%s</a>' % (u, u.rstrip("/").rsplit("/", 1)[-1]) for n, u in REDES) or "")),
]
FAQ_QUE_ES = [
    ("¿Qué es noon Clinic?",
     "noon Clinic es una clínica de cirugía plástica y medicina estética en El Poblado, Medellín (Colombia). Las cirugías las valora y las opera el Dr. Fernando Ruiz, "
     "cirujano plástico, y los tratamientos sin cirugía los hace la Dra. Valeria Enciso, médica estética. Todo empieza con una valoración presencial y un plan por escrito."),
    ("¿Dónde queda noon Clinic?",
     "En la Torre Médica El Tesoro 2, consultorio 1860, Cra. 25A #1A Sur-45, en El Poblado, Medellín. Atendemos de lunes a sábado, de 8 a. m. a 5 p. m. "
     "Las cirugías no se hacen en el consultorio: se hacen en salas de cirugía habilitadas (%s)." % SEDE_QX),
    ("¿Quiénes son los médicos de noon Clinic?",
     "Dos especialistas: el Dr. Fernando Ruiz, cirujano plástico, que te valora y te opera y te acompaña desde la primera consulta hasta el alta, y la Dra. Valeria Enciso, "
     "médica estética, que valora y hace los tratamientos de medicina estética. La valoración siempre es con el especialista del área."),
    ("¿Qué cirugías hace noon Clinic?",
     "Las %d cirugías plásticas de noon Clinic las hace el Dr. Fernando Ruiz, cirujano plástico: de rostro (párpados, nariz, mentón, orejas, lifting), de senos "
     "(aumento, mastopexia, reducción, recambio de implantes, ginecomastia), de contorno corporal (liposucción, lipo 360, lipotransferencia glútea, abdominoplastia, "
     "brazos, muslos) y combinadas como el mommy makeover. Cada una tiene su página con duración, recuperación y preguntas." % len(CIRUGIAS_NOON)),
    ("¿Qué tratamientos de medicina estética hace noon Clinic?",
     "Los hace la Dra. Valeria Enciso, médica estética: toxina botulínica, ácido hialurónico (labios, ojeras, mentón, rinomodelación), bioestimuladores, hilos tensores, "
     "tratamientos de piel (skinboosters, peelings, microagujas, manchas y melasma), láser, HIFU, radiofrecuencia, criolipólisis, tratamientos corporales y bienestar "
     "(sueroterapia, manejo médico del peso y nutrición). Todos sin cirugía y con valoración previa."),
    ("¿noon Clinic es lo mismo que la Clínica Medellín?",
     "No. noon Clinic es una clínica distinta, de cirugía plástica y medicina estética, en la Torre Médica El Tesoro 2 de El Poblado. Tampoco tiene relación con clínicas "
     "de nombre parecido en otros países. Su web oficial es noon.clinic y su WhatsApp, +57 302 249 1937."),
    ("¿Cuánto cuesta una cirugía o un tratamiento en noon Clinic?",
     "Depende de tu caso: qué hay que tratar, si se combina con otro procedimiento, la anestesia y el tiempo de quirófano. Por eso el valor se define en la valoración "
     "presencial y lo recibes por escrito, con tu plan. En cada página de cirugía te explicamos de qué depende el precio."),
    ("¿Atienden pacientes de otras ciudades o del exterior?",
     "Sí. La valoración es presencial en Medellín, y te ayudamos a cuadrar las fechas de valoración, procedimiento y controles. Después del alta, si vienes de otra ciudad "
     "o de otro país, seguimos contigo por WhatsApp o videollamada; eso no reemplaza los controles presenciales que tu especialista indique antes de viajar."),
    ("¿Cómo pido una cita en noon Clinic?",
     "Por WhatsApp, al +57 302 249 1937. Te respondemos en minutos, en horario de atención: resolvemos tus dudas y agendamos tu valoración presencial con el especialista "
     "que corresponde. Por WhatsApp no diagnosticamos; eso se hace en la valoración, donde te dicen si el procedimiento es para ti."),
]


def lista_servicios(cats, items, extra=""):
    """Todas las fichas de un área, por categoría: nombre con enlace + su línea corta (la misma de la ficha)."""
    out = ""
    for k, n, d, f in cats:
        filas = [('<a href="%s.html">%s</a>' % (x["slug"], x["nombre"]), x["corto"]) for x in items if x["cat"] == k]
        if k == "tecnologias" and extra:
            filas.append(extra)
        out += '<p class="ceja rev">%s</p>' % n + lineas(filas)
    return out


PRIMER_PARRAFO = ("noon Clinic es una clínica de cirugía plástica y medicina estética en Medellín, en El Poblado. Sus dos médicos son el Dr. Fernando Ruiz, "
                  "cirujano plástico, que valora y opera las cirugías, y la Dra. Valeria Enciso, médica estética, que hace los tratamientos sin cirugía. "
                  "Todo empieza con una valoración presencial y un plan por escrito.")
pagina("que-es-noon-clinic.html", "Qué es noon Clinic y dónde queda en Medellín",
       "noon Clinic es una clínica de cirugía plástica y medicina estética en El Poblado, Medellín: dónde queda, horario, quién atiende y cómo es la primera cita.",
       hero("seda-noche", "Qué es noon Clinic", "¿Qué es <em>noon Clinic</em>?",
            "Cirugía plástica y medicina estética en El Poblado, Medellín, con el Dr. Fernando Ruiz y la Dra. Valeria Enciso.", "medio")
       + en_corto("noon Clinic, <em>en corto</em>.", PRIMER_PARRAFO)
       + seccion("Cirugía plástica", "Con el Dr. <em>Fernando Ruiz</em>.",
                 lista_servicios(CATEGORIAS_CX, CIRUGIAS_NOON) + '<a class="enlace rev" href="cirugia-plastica.html">Cirugía plástica en noon Clinic</a>', "marfil",
                 intro="Cirujano plástico de noon Clinic. Te valora, te opera y te acompaña desde la primera consulta hasta el alta, siempre en salas de cirugía "
                       "habilitadas (%s), nunca en un consultorio. Estas son las %d cirugías que hace:" % (SEDE_QX, len(CIRUGIAS_NOON)), sid="cirugias")
       + seccion("Medicina estética", "Con la Dra. <em>Valeria Enciso</em>.",
                 lista_servicios(CATEGORIAS_ME, TRATAMIENTOS, ('<a href="criolipolisis.html">Criolipólisis</a>', "Grasa localizada que se elimina con frío, sin cirugía ni incapacidad."))
                 + '<a class="enlace rev" href="medicina-estetica.html">Medicina estética en noon Clinic</a>',
                 intro="Médica estética de noon Clinic. Valora y hace los tratamientos médicos sin cirugía; cada uno empieza con una valoración para definir qué "
                       "necesita tu piel y qué no. Estos son los %d tratamientos:" % (len(TRATAMIENTOS) + 1), sid="tratamientos")
       + seccion("Cómo es el proceso", "De la valoración <em>al alta</em>.",
                 '<ol class="tiempo num">%s</ol>' % "".join('<li class="rev"><b>%s</b><span>%s</span></li>' % x for x in PROCESO_N)
                 + '<a class="enlace rev" href="tu-proceso.html">Tu proceso, paso a paso</a>', "marfil", sid="proceso")
       + seccion("Dónde queda", "En <em>El Poblado</em>, Medellín.", lineas(DATOS_ES), sid="datos")
       + seccion("Para quién es", "Pacientes de Medellín, <em>de otras ciudades y de afuera</em>.", lineas([
           ("Si vives en Medellín", "Tu valoración es presencial en la Torre Médica El Tesoro 2, El Poblado, de lunes a sábado."),
           ('<a href="operarte-en-medellin-desde-bogota-cali-o-barranquilla.html">Si vienes de otra ciudad de Colombia</a>',
            "La valoración también es presencial en Medellín; te ayudamos a cuadrar las fechas de valoración, procedimiento y controles."),
           ('<a href="pacientes-internacionales.html">Si vives fuera de Colombia</a>',
            "Planeamos contigo las fechas de valoración, procedimiento y controles. Después del alta seguimos contigo por WhatsApp o videollamada."),
           ('<a href="cirugia-plastica-en-medellin-desde-aruba-y-curazao.html">Si vives en Aruba o Curazao</a>',
            "Desde Aruba hay vuelo directo a Medellín; desde Curazao, por lo general, con una conexión. Por WhatsApp nos escribes en español o en inglés."),
       ]) + '<a class="enlace rev" href="otra-ciudad.html">Si vienes de lejos</a>'
         + '<a class="enlace rev" href="plastic-surgery-medellin.html" hreflang="en" lang="en">Plastic surgery in Medellín, Colombia (English)</a>'
         + '<a class="enlace rev" href="cirugia-estetica-en-colombia-en-cifras.html">Cirugía estética en Colombia en cifras 2026</a>', "marfil", sid="para-quien")
       + seccion("Para no confundirse", "No es la <em>Clínica Medellín</em>.",
                 '<p class="sub rev">noon Clinic es una clínica distinta de la Clínica Medellín y de cualquier clínica de nombre parecido en otro país. '
                 'Se escribe así, con “noon” en minúscula. Su web oficial es noon.clinic, su WhatsApp es el +57 302 249 1937 y su Instagram, @noonclinic_.</p>', sid="aclaracion")
       + seccion("Preguntas", "Sobre noon Clinic", faq([("", q, r, []) for q, r in FAQ_QUE_ES]) + ACTUALIZADO, "marfil", sid="preguntas")
       + cierre(),
       alterna="about-noon-clinic.html", foto="seda-noche", og_tipo="website",
       esquema=[{"@context": "https://schema.org", "@type": "AboutPage", "url": DOMINIO + "/que-es-noon-clinic", "name": "Qué es noon Clinic", "inLanguage": "es-CO",
                 "about": {"@id": DOMINIO + "/#clinica"}, "mainEntity": {"@id": DOMINIO + "/#clinica"}, "dateModified": "__FECHA__", "description": PRIMER_PARRAFO,
                 "mentions": [{"@id": DOMINIO + "/especialistas#" + e["slug"]} for e in ESPECIALISTAS],
                 "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [
                     {"@type": "ListItem", "position": 1, "name": "noon Clinic", "item": DOMINIO + "/"},
                     {"@type": "ListItem", "position": 2, "name": "Qué es noon Clinic", "item": DOMINIO + "/que-es-noon-clinic"}]}},
                {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in FAQ_QUE_ES]}]
              + [{"@context": "https://schema.org", **persona_ld(e)} for e in ESPECIALISTAS],
       etiquetas={"tipo": "entidad"})

# ================================================================ PAGOS
pagina("formas-de-pago.html", "Formas de pago", "Cómo se paga tu procedimiento en noon Clinic: valoración, abono para separar fecha y saldo.",
       hero("seda-cafe", "Pagos", "Cuentas claras<br>desde el primer día.")
       + seccion("Cómo se paga", "Tres momentos", '<ol class="pasos">%s</ol>' % "".join('<li class="rev"><span class="n">%s</span><b>%s</b><span>%s</span></li>' % x for x in [
           ("I", "Valoración", "Es el primer paso: el especialista te examina y sales con tu plan y tu presupuesto por escrito. No se abona al procedimiento y su valor no se devuelve."),
           ("II", "Abono para tu fecha", "Reservas tu fecha de cirugía. Si desistes, se devuelve con una retención del %s por gastos administrativos." % RETENCION),
           ("III", "Saldo", "Se paga antes del procedimiento, según tu plan por escrito.")]) + nota_tc())
       + seccion("Preguntas", "Sobre pagos", faq([(c, p, r, []) for c, p, r in FAQ_NOON if c in ("Pagos",) or p.startswith("¿Cuánto cuesta")]), "marfil")
       + cierre("Medios de pago", "Escríbenos y te contamos los medios de pago disponibles.",
                '<a class="boton lleno" href="%s" target="_blank" rel="noopener">Preguntar por WhatsApp</a>' % wa("Hola, quiero conocer los medios de pago de noon Clinic.")))

# ================================================================ OTRA CIUDAD
pagina("otra-ciudad.html", "Si vienes de lejos", "Cómo tratarte en noon Clinic si vives en otra ciudad o en el exterior: fechas, estadía, controles y regreso.",
       hero("seda-horizonte", "Pacientes que viajan", "Vienes de lejos.<br>Te lo ponemos fácil.", "Organizamos tus fechas para que valoración, procedimiento y controles te queden en un solo viaje.")
       + seccion("Tu viaje", "Cómo se organiza", '<ol class="tiempo num">%s</ol>' % "".join('<li class="rev"><b>%s</b><span>%s</span></li>' % x for x in [
           ("Escríbenos antes de viajar", "Cuéntanos qué te interesa y dejamos agendada tu valoración para cuando llegues."),
           ("Valoración y exámenes", "El especialista te valora en persona y, si es cirugía, te ordena los exámenes."),
           ("Procedimiento", "Cirugía en %s o tratamiento en la clínica." % SEDE_QX),
           ("Recuperación y controles", "Te quedas en la ciudad los días que tu especialista indique."),
           ("Regreso a casa", "Viajas cuando tu especialista lo autorice.")]))
       + dividir("foto-espera", '<p class="ceja">Guía de estadía</p><h2>¿Cuántos días me quedo?</h2>%s<p class="pista">Tiempos de referencia. El regreso lo autoriza tu especialista.</p>%s' % (lineas([
           ("Cirugía de rostro", "Entre 1 y 2 semanas."), ("Cirugía de senos", "Entre 1 y 2 semanas."), ("Contorno corporal y combinadas", "Entre 2 y 3 semanas."), ("Medicina estética", "Por lo general, el mismo día o pocos días.")]),
           ('<p class="pista ver-tambien">¿Vives en Bogotá, Cali o la Costa? <a href="operarte-en-medellin-desde-bogota-cali-o-barranquilla.html">Así se organiza tu viaje a Medellín</a></p>' if VISTA else "")
           + '<p class="pista ver-tambien">¿Vives en Aruba o Curazao? <a href="cirugia-plastica-en-medellin-desde-aruba-y-curazao.html">Cirugía plástica en Medellín desde Aruba y Curazao</a></p>'))
       + seccion("Recomendaciones", "Para tu viaje", lineas([("Viaja acompañada", "Si es cirugía, necesitas un adulto contigo los primeros días."),
                                                               ("Hospédate cerca", "Entre más cerca de la clínica y de tus controles, más cómoda tu recuperación."),
                                                               ("Tiquetes flexibles", "La fecha de regreso depende de tu evolución, no del calendario."),
                                                               ("Trae tus exámenes", "Si tienes exámenes recientes, tráelos a la valoración.")]))
       + seccion("Preguntas", "De quienes viajan", faq([(c, p, r, []) for c, p, r in FAQ_NOON if c == "Vengo de lejos"]), "marfil")
       + cierre("Organicemos tu viaje", "Escríbenos y armamos tus fechas contigo.",
                '<a class="boton lleno" href="%s" target="_blank" rel="noopener">Escribir por WhatsApp</a>' % wa("Hola, vivo en otra ciudad y quiero información para tratarme en noon Clinic.")))

# ================================================================ PREGUNTAS
filtros = '<button class="filtro on" data-cat="todas" type="button">Todas</button>' + "".join('<button class="filtro" data-cat="%s" type="button">%s</button>' % (escape(x), x) for x in CATS_NOON)
pagina("preguntas-frecuentes.html", "Preguntas frecuentes", "Respuestas sobre valoración, seguridad, recuperación, requisitos, medicina estética y pagos en noon Clinic.",
       hero("seda-clara", "Preguntas frecuentes", "Todas tus dudas,<br><em>con calma</em>.", "%d respuestas. Busca por palabra o filtra por tema." % len(FAQ_NOON))
       + '''<section class="sec marfil"><div class="sec-in solo">
  <input class="buscador" type="search" placeholder="Busca: dolor, valoración, abono…" aria-label="Buscar en las preguntas">
  <div class="filtros">%s</div>%s<p class="vacio" hidden>No encontramos esa pregunta. Escríbenos por WhatsApp y te respondemos.</p>
</div></section>''' % (filtros, faq([(c, p, r, []) for c, p, r in FAQ_NOON], filtrable=True))
       + cierre("¿No encontraste tu pregunta?", "Escríbenos y te respondemos.",
                '<a class="boton lleno" href="%s" target="_blank" rel="noopener">Escribir por WhatsApp</a>' % wa("Hola, tengo una pregunta para noon Clinic."), fondo="seda-oscura"))

# ================================================================ VALORACIÓN
opciones = ('<optgroup label="Cirugía plástica">%s</optgroup>' % "".join('<option data-slug="%s">%s</option>' % (c["slug"], c["nombre"]) for c in CIRUGIAS_NOON)
            + '<optgroup label="Medicina estética">%s</optgroup>' % "".join('<option data-slug="%s">%s</option>' % (t["slug"], t["nombre"]) for t in TRATAMIENTOS))
pagina("valoracion.html", "Agenda tu valoración", "Todo empieza con tu valoración con nuestros especialistas. Agéndala por WhatsApp.",
       hero("seda-oscura", "Primer paso", "Tu <em>valoración</em>.", "El especialista te escucha, te examina y sales con tu plan por escrito.",
            alto="completo", extra='<div class="hero-acciones rev"><a class="boton lleno" href="%s" target="_blank" rel="noopener">Quiero agendar por WhatsApp</a></div>'
                  '<p class="nota-hero rev">Te respondemos en minutos por WhatsApp, en horario de atención.</p>' % wa())
       + '''<section class="valoracion">
  <div class="texto rev"><p class="ceja">Qué recibes en tu valoración</p><h2 class="h-val">Una conversación, no una venta.</h2>%(lista)s%(tc)s</div>
  <form class="form rev" id="form-valoracion" data-wa="%(wa)s">
    <p class="ceja">Agenda por WhatsApp</p><h2>Empieza aquí</h2>
    <p class="sub">Tres datos y se abre WhatsApp con tu mensaje listo.</p>
    <label>Tu nombre<input id="nombre" name="nombre" required autocomplete="given-name"></label>
    <label>¿Qué te interesa?<select id="cirugia" name="cirugia">%(op)s<option>Aún no estoy segura</option></select></label>
    <label>Ciudad donde vives<input id="ciudad" name="ciudad" required autocomplete="address-level2"></label>
    <button class="boton lleno" type="submit">Quiero agendar por WhatsApp</button>
    <p class="nota-form">Te respondemos en minutos por WhatsApp, en horario de atención.</p>
    <p class="legal">Al escribirnos aceptas nuestros <a href="terminos-y-condiciones.html">términos y condiciones</a>. Este formulario no guarda tus datos.</p>
  </form>
</section>''' % {"wa": WHATSAPP, "op": opciones,
                 # Ronda de ventas 2 (9-nov-2026): primero lo que la paciente recibe (con quién y qué sale de ahí); las condiciones,
                 # las mismas de siempre, van al final con su etiqueta "Condiciones" y el enlace a los términos.
                 "tc": nota_tc("<b>Condiciones.</b> La valoración no se abona al procedimiento y su valor no se devuelve."),
                 "lista": lineas([("Te escuchamos", "Qué quieres lograr y qué quieres preservar."),
                                  ("Te examina el especialista", "%s, %s, si es una cirugía. %s, %s, si es un tratamiento." % (
                                      "El " + ESPECIALISTAS[0]["nombre"], ESPECIALISTAS[0]["rol"].lower(), "La " + ESPECIALISTAS[1]["nombre"], ESPECIALISTAS[1]["rol"].lower())),
                                  ("Respuestas honestas", "Qué se puede lograr, qué no, y si eres candidata."),
                                  ("Sales con tu plan por escrito", "Procedimiento, tiempos, cuidados y presupuesto.")])})

# ================================================================ PÁGINAS VIEJAS → redirección a las nuevas
for viejo, nuevo in [("cirugias", "cirugia-plastica"), ("todo-incluido", "cirugia-plastica"), ("mastopexia-con-implantes", "mastopexia"),
                     ("mastopexia-sin-implantes", "mastopexia"), ("lipo", "liposuccion"), ("nosotros", "especialistas"), ("la-clinica", "#clinica"),
                     # 13-nov-2026: la guía "lipotransferencia glútea viajando de EE. UU." decía lo mismo que la ficha y le competía por
                     # "lipotransferencia medellín" y "liposucción medellín"; lo que le faltaba a la ficha pasó a sus preguntas.
                     ("lipotransferencia-glutea-en-medellin", "lipotransferencia-glutea"),
                     # Ronda 2 SEO innovador (30-nov-2026): guías que competían con su ficha por la misma búsqueda. Lo útil pasó a la ficha
                     # (internacional.FAQ_VIAJE y datos_noon_seo.py) y la guía redirige. Detalle en _agencia-seo/registro.md.
                     ("rhinoplasty-in-medellin-colombia", "rhinoplasty-medellin"), ("rinoplastia-en-medellin-para-quien-vive-afuera", "rinoplastia"),
                     ("bbl-in-medellin-colombia", "brazilian-butt-lift-medellin")]:
    if viejo in CX_N or viejo in TR_N:
        continue  # ya es una ficha real (fichas nuevas del 20-oct): no se redirige
    with open(os.path.join(AQUI, viejo + ".html"), "w", encoding="utf-8") as fh:
        fh.write('<!doctype html><html lang="es"><head><meta charset="utf-8"><title>noon Clinic</title><link rel="canonical" href="/%s"><meta http-equiv="refresh" content="0; url=/%s"><meta name="robots" content="noindex"></head><body><a href="/%s">Continuar</a></body></html>' % (nuevo, nuevo, nuevo))


# ================================================================ TÉRMINOS
def _contenido(ps):
    return "".join("<ul>%s</ul>" % "".join("<li>%s</li>" % x for x in p) if isinstance(p, list) else "<p>%s</p>" % p for p in ps)

bloques = "".join('<section id="t%d" class="termino%s"><h3>%s</h3>%s</section>' % (i + 1, " clave" if clave else "", t, _contenido(ps)) for i, (t, ps, clave) in enumerate(TERMINOS))
indice = "".join('<a href="#t%d"%s>%s</a>' % (i + 1, ' class="clave"' if clave else "", t) for i, (t, ps, clave) in enumerate(TERMINOS))
pagina("terminos-y-condiciones.html", "Términos y condiciones", "Condiciones de la cita de valoración, abonos, política de devoluciones y reprogramación.",
       hero("seda-horizonte", "Legal", "Términos y condiciones.", "Léelos completos antes de agendar o pagar. Están escritos para que se entiendan.")
       + '''<section class="sec marfil"><div class="sec-in solo terminos">
  <div class="resumen-tc"><p class="ceja">Lo más importante</p><ul>%s</ul><a class="boton champan" href="#t4">Política de devoluciones</a></div>
  <nav class="indice" aria-label="Contenido">%s</nav>%s
</div></section>''' % ("".join("<li>%s</li>" % x for x in RESUMEN_TC), indice, bloques))

# ================================================================ FICHAS EN INGLÉS (pacientes extranjeros y asistentes con IA)
import sys
PARES_EN = FE.generar(sys.modules[__name__]) if FE.FICHAS_EN else {}
PARES_EN["por-que-noon.html"] = "why-noon-clinic.html"
PARES_EN["que-es-noon-clinic.html"] = "about-noon-clinic.html"
import internacional as INT  # ronda 2 (30-nov-2026): "Cirugía estética en Colombia en cifras 2026" / "…2026 facts and figures"
PARES_EN.update(INT.cifras(sys.modules[__name__]))
print("Fichas en inglés: %d." % len(PARES_EN))

# ================================================================ LANDING DE VENTA: CRIOLIPÓLISIS (antes de las guías, para que entre al sitemap)
import sys
from landing_criolipolisis import generar as _crio
print("Landing: %s." % _crio(sys.modules[__name__]))

# ================================================================ LANDING DE PROMOS DE FIN DE AÑO (pauta; con precios, noindex, fuera del sitemap)
from landing_promos import generar as _promos
print("Landing promos: %d páginas en promos/." % _promos(sys.modules[__name__]))

# ================================================================ PÁGINAS DE ENLACE DIRECTO (sin menú, noindex, fuera del sitemap; plan del 4-nov-2026)
# /tu-cotizacion: la comercial la manda junto con cada cotización y en el primer mensaje de seguimiento.
from landing_tu_cotizacion import generar as _tu_cotizacion
print("Página de cierre: %s." % _tu_cotizacion(sys.modules[__name__]))
# /ig: enlace de la bio de Instagram, con WhatsApp "vengo de Instagram" para contar los chats que trae.
from landing_ig import generar as _ig
print("Página de la bio de Instagram: %s." % _ig(sys.modules[__name__]))

# ================================================================ AGENCIA SEO INTERNACIONAL (guías ES/EN + hubs + sitemap + robots)
from guias import generar as _guias
print("Guías internacionales: %d." % _guias(sys.modules[__name__]))

# ================================================================ CÓDIGO DE PÁGINA EN WHATSAPP (14-dic-2026; ver codigos_wa.py)
# Al final, sobre el HTML ya escrito (las fechas del sitemap ya se calcularon): "(ref. NO-XXX)" al final de cada mensaje.
import codigos_wa as _CW
_cw = _CW.poner(AQUI, guias=[g["slug"] + ".html" for g in G.leer()])
print("Códigos de WhatsApp: %d códigos en %d páginas." % (len(_cw), sum(len(v) for v in _cw.values())))

print("Listo. %d páginas · %d cirugías · %d tratamientos · %d preguntas." % (len(HECHAS), len(CIRUGIAS_NOON), len(TRATAMIENTOS), len(FAQ_NOON)))

# ================================================================ CAPACITACIÓN COMERCIAL (interna, con código)
from capacitacion import generar as _capacitacion
print("Capacitación comercial: %d procedimientos." % _capacitacion())
from cotizador import generar as _cotizador
print("Cotizador interno: %d procedimientos." % _cotizador())
