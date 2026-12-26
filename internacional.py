# -*- coding: utf-8 -*-
# noon Clinic · RONDA 2 SEO INNOVADOR (30-nov-2026) · pacientes del extranjero
# Pedido de Laura: "quiero que pacientes del extranjero me vean como fuerte en todo el tema de cirugía plástica en Medellín".
# Este archivo arma, con las plantillas y clases que ya existen (seccion, lineas, faq, en_corto, cierre):
#   1. La PÁGINA MADRE internacional en inglés: /plastic-surgery-medellin ("Plastic surgery in Medellín, Colombia", el mismo
#      título de siempre; su par en español sigue siendo /cirugia-plastica). La llama fichas_en.py al armar ese hub.
#   2. "Cirugía estética en Colombia en cifras 2026" / "Plastic surgery in Colombia: 2026 facts and figures" (ES y EN),
#      la pieza citable para prensa e IA. La llama build.py después de las fichas en inglés.
#   3. Lo que se suma a las fichas en inglés más buscadas por extranjeros ("In short", días de estadía con fuente y preguntas
#      de quien viaja). Lo usa fichas_en.py.
# REGLAS (BRIEF-INNOVADOR y hechos.md):
#   - Cada cifra con fuente abierta y fecha; todas se abrieron y se leyeron el 30-nov-2026 (detalle en _agencia-seo/hechos.md,
#     sección "Ronda 2 internacional").
#   - Precios de noon: SOLO los "desde" que noon ya publica (precios de fin de año de landing_promos.py, en pesos, nunca
#     convertidos a dólares) y SOLO mientras están vigentes (cirugías antes del 15-ene-2027). Después de esa fecha la tabla dice
#     "presupuesto por escrito después de la valoración", sin tocar nada. Ninguna cifra de noon nueva.
#   - Los costos de EE. UU. son el promedio de honorarios del cirujano que publica la ASPS: no incluyen anestesia ni quirófano.
#   - Médicos: solo lo ya publicado (Dr. Fernando Ruiz, cirujano plástico, estético y reconstructivo, inscrito en ReTHUS, como
#     dice /promos/holidays; Dra. Valeria Enciso, médica estética). Sin años, universidades ni sociedades.
#   - No se nombran Florida ni Puerto Rico (exclusividad de la alianza de allá; misma regla de landing_afuera.py).
from datetime import date
import re

import landing_promos as LP

# ---------------------------------------------------------------- fuentes (abiertas y leídas el 30-nov-2026)
REVISADO_ES, REVISADO_EN = "30 de noviembre de 2026", "November 30, 2026"
ISAPS_URL = "https://www.isaps.org/discover/about-isaps/global-statistics/global-survey-2024-full-report-and-press-releases/"
ISAPS_PDF = "https://www.isaps.org/media/30xldsyf/isaps-global-survey-2024.pdf"
MIGRACION_PDF = "https://portal.migracioncolombia.gov.co/fileadmin/user_upload/Flujos_migratorios_de_extranjeras_os__en_Colombia_cierre_2025.pdf"
ASPS_2024 = ("https://www.plasticsurgery.org/news/press-releases/interest-in-aesthetic-health-remained-consistent-despite-economic-uncertainty-"
             "in-2024-according-to-new-report-from-american-society-of-plastic-surgeons")
ASPS_VIAJE = "https://www.plasticsurgery.org/news/briefing-papers/briefing-paper-cosmetic-surgery-tourism"
ASPS_COAGULOS = "https://www.plasticsurgery.org/news/articles/medical-tourism-what-you-need-to-know-about-traveling-for-plastic-surgery"
CDC_VIAJE = "https://wwwnc.cdc.gov/travel/page/medical-tourism"
CDC_MMWR = "https://www.cdc.gov/mmwr/volumes/73/wr/mm7303a3.htm"
RETHUS = "https://web.sispro.gov.co/THS/Cliente/ConsultasPublicas/ConsultaPublicaDeTHxIdentificacion.aspx"
REPS = "https://prestadores.minsalud.gov.co/habilitacion/"
SCCP = "https://www.cirugiaplastica.org.co/"

# ISAPS International Survey 2024 (publicada el 19-jun-2025): página de Colombia (p. 27), rankings (pp. 55-60), lugar (p. 78) y
# turismo médico (pp. 79-80). Son ESTIMACIONES de ISAPS a partir de 2.975 cirujanos que respondieron en el mundo.
CO = {"total": 490944, "quirurgicos": 321408, "no_quirurgicos": 169536, "mundo": 37951364, "cirujanos": 960, "puesto_cirujanos": 13,
      "extranjeros_prom": "30,0", "extranjeros_med": "20,0", "mundo_prom": "14,3"}
TOP_CX = [("Liposucción", "Liposuction", 41280), ("Aumento de senos", "Breast augmentation", 33984), ("Cirugía de párpados", "Eyelid surgery", 28032),
          ("Aumento de glúteos", "Buttock augmentation", 27360), ("Abdominoplastia", "Tummy tuck (abdominoplasty)", 21984)]
TOP_NQ = [("Toxina botulínica", "Botulinum toxin", 65472), ("Ácido hialurónico", "Hyaluronic acid", 44448), ("Depilación láser", "Laser hair removal", 18432),
          ("Ácido poli-L-láctico", "Poly-L-lactic acid", 8928), ("Reducción de grasa sin cirugía", "Non-surgical fat reduction", 7584)]
OTRAS_CX = [("Mastopexia (levantamiento de senos)", "Breast lift", 19872), ("Rinoplastia", "Rhinoplasty", 17664)]
RANKING = [("8.º lugar del mundo en liposucción", "8th in the world for liposuction", 41280),
           ("10.º lugar del mundo en aumento de senos", "10th in the world for breast augmentation", 33984),
           ("9.º lugar del mundo en cirugías de cuerpo y extremidades", "9th in the world for body and extremity surgery", 123072),
           ("10.º lugar del mundo en cirugías de senos", "10th in the world for breast surgery", 85920)]
LUGAR = (("22,5", "30,9", "46,5"))  # consultorio · hospital · centro quirúrgico independiente (todos los procedimientos estéticos)
ORIGEN = ("Estados Unidos, España y Canadá", "the United States, Spain and Canada")

# Migración Colombia, "Flujos migratorios de extranjeros en Colombia: cierre de 2025" (p. 14 y tabla 1).
MIG = {"medico": 26786, "eeuu": 10986, "paises_bajos": 4607, "panama": 2060, "rionegro": 2208924}

# ASPS 2024 Procedural Statistics (comunicado del 25-jun-2025): cirugías cosméticas en EE. UU.
ASPS_TOP = [("Liposucción", "Liposuction", 349728), ("Aumento de senos", "Breast augmentation", 306196), ("Abdominoplastia", "Tummy tuck", 171064),
            ("Mastopexia", "Breast lift", 153616), ("Cirugía de párpados", "Eyelid surgery", 120755)]

# ASPS, páginas "cost" de cada cirugía: promedio del honorario del cirujano ("latest statistics"; sin anestesia, quirófano ni otros).
# slug de noon: (USD, dirección, nombre ES, nombre EN)
ASPS_COSTO = {
    "mamoplastia-de-aumento": (4875, "breast-augmentation", "Aumento de senos con implantes", "Breast augmentation with implants"),
    "mastopexia": (6816, "breast-lift", "Mastopexia", "Breast lift"),
    "liposuccion": (4711, "liposuction", "Liposucción", "Liposuction"),
    "lipotransferencia-glutea": (7264, "buttock-augmentation", "Lipotransferencia glútea (BBL)", "Brazilian butt lift (BBL)"),
    "abdominoplastia": (8174, "tummy-tuck", "Abdominoplastia", "Tummy tuck"),
    "rinoplastia": (7637, "rhinoplasty", "Rinoplastia", "Rhinoplasty"),
}


def asps_url(slug):
    return "https://www.plasticsurgery.org/cosmetic-procedures/%s/cost" % ASPS_COSTO[slug][1]


# ---------------------------------------------------------------- "desde" que noon YA publica (landing_promos.py), con fecha
assert LP.VIGENCIA == "15 de enero de 2027", "Cambió la vigencia de las promos: revisa FIN_PROMOS"
FIN_PROMOS = date(2027, 1, 15)
PROMO_DE = {"mamoplastia-de-aumento": ["mamoplastia-de-aumento"], "mastopexia": ["mastopexia-sin-implantes", "mastopexia-con-implantes"],
            "lipotransferencia-glutea": ["lipo"]}
PROMO_EN = {"mamoplastia-de-aumento": "Breast augmentation", "mastopexia-sin-implantes": "Breast lift without implants",
            "mastopexia-con-implantes": "Breast lift with implants", "lipo": "Liposuction with fat transfer"}  # = landing_afuera.py
INC_EN = {"cirujano": "surgeon's fees", "instrumentador": "surgical assistant", "quirofano": "operating room with anesthesia", "implantes": "implants",
          "brasier": "post-op bra", "faja": "compression garment", "poliza": "complications insurance", "bomba": "pain pump",
          "masajes": "post-op massages", "preconsulta": "pre-consultation"}


def promos_vigentes(hoy=None):
    return (hoy or date.today()) < FIN_PROMOS


def cop(precio):
    """'$10.900.000' (como lo publica landing_promos.py) → 'COP 10,900,000'."""
    return "COP " + "{:,}".format(int(re.sub(r"\D", "", precio)))


def desde_noon(slug):
    """Texto en inglés con el 'desde' publicado por noon para esa cirugía, o None si no hay (o ya venció)."""
    if not promos_vigentes() or slug not in PROMO_DE:
        return None
    partes = []
    for k in PROMO_DE[slug]:
        p = LP.PROMOS[k]
        partes.append("%s, from %s (includes %s)" % (PROMO_EN[k], cop(p["precio"]), ", ".join(INC_EN[i] for i in p["incluye"])))
    return "; ".join(partes)


# ---------------------------------------------------------------- estadía: referencia de la web (otra-ciudad.html) + fuentes médicas
ESTADIA_EN = {"rostro": "1 to 2 weeks", "senos": "1 to 2 weeks", "cuerpo": "2 to 3 weeks", "combinadas": "2 to 3 weeks"}
VUELO_ASPS = {"rostro": "7 to 10 days", "senos": "5 to 7 days", "cuerpo": "5 to 7 days", "combinadas": "5 to 7 days"}


def fuentes_vuelo_en():
    return ('<a class="ext" href="%s" target="_blank" rel="noopener">ASPS</a> suggests waiting 5 to 7 days after body procedures such as liposuction '
            'and breast augmentation, and 7 to 10 days after facial procedures, before flying. The '
            '<a class="ext" href="%s" target="_blank" rel="noopener">CDC</a> suggests delaying air travel for 10 to 14 days after major surgery, '
            'particularly chest surgery. An ASPS surgeon explains that the risk of blood clots from being immobile, as on a long flight, is highest '
            'in the <a class="ext" href="%s" target="_blank" rel="noopener">six weeks after surgery</a>. Sources differ, so your surgeon sets '
            'your date at a follow-up visit, not a calendar.' % (ASPS_VIAJE, CDC_VIAJE, ASPS_COAGULOS))


# ---------------------------------------------------------------- 3. extras de las fichas en inglés más buscadas
# slug español → preguntas nuevas (las de quien viaja). Las de las guías fusionadas el 30-nov vienen de ellas, tal cual.
FAQ_VIAJE = {
    "rinoplastia": [
        {"q": "Will it still be noticeable once I'm back on camera for work?",
         "a": "Most of the fine swelling fades between months 1 and 3, but the tip of the nose keeps settling for up to a year. If your job runs on "
              "video calls, plan around that first month, not just the 10 to 15 days of downtime."},
        {"q": "Can it be combined with septoplasty if I have trouble breathing?",
         "a": "Yes, that's called a rhinoseptoplasty. If your septum is affecting your breathing, your surgeon evaluates at the consultation whether "
              "to correct it in the same surgery."}],
    "lipotransferencia-glutea": [
        {"q": "What if I don't have enough fat to transfer?",
         "a": "The recommendation changes. That gets evaluated at your in-person consultation, with an exam and your test results in hand, not before you travel."},
        {"q": "Can I combine it with another surgery on the same trip?",
         "a": "Sometimes, but your surgeon makes that call with your pre-op tests in hand, not your calendar. The CDC points to obesity and long, "
              "combined surgeries as preventable risk factors, which is why that decision is made carefully."}],
    "mamoplastia-de-aumento": [
        {"q": "If my breasts are sagging, will an implant lift them?",
         "a": "Not on its own. An implant adds volume, but real sagging from pregnancy, breastfeeding or weight changes is corrected by a "
              '<a href="breast-lift-medellin.html">breast lift</a>, with or without implants. Your surgeon tells you which one you need at the consultation.'}],
    "abdominoplastia": [
        {"q": "Is a tummy tuck the same as a mini tummy tuck?",
         "a": 'No. A <a href="mini-tummy-tuck-medellin.html">mini tummy tuck</a> treats mild excess skin only below the belly button, with a smaller scar, '
              "and runs about 2 hours with 10 to 14 days of downtime. A full tummy tuck addresses skin, fat and, when needed, the separation of the "
              "abdominal muscles. Your surgeon decides which one fits you at the consultation."}],
    "mommy-makeover": [
        {"q": "Is it safe to do breasts and abdomen on the same day?",
         "a": "Only if your health allows it and the resulting surgery time is reasonable. If not, your surgeon splits it into stages. That call depends "
              "on your pre-op tests, not on whether you already booked the flight."}],
}
FICHAS_VIAJE = ["rinoplastia", "liposuccion", "lipo-360", "lipotransferencia-glutea", "abdominoplastia", "mamoplastia-de-aumento", "mommy-makeover"]
COSTO_DE = {"lipo-360": "liposuccion"}  # lipo 360 se compara con la liposucción de la ASPS


def extra_ficha(b, p, e):
    """Para las fichas en inglés más buscadas: ("In short" en HTML, sección de viaje en HTML, preguntas extra) o None."""
    slug = p["slug"]
    if slug not in FICHAS_VIAJE:
        return None
    d = e["datos"]
    nombre = e["nombre"]
    n_min = b.G.minus(nombre)
    estadia = ESTADIA_EN.get(p["cat"], "2 to 3 weeks")
    corto = b.en_corto(nombre + ", <em>in short</em>.",
                       "At noon Clinic in Medellín, Colombia (Torre Médica El Tesoro 2, El Poblado), your %s is planned and performed by Dr. Fernando Ruiz, "
                       "plastic surgeon, always in licensed operating rooms (%s), never in a doctor's office. As a guide: %s in surgery, %s anesthesia, about "
                       "%s off work. If you fly in, plan to stay in Medellín about %s and fly home when your surgeon clears you. "
                       '<a href="plastic-surgery-medellin.html#trip">How the trip works</a>' % (
                           n_min, b.SEDE_QX, d[0], d[1].lower(), d[2].lower(), estadia), ceja="In short")
    base = COSTO_DE.get(slug, slug)
    costo = ""
    if base in ASPS_COSTO:
        usd, _, _, n_en = ASPS_COSTO[base]
        noon = desde_noon(base)
        costo = ('<li class="rev"><b>Cost reference</b><span>In the US, the average surgeon\'s fee for %s is USD {:,} according to the '
                 '<a class="ext" href="%s" target="_blank" rel="noopener">ASPS</a>, not counting anesthesia or the operating room. %s '
                 '<a href="plastic-surgery-medellin.html#cost">Cost comparison</a></span></li>').format(usd) % (
            n_en.lower() if base != "lipotransferencia-glutea" else "a BBL", asps_url(base),
            ("At noon, year-end prices (surgeries before January 15, 2027, paid in Colombian pesos): %s." % noon) if noon else
            "At noon you receive a written quote after your consultation.")
    viaje = ('<ul class="lineas">'
             '<li class="rev"><b>Stay in Medellín</b><span>About %s for this surgery, so your first follow-ups happen before you fly (our reference for %s surgery).</span></li>'
             '<li class="rev"><b>Flying home</b><span>%s</span></li>'
             '<li class="rev"><b>Before you buy tickets</b><span>A video pre-consultation with our medical team and a written estimate. Your in-person consultation '
             'with Dr. Fernando Ruiz confirms the plan when you arrive.</span></li>%s</ul>'
             '<a class="enlace rev" href="plastic-surgery-medellin.html">Plastic surgery in Medellín, Colombia: the complete guide for international patients</a>') % (
        estadia, {"rostro": "face", "senos": "breast", "cuerpo": "body contouring", "combinadas": "combined"}.get(p["cat"], "body"), fuentes_vuelo_en(), costo)
    preguntas = [{"q": "How many days should I stay in Medellín after %s?" % ("a " + n_min if slug in ("rinoplastia", "mommy-makeover", "abdominoplastia") else n_min),
                  "a": "Our reference is about %s, which leaves room for your first follow-up visits before you fly. Your surgeon confirms the exact date in "
                       "Medellín, based on how you are healing. As a general reference, ASPS suggests waiting %s after this kind of procedure before flying." % (
                           estadia, VUELO_ASPS.get(p["cat"], "5 to 7 days"))}] + FAQ_VIAJE.get(slug, [])
    return corto, viaje, preguntas


# ---------------------------------------------------------------- 1. PÁGINA MADRE INTERNACIONAL (inglés)
def _n(x, lang="en"):
    s = "{:,}".format(int(x))
    return s.replace(",", ".") if lang == "es" else s


def madre_en(b, bloques_catalogo, wa_en):
    """Cuerpo y JSON-LD de /plastic-surgery-medellin. bloques_catalogo = las categorías con su lista de cirugías (fichas_en.py)."""
    FE = b.FE
    cx = [c for c in b.CIRUGIAS_NOON if FE.en_de(c["slug"])]

    def enlace(slug):
        return '<a href="%s">%s</a>' % (FE.en_de(slug), FE.FICHAS_EN[slug]["nombre"])

    corto = b.en_corto("Plastic surgery in Medellín, <em>in short</em>.",
                       "noon Clinic is a plastic surgery and aesthetic medicine clinic in El Poblado, Medellín, Colombia. Surgery is planned and performed by "
                       "Dr. Fernando Ruiz, a plastic, aesthetic and reconstructive surgeon listed in ReTHUS (Colombia's official registry of health "
                       "professionals), always in licensed operating rooms (%s), never in a doctor's office. Non-surgical treatments are done by "
                       "Dr. Valeria Enciso, aesthetic physician. Patients from abroad start with a video pre-consultation and a written estimate, have their "
                       "in-person consultation when they arrive, and stay about 1 to 3 weeks depending on the surgery." % b.SEDE_QX, ceja="In short")
    nav = b.subnav([("doctors", "Doctors"), ("procedures", "Procedures"), ("trip", "Your trip"), ("stay", "How long to stay"), ("safety", "Safety"),
                    ("cost", "Cost"), ("guides", "Guides"), ("preguntas", "FAQ")]).replace('aria-label="En esta página"', 'aria-label="On this page"')
    medicos = b.seccion("Your doctors", "Who treats <em>you</em>.", b.lineas([
        ("Dr. Fernando Ruiz · Plastic surgeon", "Plastic, aesthetic and reconstructive surgeon, listed in ReTHUS. He examines you at your in-person "
                                                 "consultation, operates, and follows your recovery until he clears you."),
        ("Dr. Valeria Enciso · Aesthetic physician", 'Non-surgical treatments: botulinum toxin, fillers, biostimulators, skin, laser and wellness. '
                                                     '<a href="aesthetic-medicine-medellin.html">Aesthetic medicine in Medellín</a>.')])
        + '<p class="pista rev">You can look up any doctor in Colombia, including ours, in the <a class="ext" href="%s" target="_blank" rel="noopener">ReTHUS public search</a> '
          '(in Spanish). <a href="about-noon-clinic.html">About noon Clinic</a> · <a href="why-noon-clinic.html">Why noon</a></p>' % RETHUS, sid="doctors")
    procedimientos = ('<div id="procedures"></div>' + b.frase("Procedures", "%d surgeries, each with its own page." % len(cx),
                                                            "Face, breasts, body contouring and combined procedures. Every page lists duration, anesthesia, downtime and recovery."))
    pasos = [
        ("Message us", "Tell us which surgery you're interested in and when you'd like to come. We reply on WhatsApp within minutes during business hours."),
        ("Video pre-consultation", "With our medical team: you send your photos and ask your questions. It is not a diagnosis."),
        ("Your written estimate", "You have it before you buy your ticket, and we help you line up your dates so consultation, surgery and follow-ups fit into one trip."),
        ("Fly to Medellín", "You land at José María Córdova International Airport (MDE) in Rionegro, about 35 km away: roughly 45 to 60 minutes by road through "
                            "the Túnel de Oriente, more at rush hour. There are nonstop flights from several US cities, such as New York (JFK, about 5 h 30) "
                            "and Houston (IAH, about 4 h 40); check current schedules with your airline."),
        ("Entry to Colombia", "With a US passport you don't need a tourist visa and can stay up to 90 days; Colombian rules list medical treatment among the "
                              "activities allowed as a tourist. If you are also Colombian, you must enter and leave on your Colombian passport. Check current "
                              "requirements before you travel."),
        ("In-person consultation and pre-op tests", "Dr. Fernando Ruiz examines you and confirms the plan. Pre-op tests are mandatory: if they are not in order, "
                                                   "surgery is postponed."),
        ("Surgery", "In the licensed operating rooms of %s, never in a doctor's office. An adult companion stays with you for the first days." % b.SEDE_QX),
        ("Follow-ups and flying home", "Follow-ups happen in Medellín until your surgeon clears you to fly. Once you're home, we stay in touch by WhatsApp or "
                                       "video call; for an emergency, go to the nearest ER."),
    ]
    viaje = b.seccion("Your trip", "Step by step, <em>from home to Medellín</em>.",
                      '<ol class="tiempo num">%s</ol>' % "".join('<li class="rev"><b>%s</b><span>%s</span></li>' % x for x in pasos)
                      + '<a class="enlace rev" href="international-patients.html">International patients: city guides and trip planning</a>', "marfil", sid="trip")
    cats = [("rostro", "Face"), ("senos", "Breasts"), ("cuerpo", "Body contouring"), ("combinadas", "Combined and intimate")]
    filas = [("%s · %s" % (n, ESTADIA_EN[k]), ", ".join(enlace(c["slug"]) for c in cx if c["cat"] == k)) for k, n in cats]
    filas.append(("Aesthetic medicine · same day or a few days", 'Botulinum toxin, fillers and skin treatments usually fit into a short trip. '
                                                                 '<a href="aesthetic-medicine-medellin.html">See treatments</a>.'))
    estadia = b.seccion("How long to stay", "How many days in <em>Medellín</em>.",
                        b.lineas(filas) + '<p class="sub rev">%s</p><p class="pista rev">These are noon\'s reference stays, the same on every procedure page. '
                        'They leave room for your first follow-ups before you fly; your surgeon confirms the exact date. '
                        '<a href="how-long-to-stay-in-colombia-after-plastic-surgery.html">How long to stay in Colombia after plastic surgery</a></p>' % fuentes_vuelo_en(),
                        sid="stay")
    seguridad = b.seccion("Safety", "What to check <em>before you book</em>.", b.lineas([
        ('<a class="ext" href="%s" target="_blank" rel="noopener">ReTHUS ↗</a>' % RETHUS,
         "Colombia's Ministry of Health registry of health professionals: it is where a doctor's plastic surgery specialty is confirmed."),
        ('<a class="ext" href="%s" target="_blank" rel="noopener">REPS ↗</a>' % REPS,
         "The Ministry of Health registry of licensed providers: it tells you whether the facility where you will have surgery is licensed (habilitada)."),
        ('<a class="ext" href="%s" target="_blank" rel="noopener">SCCP ↗</a>' % SCCP,
         "The Colombian Society of Plastic Surgery is a private professional society. Membership is a reference, but it does not replace ReTHUS."),
        ("The real risks",
         'The <a class="ext" href="%s" target="_blank" rel="noopener">CDC</a> documented 93 deaths of US citizens after cosmetic surgery in the Dominican '
         "Republic between 2009 and 2022. In the cases reviewed in detail, the main causes were fat embolism and blood clots, and nearly all fat embolism "
         "cases involved liposuction combined with fat transfer to the buttocks. The CDC points to obesity and several procedures in one long surgery as "
         'preventable risk factors, not the country. <a class="ext" href="%s" target="_blank" rel="noopener">ASPS</a> notes that infection is the most common '
         "complication among patients who go abroad for cosmetic surgery." % (CDC_MMWR, ASPS_VIAJE)),
        ("What we do about it", "Mandatory pre-op tests, the same surgeon from consultation to discharge, licensed operating rooms only, and your surgeon "
                                "decides with your tests in hand what can be combined in one surgery and what is done in stages.")])
        + '<a class="enlace rev" href="how-to-choose-a-plastic-surgeon-in-medellin.html">How to choose a plastic surgeon in Medellín</a>'
        + '<a class="enlace rev" href="red-flags-medical-tourism-plastic-surgery.html">Red flags in medical tourism</a>', "marfil", sid="safety")
    filas_c = []
    for slug in ["mamoplastia-de-aumento", "mastopexia", "lipotransferencia-glutea", "liposuccion", "abdominoplastia", "rinoplastia"]:
        usd, _, _, n_en = ASPS_COSTO[slug]
        noon = desde_noon(slug)
        filas_c.append(('%s' % enlace(slug if slug != "mastopexia" else "mastopexia"),
                        'US average surgeon\'s fee: <a class="ext" href="%s" target="_blank" rel="noopener">USD %s (ASPS)</a>. noon: %s' % (
                            asps_url(slug), _n(usd), (noon + ", for surgeries before January 15, 2027.") if noon else "written quote after your consultation.")))
    costo = b.seccion("Cost", "US average vs. <em>what noon publishes</em>.",
                      '<p class="sub rev">The US figures are the average surgeon\'s fee published by the American Society of Plastic Surgeons (ASPS): they do not '
                      'include anesthesia, the operating room or other expenses. noon\'s figures are the year-end prices noon already publishes, in Colombian pesos, '
                      'with what each one includes. We don\'t convert them to dollars: your bank does that at the day\'s rate.</p>'
                      + b.lineas(filas_c)
                      + '<p class="pista rev">Not included in noon\'s prices: flights, lodging, meals, local transport, pre-op tests, take-home medication, '
                        'your companion\'s expenses and the consultation. Every price is confirmed in writing after your in-person consultation. '
                        '<a href="plastic-surgery-in-colombia-cost-what-the-price-depends-on.html">What the price of plastic surgery in Colombia depends on</a></p>',
                      sid="cost")
    guias = [g for g in b.GUIAS if g["lang"] == "en"]
    lista_g = '<ul class="lineas">%s</ul>' % "".join('<li class="rev"><b><a href="%s.html">%s</a></b><span>%s</span></li>' % (
        g["slug"], re.sub("<[^>]+>", "", re.sub(r"<br\s*/?>", " ", g["h1"])).strip(), g["descripcion"]) for g in guias)
    cifras = ('<a class="enlace rev" href="plastic-surgery-in-colombia-facts-and-figures.html">Plastic surgery in Colombia: 2026 facts and figures</a>')
    lecturas = b.seccion("Guides", "Read before you <em>travel</em>.", cifras + lista_g, sid="guides")
    preguntas = faq_madre(b)
    cuerpo = (corto + nav + medicos + procedimientos + bloques_catalogo + viaje + estadia + seguridad + costo + lecturas
              + b.seccion("FAQ", "What people traveling from <em>abroad ask</em>.", b.faq([("", q, a, []) for q, a in preguntas]) + b.ACTUALIZADO_EN, "marfil", sid="preguntas")
              + b.cierre("Plan your <em>surgery</em>", "Message us on WhatsApp at %s: we start with your video pre-consultation and help you line up your dates." % b.TEL_VISIBLE,
                         '<a class="boton lleno" href="%s" target="_blank" rel="noopener">WhatsApp %s</a>' % (wa_en, b.TEL_VISIBLE), fondo="seda-oscura", nota=b.NOTA_WA_EN))
    url = b.DOMINIO + "/plastic-surgery-medellin"
    clinica = {k: b.CLINICA_LD[k] for k in ("@type", "@id", "name", "url", "telephone", "address", "medicalSpecialty")}
    clinica["areaServed"] = [{"@type": "City", "name": "Medellín"}, {"@type": "Country", "name": "Colombia"}, {"@type": "Country", "name": "United States"}]
    esquema = [
        {"@context": "https://schema.org", "@type": "MedicalWebPage", "url": url, "name": "Plastic surgery in Medellín, Colombia", "inLanguage": "en-US",
         "about": {"@type": "MedicalSpecialty", "name": "Plastic surgery"}, "specialty": "PlasticSurgery", "dateModified": "__FECHA__",
         "audience": {"@type": "Patient", "geographicArea": {"@type": "Country", "name": "United States"}},
         "publisher": {"@id": b.DOMINIO + "/#clinica"}, "mainEntity": {"@id": b.DOMINIO + "/#clinica"},
         "hasPart": [{"@type": "MedicalProcedure", "name": FE.FICHAS_EN[c["slug"]]["nombre"], "url": b.DOMINIO + "/" + FE.en_de(c["slug"])[:-5]} for c in cx],
         "citation": [ASPS_VIAJE, CDC_VIAJE, CDC_MMWR, ISAPS_URL] + [asps_url(s) for s in ASPS_COSTO]},
        dict({"@context": "https://schema.org"}, **clinica),
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "noon Clinic", "item": b.DOMINIO + "/about-noon-clinic"},
            {"@type": "ListItem", "position": 2, "name": "Plastic surgery in Medellín, Colombia", "item": url}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in preguntas]},
    ]
    return cuerpo, esquema


def faq_madre(b):
    costo = ("The American Society of Plastic Surgeons (ASPS) publishes the average US surgeon's fee alone, for example USD 8,174 for a tummy tuck and "
             "USD 4,875 for breast augmentation with implants, without anesthesia or the operating room. ")
    noon = desde_noon("mamoplastia-de-aumento")
    costo += (("At noon, year-end prices for surgeries before January 15, 2027 include surgeon, operating room with anesthesia and more; for example, "
               "breast augmentation from %s. " % cop(LP.PROMOS["mamoplastia-de-aumento"]["precio"])) if noon else "")
    costo += "Every price is confirmed in writing after your in-person consultation."
    return [
        ("Is it safe to get plastic surgery in Medellín, Colombia?",
         "It depends on who operates, where and what is combined, more than on the country. Check that the surgeon has the plastic surgery specialty in "
         "ReTHUS and that the facility is licensed in REPS. The CDC points to obesity and several procedures in one long surgery as preventable risk factors. "
         "At noon, pre-op tests are mandatory and surgery happens only in licensed operating rooms (Q2)."),
        ("How do I check a plastic surgeon in Colombia?",
         "Search the doctor's name in ReTHUS, the Ministry of Health registry, and confirm the plastic surgery specialty. The SCCP is a private professional "
         "society: membership helps, but it does not replace ReTHUS. To check the facility, use REPS."),
        ("Who are the doctors at noon Clinic?",
         "Dr. Fernando Ruiz, plastic, aesthetic and reconstructive surgeon listed in ReTHUS, does every surgery from consultation to discharge. "
         "Dr. Valeria Enciso, aesthetic physician, does the non-surgical treatments."),
        ("How long should I stay in Medellín after plastic surgery?",
         "Our reference is 1 to 2 weeks for face and breast surgery and 2 to 3 weeks for body contouring and combined surgery. ASPS suggests waiting 5 to 7 "
         "days after body procedures and 7 to 10 days after facial procedures before flying. Your surgeon sets the date at a follow-up."),
        ("How much does plastic surgery in Medellín cost compared with the US?", costo),
        ("Do I need a visa to have surgery in Colombia?",
         "With a US passport you don't need a tourist visa and can stay up to 90 days; medical treatment is among the activities allowed as a tourist. "
         "Dual citizens must enter and leave on their Colombian passport. Check current requirements before you travel."),
        ("Can I have my consultation online?",
         "You can start with a video pre-consultation with our medical team and get a written estimate before you fly. The consultation that confirms your "
         "plan is in person in Medellín with Dr. Fernando Ruiz: nobody is diagnosed or approved for surgery over WhatsApp."),
        ("Where is the surgery performed?",
         "In the licensed operating rooms of Q2 in Medellín, never in a doctor's office. Consultations are at Torre Médica El Tesoro 2, office 1860, "
         "El Poblado, Medellín."),
        ("What follow-up do I get once I'm back home?",
         "Follow-ups happen in Medellín until your surgeon clears you to fly. Once you're home, we stay in touch by WhatsApp or video call. If you need to be "
         "seen in person, see a local doctor; for an emergency, go to the nearest ER."),
    ]


# ---------------------------------------------------------------- 2. CIFRAS 2026 (español e inglés)
CIFRAS = {"es": "cirugia-estetica-en-colombia-en-cifras.html", "en": "plastic-surgery-in-colombia-facts-and-figures.html"}


def _pct(a, total):
    return "%.1f" % (100.0 * a / total)


def cifras(b):
    """Escribe las dos páginas de cifras y devuelve {español: inglés} para el hreflang del sitemap."""
    for lang in ("es", "en"):
        es = lang == "es"
        N = (lambda x: _n(x, "es")) if es else (lambda x: _n(x))
        pct_mundo = _pct(CO["total"], CO["mundo"]).replace(".", "," if es else ".")
        ext = lambda u, t: '<a class="ext" href="%s" target="_blank" rel="noopener">%s</a>' % (u, t)
        if es:
            titulo, desc = ("Cirugía estética en Colombia en cifras 2026",
                            "Cirugía estética en Colombia en cifras: 490.944 procedimientos en 2024 (ISAPS), 30 % de pacientes extranjeros y 26.786 entradas por tratamiento médico en 2025.")
            corto_t = "Colombia, <em>en corto</em>."
            corto = ("Según la encuesta mundial de la ISAPS (Sociedad Internacional de Cirugía Plástica Estética), publicada en junio de 2025, en Colombia se hicieron "
                     "unos %s procedimientos estéticos en 2024: %s cirugías y %s procedimientos sin cirugía. En promedio, el %s %% de los pacientes venía de otro "
                     "país, más del doble del promedio mundial (%s %%). Migración Colombia registró %s entradas de extranjeros por tratamiento médico en 2025, "
                     "%s de ellas de ciudadanos de Estados Unidos.") % (N(CO["total"]), N(CO["quirurgicos"]), N(CO["no_quirurgicos"]), CO["extranjeros_prom"],
                                                                        CO["mundo_prom"], N(MIG["medico"]), N(MIG["eeuu"]))
        else:
            titulo, desc = ("Plastic surgery in Colombia: 2026 facts and figures",
                            "Plastic surgery in Colombia in numbers: 490,944 aesthetic procedures in 2024 (ISAPS), 30% foreign patients and 26,786 medical-treatment entries in 2025.")
            corto_t = "Colombia, <em>in short</em>."
            corto = ("According to the global survey of ISAPS (International Society of Aesthetic Plastic Surgery), published in June 2025, about %s aesthetic "
                     "procedures were performed in Colombia in 2024: %s surgical and %s non-surgical. On average, %s%% of patients came from another country, "
                     "more than double the world average (%s%%). Migración Colombia recorded %s entries of foreigners for medical treatment in 2025, %s of them "
                     "US citizens.") % (N(CO["total"]), N(CO["quirurgicos"]), N(CO["no_quirurgicos"]), CO["extranjeros_prom"].replace(",", "."),
                                        CO["mundo_prom"].replace(",", "."), N(MIG["medico"]), N(MIG["eeuu"]))
        f_isaps = ext(ISAPS_PDF, "ISAPS International Survey 2024" if not es else "ISAPS, encuesta mundial 2024")
        f_mig = ext(MIGRACION_PDF, "Migración Colombia, flujos migratorios de extranjeros, cierre de 2025" if es else "Migración Colombia, foreign migration flows, 2025 year-end report")
        f_asps = ext(ASPS_2024, "ASPS, estadísticas 2024" if es else "ASPS 2024 Procedural Statistics")
        s_mundo = b.lineas(
            [((("%s procedimientos" if es else "%s procedures") % N(CO["total"])),
              ("Alrededor del %s %% de los %s que la ISAPS estima en el mundo." if es else "About %s%% of the %s ISAPS estimates worldwide.") % (pct_mundo, N(CO["mundo"])))]
            + [((r[0] if es else r[1]), (("%s procedimientos." if es else "%s procedures.") % N(r[2]))) for r in RANKING]
            + [(("Puesto %d del mundo por número de cirujanos plásticos" if es else "%dth in the world by number of plastic surgeons") % CO["puesto_cirujanos"],
                ("La ISAPS estima %s cirujanos plásticos activos en Colombia." if es else "ISAPS estimates %s practicing plastic surgeons in Colombia.") % N(CO["cirujanos"]))])
        s_top = (b.lineas([((n_es if es else n_en), ("%s (%s %% de las cirugías)" if es else "%s (%s%% of surgeries)") % (
                    N(x), _pct(x, CO["quirurgicos"]).replace(".", "," if es else "."))) for n_es, n_en, x in TOP_CX], numerar=True)
                 + '<p class="sub rev">%s</p>' % (("También: %s." if es else "Also: %s.") % "; ".join("%s, %s" % ((a if es else bb), N(x)) for a, bb, x in OTRAS_CX))
                 + '<h3 class="rev">%s</h3>' % ("Sin cirugía" if es else "Non-surgical")
                 + b.lineas([((n_es if es else n_en), ("%s (%s %% de los procedimientos sin cirugía)" if es else "%s (%s%% of non-surgical procedures)") % (
                     N(x), _pct(x, CO["no_quirurgicos"]).replace(".", "," if es else "."))) for n_es, n_en, x in TOP_NQ], numerar=True))
        if es:
            s_ext = b.lineas([
                ("%s %% de pacientes extranjeros (promedio)" % CO["extranjeros_prom"], "La mediana fue %s %%. El promedio mundial: %s %%. Los países de origen más citados: %s. Fuente: %s." % (
                    CO["extranjeros_med"], CO["mundo_prom"], ORIGEN[0], f_isaps)),
                ("%s entradas por tratamiento médico en 2025" % N(MIG["medico"]), "Extranjeros que entraron a Colombia con ese motivo. Por nacionalidad: Estados Unidos %s, Países Bajos %s, Panamá %s. Cuenta todo tratamiento médico, no solo cirugía estética. Fuente: %s." % (
                    N(MIG["eeuu"]), N(MIG["paises_bajos"]), N(MIG["panama"]), f_mig)),
                ("%s registros en el aeropuerto de Rionegro" % N(MIG["rionegro"]), "Movimientos de extranjeros por el José María Córdova, el aeropuerto de Medellín, en 2025: el segundo del país después de El Dorado. Fuente: %s." % f_mig)])
            s_lugar = ('<p class="sub rev">Según la ISAPS, en Colombia el %s %% de los procedimientos estéticos de 2024 se hizo en consultorio, el %s %% en hospital '
                       'y el %s %% en un centro quirúrgico independiente. Esa cuenta incluye también los procedimientos sin cirugía (toxina botulínica, rellenos, láser), que sí '
                       'se hacen en consultorio. Una cirugía, en cambio, va en una sede habilitada para cirugía: se verifica en el %s del Ministerio de Salud. En noon '
                       'las cirugías se hacen solo en las salas de cirugía habilitadas de %s, nunca en un consultorio.</p>') % (LUGAR[0], LUGAR[1], LUGAR[2], ext(REPS, "REPS"), b.SEDE_QX)
            s_eeuu = (b.lineas([(n_es, "%s cirugías en 2024" % N(x)) for n_es, n_en, x in ASPS_TOP], numerar=True)
                      + '<p class="sub rev">En 2024 se hicieron cerca de 1,6 millones de cirugías cosméticas en Estados Unidos (%s). Promedio del honorario del cirujano '
                        'según la ASPS (sin anestesia, quirófano ni otros gastos): %s.</p>' % (f_asps, "; ".join(
                            '%s, %s' % (v[2].lower() if k != "lipotransferencia-glutea" else "lipotransferencia glútea (BBL)", ext(asps_url(k), "USD " + _n(v[0], "es")))
                            for k, v in ASPS_COSTO.items())))
            s_vuelo = ('<p class="sub rev">La %s sugiere esperar de 5 a 7 días después de procedimientos de cuerpo, como liposucción o aumento de senos, y de 7 a 10 días '
                       'después de procedimientos de cara antes de volar. El %s sugiere aplazar el vuelo de 10 a 14 días después de una cirugía mayor, sobre todo de '
                       'tórax. Según un cirujano de la ASPS, el riesgo de coágulos por inmovilidad es mayor en las %s. Las fuentes no coinciden: la fecha la '
                       'pone tu cirujano en un control.</p>') % (ext(ASPS_VIAJE, "ASPS"), ext(CDC_VIAJE, "CDC"), ext(ASPS_COAGULOS, "seis semanas siguientes a la cirugía"))
            metodo = ('<ul class="lineas">'
                      '<li class="rev"><b>ISAPS</b><span>%s (publicada el 19 de junio de 2025, datos de 2024). Son estimaciones: ISAPS proyecta cada país con las respuestas '
                      'de 2.975 cirujanos plásticos y el número estimado de cirujanos activos. Página de Colombia (p. 27), rankings (pp. 55-60), lugar del procedimiento '
                      '(p. 78) y turismo médico (pp. 79-80).</span></li>'
                      '<li class="rev"><b>Migración Colombia</b><span>%s (p. 14 y tabla 1).</span></li>'
                      '<li class="rev"><b>ASPS</b><span>%s (comunicado del 25 de junio de 2025) y páginas de costo de cada cirugía.</span></li>'
                      '<li class="rev"><b>Viaje</b><span>%s y %s.</span></li></ul>'
                      '<p class="pista rev">Fuentes abiertas y leídas el %s. Puedes citar esta página así: noon Clinic, "Cirugía estética en Colombia en cifras 2026", '
                      'noon.clinic/cirugia-estetica-en-colombia-en-cifras, con la fuente original de cada dato.</p>') % (
                f_isaps, f_mig, f_asps, ext(ASPS_VIAJE, "ASPS, turismo de cirugía cosmética"), ext(CDC_VIAJE, "CDC, turismo médico"), REVISADO_ES)
            secciones = [("Colombia en el mundo", "Dónde está <em>Colombia</em>.", s_mundo, ""),
                         ("Lo que más se hace", "Las cirugías <em>más comunes</em>.", s_top, "marfil"),
                         ("Pacientes de otros países", "Quién viene <em>de afuera</em>.", s_ext, ""),
                         ("Dónde se hace", "Consultorio, hospital <em>o centro quirúrgico</em>.", s_lugar, "marfil"),
                         ("Estados Unidos como referencia", "Qué pasa <em>en EE. UU.</em>", s_eeuu, ""),
                         ("Volar después de operarse", "Lo que dicen <em>ASPS y CDC</em>.", s_vuelo, "marfil"),
                         ("Fuentes y método", "De dónde sale <em>cada dato</em>.", metodo, "")]
            preguntas = [
                ("¿Cuántas cirugías estéticas se hacen en Colombia al año?",
                 "Según la ISAPS, en 2024 se hicieron en Colombia unos %s procedimientos estéticos: %s cirugías y %s procedimientos sin cirugía. Son estimaciones "
                 "de la encuesta mundial de la ISAPS, publicada en junio de 2025." % (N(CO["total"]), N(CO["quirurgicos"]), N(CO["no_quirurgicos"]))),
                ("¿Cuál es la cirugía estética más común en Colombia?",
                 "La liposucción: %s en 2024, según la ISAPS. Le siguen el aumento de senos (%s), la cirugía de párpados (%s), el aumento de glúteos (%s) y la "
                 "abdominoplastia (%s)." % tuple(N(x) for _, _, x in TOP_CX)),
                ("¿En qué puesto está Colombia en cirugía estética en el mundo?",
                 "Por total de procedimientos no está entre los 10 primeros de la ISAPS, pero es 8.º en liposucción, 10.º en aumento de senos y 9.º en cirugías de "
                 "cuerpo y extremidades. Y es de los países con más pacientes extranjeros: 30 %% en promedio, frente a %s %% en el mundo." % CO["mundo_prom"]),
                ("¿Cuántos extranjeros vienen a Colombia por tratamiento médico?",
                 "Migración Colombia registró %s entradas de extranjeros con el motivo tratamiento médico en 2025. La nacionalidad más frecuente fue la de Estados "
                 "Unidos, con %s. La cifra incluye todo tratamiento médico, no solo cirugía estética." % (N(MIG["medico"]), N(MIG["eeuu"]))),
                ("¿Cuánto cuesta una cirugía plástica en Estados Unidos?",
                 "La ASPS publica el promedio del honorario del cirujano, sin anestesia ni quirófano: por ejemplo, USD 8.174 por una abdominoplastia, USD 4.711 por "
                 "una liposucción y USD 4.875 por un aumento de senos con implantes."),
            ]
            hero_t, hero_s, ceja = "Cirugía estética en Colombia <em>en cifras</em>.", "Los datos públicos más recientes, con su fuente y su fecha.", "Datos 2026"
            enlaces = ('<a class="enlace rev" href="cirugia-plastica.html">Cirugía plástica en Medellín</a>'
                       '<a class="enlace rev" href="pacientes-internacionales.html">Si vives en Estados Unidos</a>')
        else:
            s_ext = b.lineas([
                ("%s%% foreign patients (average)" % CO["extranjeros_prom"].replace(",", "."), "The median was %s%%. The world average: %s%%. Most frequently cited countries of origin: %s. Source: %s." % (
                    CO["extranjeros_med"].replace(",", "."), CO["mundo_prom"].replace(",", "."), ORIGEN[1], f_isaps)),
                ("%s medical-treatment entries in 2025" % N(MIG["medico"]), "Foreigners who entered Colombia for medical treatment. By nationality: United States %s, Netherlands %s, Panama %s. It counts all medical treatment, not only cosmetic surgery. Source: %s." % (
                    N(MIG["eeuu"]), N(MIG["paises_bajos"]), N(MIG["panama"]), f_mig)),
                ("%s records at the Rionegro airport" % N(MIG["rionegro"]), "Movements of foreigners through José María Córdova, Medellín's airport, in 2025: the second in the country after El Dorado (Bogotá). Source: %s." % f_mig)])
            s_lugar = ('<p class="sub rev">According to ISAPS, in Colombia %s%% of 2024 aesthetic procedures took place in an office facility, %s%% in a hospital and %s%% in '
                       'a free-standing surgical center. That count includes non-surgical procedures (botulinum toxin, fillers, laser), which are done in an office. Surgery, '
                       'instead, belongs in a facility licensed for surgery, which you can check in the Ministry of Health %s registry. At noon, surgery happens only in '
                       'the licensed operating rooms of %s, never in a doctor\'s office.</p>') % (LUGAR[0].replace(",", "."), LUGAR[1].replace(",", "."), LUGAR[2].replace(",", "."), ext(REPS, "REPS"), b.SEDE_QX)
            s_eeuu = (b.lineas([(n_en, "%s surgeries in 2024" % N(x)) for n_es, n_en, x in ASPS_TOP], numerar=True)
                      + '<p class="sub rev">Nearly 1.6 million cosmetic surgical procedures were performed in the US in 2024 (%s). Average surgeon\'s fee according to ASPS '
                        '(no anesthesia, operating room or other expenses): %s. <a href="plastic-surgery-medellin.html#cost">Compare with noon</a></p>' % (f_asps, "; ".join(
                            '%s, %s' % (v[3].lower() if k != "lipotransferencia-glutea" else "Brazilian butt lift (BBL)", ext(asps_url(k), "USD " + _n(v[0]))) for k, v in ASPS_COSTO.items())))
            s_vuelo = '<p class="sub rev">%s</p>' % fuentes_vuelo_en()
            metodo = ('<ul class="lineas">'
                      '<li class="rev"><b>ISAPS</b><span>%s (published June 19, 2025, 2024 data). These are estimates: ISAPS projects each country from the answers '
                      'of 2,975 plastic surgeons and the estimated number of practicing surgeons. Colombia page (p. 27), rankings (pp. 55-60), procedure location '
                      '(p. 78) and medical tourism (pp. 79-80).</span></li>'
                      '<li class="rev"><b>Migración Colombia</b><span>%s (p. 14 and table 1), in Spanish.</span></li>'
                      '<li class="rev"><b>ASPS</b><span>%s (press release of June 25, 2025) and each procedure\'s cost page.</span></li>'
                      '<li class="rev"><b>Travel</b><span>%s and %s.</span></li></ul>'
                      '<p class="pista rev">Sources opened and read on %s. You can cite this page as: noon Clinic, "Plastic surgery in Colombia: 2026 facts and figures", '
                      'noon.clinic/plastic-surgery-in-colombia-facts-and-figures, along with each figure\'s original source.</p>') % (
                f_isaps, f_mig, f_asps, ext(ASPS_VIAJE, "ASPS briefing paper on cosmetic surgery tourism"), ext(CDC_VIAJE, "CDC, medical tourism"), REVISADO_EN)
            secciones = [("Colombia in the world", "Where <em>Colombia</em> stands.", s_mundo, ""),
                         ("Most common", "The most common <em>procedures</em>.", s_top, "marfil"),
                         ("Patients from abroad", "Who comes <em>from abroad</em>.", s_ext, ""),
                         ("Where it happens", "Office, hospital <em>or surgical center</em>.", s_lugar, "marfil"),
                         ("The US as a reference", "What happens <em>in the US</em>.", s_eeuu, ""),
                         ("Flying after surgery", "What <em>ASPS and the CDC</em> say.", s_vuelo, "marfil"),
                         ("Sources and method", "Where <em>each figure</em> comes from.", metodo, "")]
            preguntas = [
                ("How many cosmetic procedures are performed in Colombia each year?",
                 "According to ISAPS, about %s aesthetic procedures were performed in Colombia in 2024: %s surgical and %s non-surgical. These are estimates from "
                 "the ISAPS global survey published in June 2025." % (N(CO["total"]), N(CO["quirurgicos"]), N(CO["no_quirurgicos"]))),
                ("What is the most common cosmetic surgery in Colombia?",
                 "Liposuction: %s in 2024, according to ISAPS. It is followed by breast augmentation (%s), eyelid surgery (%s), buttock augmentation (%s) and "
                 "tummy tuck (%s)." % tuple(N(x) for _, _, x in TOP_CX)),
                ("How does Colombia rank worldwide in plastic surgery?",
                 "By total procedures it is not in the ISAPS top 10, but it ranks 8th for liposuction, 10th for breast augmentation and 9th for body and extremity "
                 "surgery. It is also one of the countries with the most foreign patients: 30%% on average, versus %s%% worldwide." % CO["mundo_prom"].replace(",", ".")),
                ("How many foreigners travel to Colombia for medical treatment?",
                 "Migración Colombia recorded %s entries of foreigners for medical treatment in 2025. The most frequent nationality was the United States, with %s. "
                 "The figure covers all medical treatment, not only cosmetic surgery." % (N(MIG["medico"]), N(MIG["eeuu"]))),
                ("How much does plastic surgery cost in the US?",
                 "ASPS publishes the average surgeon's fee alone, without anesthesia or the operating room: for example, USD 8,174 for a tummy tuck, USD 4,711 for "
                 "liposuction and USD 4,875 for breast augmentation with implants."),
            ]
            hero_t, hero_s, ceja = "Plastic surgery in Colombia, <em>in numbers</em>.", "The latest public figures, each with its source and date.", "2026 figures"
            enlaces = ('<a class="enlace rev" href="plastic-surgery-medellin.html">Plastic surgery in Medellín, Colombia</a>'
                       '<a class="enlace rev" href="international-patients.html">International patients</a>')
        cuerpo = (b.hero("seda-noche", ceja, hero_t, hero_s, "medio")
                  + b.en_corto(corto_t, corto + " " + enlaces, ceja="En corto" if es else "In short")
                  + "".join(b.seccion(c, t, x, cl) for c, t, x, cl in secciones)
                  + b.seccion("Preguntas" if es else "FAQ", "Preguntas <em>frecuentes</em>." if es else "Common <em>questions</em>.",
                              b.faq([("", q, a, []) for q, a in preguntas]) + (b.ACTUALIZADO if es else b.ACTUALIZADO_EN), "marfil", sid="preguntas")
                  + (b.cierre() if es else b.cierre("Plan your <em>surgery</em>", "Message us on WhatsApp at %s and we will plan your consultation with you." % b.TEL_VISIBLE,
                                                    '<a class="boton lleno" href="%s" target="_blank" rel="noopener">WhatsApp %s</a>' % (b.wa(en=True), b.TEL_VISIBLE),
                                                    fondo="seda-oscura", nota=b.NOTA_WA_EN)))
        url = b.DOMINIO + "/" + CIFRAS[lang][:-5]
        esquema = [
            {"@context": "https://schema.org", "@type": "Article", "headline": titulo, "description": desc, "url": url, "inLanguage": "es-CO" if es else "en-US",
             "datePublished": "2026-11-30", "dateModified": "__FECHA__", "author": {"@id": b.DOMINIO + "/#clinica"}, "publisher": {"@id": b.DOMINIO + "/#clinica"},
             "about": {"@type": "Thing", "name": "Cirugía estética en Colombia" if es else "Plastic surgery in Colombia"},
             "citation": [ISAPS_PDF, MIGRACION_PDF, ASPS_2024, ASPS_VIAJE, CDC_VIAJE] + [asps_url(s) for s in ASPS_COSTO]},
            {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in preguntas]},
        ]
        b.pagina(CIFRAS[lang], titulo, desc, cuerpo, lang=lang, alterna=CIFRAS["en" if es else "es"], esquema=esquema, foto="seda-noche", og_tipo="article",
                 etiquetas={"seccion": "internacional" if not es else "blog", "tipo": "cifras"})
    return {CIFRAS["es"]: CIFRAS["en"]}
