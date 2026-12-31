# Temas · Agencia SEO de noon Clinic

Estados: `pendiente` · `en curso` · `publicado` · `en pausa (motivo)`.
Secciones A–E: público EE. UU., siempre ES + EN. Secciones F en adelante: ver la columna Público
(`colombia` = solo español; `eeuu` = ES + EN). Prioridad: la **lista de turnos** del final y después
la **lista de turnos 2** (sección J). **Desde el 29-nov-2026 va PRIMERO la lista de turnos 3 (sección K).** **Desde el 30-nov-2026 (ronda 2, pedido de Laura: que los
pacientes del extranjero vean a noon fuerte en cirugía plástica en Medellín) van PRIMERO los temas en inglés de la sección L, en
pareja ES + EN, alternando con K (ver `RUTINA.md`).**
**Desde el 7-nov-2026 solo se escriben temas `colombia`** (`INSTRUCCIONES.md` §0). Las secciones A–E
ya están publicadas y se quedan como están.

## Prioridad del plan (naziseo, desde el 11-dic-2026)

Sale del plan de 6 meses del 10-dic-2026 (32 búsquedas de pacientes extranjeros y 28 desde Medellín). Lo que más temen los
pacientes que vienen de afuera: cirujano falso, infecciones (CDC, jun-2026), trombos al volar, quedarse sin control al volver,
costos ocultos y mala coordinación. noon ya tiene guías para casi todo eso. Por eso, sin romper la ORDEN del 13-nov
(una pieza nueva solo si `dueno.py` dice que la búsqueda está libre):

1. **Primero las preguntas largas de pacientes que aún no tienen dueña.** Antes de cada una: `python3 _agencia-seo/dueno.py "<pregunta>"`.
   Candidatas (revisar una por una; si ya tiene dueña, se mejora esa página y no se escribe otra):
   - "cómo verificar que un cirujano plástico en Colombia es real" (si sale libre; si no, mejorar la dueña con los pasos ReTHUS, SCCP y quirófano habilitado).
   - "riesgo de trombosis al volar después de una cirugía plástica" (revisar antes `cuando-puedo-volar-despues-de-una-lipo`).
   - "qué pasa si tengo una complicación al volver a Estados Unidos" (revisar antes `controles-despues-de-operarme-en-colombia-al-volver-a-estados-unidos`).
   - "qué costos no incluye el precio de una cirugía en Colombia" (revisar antes `de-que-depende-el-precio-de-una-cirugia-plastica-en-colombia`). Ninguna cifra que no esté en `hechos.md`.
2. **No escribir más páginas de ciudad de EE. UU. ni nuevos pares ES/EN que repitan una página existente.** En enero (T11)
   naziseo une las 6 de ciudades en una guía "desde EE. UU." y los 5 pares repetidos en inglés.
3. **La medicina estética en Medellín pesa igual que la cirugía (Laura, 11-dic-2026).** Se puede escribir y mejorar sobre toxina
   botulínica, ácido hialurónico, bioestimuladores, melasma y los demás tratamientos de noon, siempre con `dueno.py` primero:
   si la búsqueda ya tiene dueña, se mejora esa página y no se crea otra.

## ORDEN DEL 13-NOV-2026 (Laura): FRENAR páginas nuevas parecidas a las que ya existen

Search Console (11-oct a 7-nov): 186 páginas, 8 clics, ninguna búsqueda sin la marca en primera página y 10 búsquedas
donde dos o más páginas de noon pelean entre sí. Hay muchas páginas y ninguna gana. Desde hoy:

1. **Una pieza nueva solo se escribe si su búsqueda NO tiene dueña.** Antes de escribir: `python3 _agencia-seo/dueno.py
   "<keyword>"` y la tabla "Dueña de cada búsqueda" de `search-console.md` (sección "Plan orgánico 13-nov-2026"). Si una
   ficha o una guía ya responde esa búsqueda (aunque sea en una pregunta), el tema pasa a `en pausa (ya tiene dueña: <slug>)`
   y NO se escribe.
2. **Nada de "<procedimiento>: qué incluye el precio" por cada cirugía.** Ya hay tres (general, abdominoplastia y aumento de
   senos) y cada ficha responde "¿Cuánto cuesta…?". Una más por procedimiento repite la pelea que se acaba de arreglar.
3. **Si ese día ningún tema pasa la prueba, no se escribe pieza nueva:** solo indexación y limpieza. No se inventa un tema
   para cumplir el ritmo.
4. **La prioridad es reforzar las 10 fichas en seguimiento** (`seguimiento-fichas.md`). Los refuerzos de fichas siguen la
   regla de `INSTRUCCIONES.md` §8 (la agencia diaria no toca fichas antes del 7-dic-2026). El refuerzo del 13-nov lo hizo la
   sesión con Laura: **no tocar títulos, h1 ni preguntas de esas fichas antes del 4-dic-2026.**
5. **Guía fusionada:** `/lipotransferencia-glutea-en-medellin` (D6, español) se fusionó en la ficha `/lipotransferencia-glutea`
   y redirige a ella. No volver a publicarla ni escribir otra guía con el nombre de un procedimiento + "en Medellín".

Por esta orden quedan `en pausa` J1, J2, J6, J7 y J9 (abajo). Siguen `pendiente` los que tienen ángulo propio y búsqueda sin
dueña: F6, G5, H5, H6, J3, J4, J5, J8 y J10.

## A. Páginas de ciudad (tipo "ciudad")
| # | Ciudad | Keyword ES | Keyword EN | Estado |
|---|---|---|---|---|
| A1 | miami | cirugía plástica en Medellín desde Miami | plastic surgery in Medellin from Miami | publicado 2026-10-02 |
| A2 | nueva-york | cirugía plástica en Colombia desde Nueva York | plastic surgery in Colombia from New York | publicado 2026-10-02 |
| A3 | orlando | operarse en Medellín desde Orlando | plastic surgery Medellin from Orlando | publicado 2026-10-02 |
| A4 | houston | cirugía plástica en Colombia desde Houston | plastic surgery in Colombia from Houston | publicado 2026-10-02 |
| A5 | atlanta | cirugía plástica en Medellín desde Atlanta | plastic surgery Medellin from Atlanta | publicado 2026-10-02 |
| A6 | boston | cirugía plástica en Colombia desde Boston | plastic surgery in Colombia from Boston | publicado 2026-10-02 |

## B. Logística del viaje (sirven a todas las ciudades)
| # | Keyword ES | Keyword EN | Estado |
|---|---|---|---|
| B1 | cuántos días quedarse en Colombia después de una cirugía plástica | how long to stay in Colombia after plastic surgery | publicado 2026-10-02 |
| B2 | cuándo puedo volar después de una lipo | when can I fly after liposuction | publicado 2026-10-03 |
| B3 | operarme en Colombia viviendo en Estados Unidos | getting plastic surgery in Colombia as a US resident | publicado 2026-10-02 |
| B4 | qué llevar para operarme en Medellín | what to pack for plastic surgery in Colombia | publicado 2026-10-04 |
| B5 | recuperación de cirugía plástica en Medellín: dónde quedarse | where to stay in Medellin to recover after surgery | publicado 2026-10-05 |
| B6 | controles después de operarme en Colombia al volver a EE. UU. | follow-up care at home after surgery in Colombia | publicado 2026-10-06 |
| B7 | viajar acompañada a una cirugía en Colombia | traveling with a companion for surgery abroad | publicado 2026-10-07 |

## C. Seguridad (clave en inglés)
| # | Keyword ES | Keyword EN | Estado |
|---|---|---|---|
| C1 | es seguro operarse en Colombia | is it safe to get plastic surgery in Colombia | publicado 2026-10-08 |
| C2 | cómo elegir cirujano plástico en Medellín | how to choose a plastic surgeon in Medellin | publicado 2026-10-09 |
| C3 | señales de alerta al operarse en el exterior | red flags medical tourism plastic surgery | publicado 2026-10-10 |

## D. Procedimiento + viaje
| # | Procedimiento | Keyword ES | Keyword EN | Estado |
|---|---|---|---|---|
| D1 | liposuccion | lipo en Medellín para pacientes de EE. UU. | liposuction in Medellin Colombia | publicado 2026-10-11 |
| D2 | abdominoplastia | abdominoplastia en Colombia viniendo de EE. UU. | tummy tuck in Colombia | publicado 2026-10-12 |
| D3 | mamoplastia-de-aumento | aumento de senos en Medellín desde Estados Unidos | breast augmentation in Medellin | publicado 2026-10-13 |
| D4 | mommy-makeover | mommy makeover en Colombia | mommy makeover in Colombia | publicado 2026-10-14 |
| D5 | rinoplastia | rinoplastia en Medellín para quien vive afuera | rhinoplasty in Medellin Colombia | publicado 2026-10-15 |
| D6 | lipotransferencia-glutea | lipotransferencia glútea en Medellín | BBL in Medellin Colombia | ES fusionada en la ficha /lipotransferencia-glutea el 2026-11-13 (redirige); EN publicado 2026-10-16 |
| D7 | blefaroplastia | blefaroplastia en Colombia en un viaje corto | eyelid surgery in Colombia | publicado 2026-10-17 |

## E. Temporadas
| # | Keyword ES | Keyword EN | Estado |
|---|---|---|---|
| E1 | operarme en diciembre en Colombia | plastic surgery in Colombia over the holidays | publicado 2026-10-18 |
| E2 | cirugía plástica en vacaciones de verano en Colombia | summer plastic surgery trip to Colombia | publicado 2026-10-19 |
| E3 | cirugía plástica en Thanksgiving en Medellín | Thanksgiving plastic surgery trip Medellin | publicado 2026-10-20 |

## F. Pacientes en Colombia · cirugía (solo español)
Ángulo informativo. La keyword "<procedimiento> en Medellín" es de la página del procedimiento: aquí nunca.
| # | Procedimiento | Keyword ES | Público | Estado |
|---|---|---|---|---|
| F1 | rinoplastia + mentoplastia | rinoplastia y mentoplastia en la misma cirugía | colombia | en pausa (cubierto por la ficha /rinoplastia-y-mentoplastia, 20-oct) |
| F2 | abdominoplastia + lipotransferencia-glutea | lipoabdominoplastia con transferencia glútea: qué es y cómo es la recuperación | colombia | en pausa (cubierto por la ficha /lipoabdominoplastia-con-transferencia-glutea, 20-oct) |
| F3 | lipotransferencia-glutea | recuperación de la lipotransferencia glútea semana a semana (cuándo sentarse) | colombia | publicado 2026-10-25 |
| F4 | general | cómo prepararse para una cirugía plástica: exámenes, medicamentos y casa lista | colombia | publicado 2026-10-28 |
| F5 | mamoplastia-de-aumento | recuperación del aumento de senos: qué esperar las primeras semanas | colombia | publicado 2026-11-09 |
| F6 | liposuccion | cuándo se ve el resultado final de una liposucción | colombia | publicado 2026-11-26 |

F1 y F2: no afirmar que a toda paciente se le hacen juntas. Si se combinan o no, y en cuántos tiempos, lo
decide el cirujano en la valoración presencial. Riesgos de combinar y de la lipotransferencia: solo con lo de
`hechos.md` (CDC, ASPS). Search Console ya trae "mentoplastia y rinoplastia" (37 impresiones) y
"lipoabdominoplastia con transferencia glutea" / "transferencia de grasa a gluteos" (17).

## G. Medicina estética (solo español; `"categoria": "estetica"`)
| # | Tratamiento | Keyword ES | Público | Estado |
|---|---|---|---|---|
| G1 | toxina-botulinica | cuánto dura el bótox y cada cuánto aplicarlo | colombia | publicado 2026-10-22 |
| G2 | acido-hialuronico | ácido hialurónico en labios: cómo es, cuánto dura y cuidados | colombia | en pausa (cubierto por la ficha /labios-con-acido-hialuronico, 20-oct) |
| G3 | bioestimuladores | bioestimuladores de colágeno: qué son y para quién | colombia | publicado 2026-10-30 |
| G4 | manchas-y-melasma | melasma: por qué aparece y cómo se trata (con el sol de Medellín) | colombia | publicado 2026-10-27 |
| G5 | hilos-tensores | hilos tensores: qué esperar y cuánto dura el efecto | colombia | publicado 2026-11-19 |
| G6 | lipopapada | papada: opciones con y sin cirugía | colombia | en pausa (cubierto por la ficha /papada-sin-cirugia, 20-oct) |
| G7 | criolipolisis | criolipólisis: por zona o por copa, qué preguntar antes de pagar | colombia | publicado 2026-11-04 |

Medicina estética: datos de duración, sesiones y cuidados SOLO de las fichas publicadas (`../datos_noon.py`,
`criolipolisis.html`) o de fuentes oficiales agregadas a `hechos.md` (FDA, INVIMA, sociedades). Nada de marcas
comerciales como promesa; si se nombran productos, solo los que noon usa y están en la web.

## H. Comparativas entre dos servicios de noon (solo español; enlazan a las DOS páginas)
| # | Procedimientos | Keyword ES | Público | Estado |
|---|---|---|---|---|
| H1 | criolipolisis + liposuccion | criolipólisis o liposucción: cuál te conviene | colombia | publicado 2026-10-21 |
| H2 | toxina-botulinica + acido-hialuronico | bótox o ácido hialurónico: diferencias | colombia | publicado 2026-10-24 |
| H3 | mini-abdominoplastia + abdominoplastia | mini abdominoplastia o abdominoplastia completa | colombia | publicado 2026-10-26 |
| H4 | hilos-tensores + lifting-facial | hilos tensores o lifting facial | colombia | publicado 2026-11-02 |
| H5 | acido-hialuronico + rinoplastia | rinomodelación con ácido hialurónico o rinoplastia | colombia | publicado 2026-11-23 |
| H6 | skinboosters + bioestimuladores | skinboosters o bioestimuladores: cuál necesita tu piel | colombia | publicado 2026-11-16 |

H1: enlaza a la landing `criolipolisis.html` (no es del catálogo: va como enlace en el texto, no en `procedimientos`).

## I. Costo, sin dar precios (ES + EN)
| # | Keyword ES | Keyword EN | Público | Estado |
|---|---|---|---|---|
| I1 | de qué depende el precio de una cirugía plástica en Colombia | plastic surgery in Colombia cost: what the price depends on | eeuu | publicado 2026-10-23 |
| I2 | abdominoplastia en Medellín: qué debe incluir el precio (quirófano, anestesia, póliza) | — (solo español) | colombia | publicado 2026-11-06 |
| I3 | aumento de senos: qué incluye el precio y qué preguntar antes de decidir | — (solo español) | colombia | publicado 2026-11-12 |

G7, I2, I3 (3-nov, por la pauta: son las búsquedas de "precio" que más traen WhatsApp): explicar cómo se cobra y qué preguntar —por zona o por copa, quirófano con anestesia, póliza, implantes, prenda— sin dar NUNCA un precio de noon; G7 enlaza a `criolipolisis.html`, I2 a la ficha de abdominoplastia, I3 a la de mamoplastia de aumento.
I1: qué sube o baja una cotización y qué debe incluir un presupuesto honesto (`INSTRUCCIONES.md` §1). Nunca un precio de noon.
Search Console ya muestra "colombian plastic surgery prices" y "rhinoplasty colombia cost".

Desde el 20-oct hay fichas propias (páginas que venden) para: lipo 360, lipoabdominoplastia con transferencia glútea,
rinoplastia y mentoplastia, mastopexia con y sin implantes, labios, ojeras, rinomodelación, mentón y mandíbula y papada sin
cirugía. Ninguna guía nueva compite con ellas: si un tema las toca, toma otro ángulo y enlaza a la ficha.

## J. Búsquedas reales de Colombia (7-nov-2026, plan SEO de 90 días · tarea N10; solo español)
Cada tema sale de una búsqueda que ya le trae impresiones a noon (robot de Search Console, 28 días del
9-oct al 5-nov-2026) o de un término de la pauta anotado en el expediente del Comercializador
(`~/Documents/Comercializador Digital/noon/02-mercado.md`, octubre de 2026). Cada uno tiene una
**ficha dueña** que la guía NO pisa: la guía toma el ángulo de la columna "Ángulo" y enlaza a la ficha
en el primer tercio. `dueno.py` corrido el 7-nov con cada keyword: todos "Libre" (ninguno es de una
ficha ni lo cubre otra guía). Precio: ninguno de noon (`INSTRUCCIONES.md` §1); se explica qué incluye
y qué preguntar. El title sugerido ya tiene 46 caracteres o menos.

| # | Keyword ES | Title sugerido | Ficha dueña (enlazar) | Ángulo que la ficha no cubre | Búsqueda real de donde sale | Público | Estado |
|---|---|---|---|---|---|---|---|
| J1 | mastopexia sin implantes: qué incluye el precio y qué preguntar | Mastopexia sin implantes: qué cubre el precio | mastopexia-sin-implantes | Qué trae una cotización (cirujano, anestesia, quirófano, prenda, controles) y qué preguntar antes de comparar; por qué el valor sale de la valoración | La ficha recibe 13 búsquedas distintas, 8 de precio: "mastopexia sin implantes precio colombia", "cuanto cuesta una mastopexia sin implantes en colombia", "levantamiento de senos sin implantes precio", "precio de levantamiento de senos sin implantes"… (posición 79–98) | colombia | en pausa (ya tiene dueña: la ficha mastopexia-sin-implantes responde el precio; orden del 13-nov) |
| J2 | lipotransferencia: qué incluye el valor y qué preguntar | Lipotransferencia: qué incluye el valor | lipotransferencia-glutea | Qué suma la cuenta (lipo de las zonas donantes, transferencia, quirófano, anestesia, prenda, controles) y qué preguntar; enlazar también a la guía de recuperación (F3) | "cuanto cuesta una lipotransferencia en medellin" (2), "lipotransferencia precio colombia medellín" (3), repartidas entre la ficha y la guía para EE. UU. | colombia | en pausa (ya tiene dueña: la ficha lipotransferencia-glutea responde el precio; orden del 13-nov) |
| J3 | recuperación de la braquioplastia y la cicatriz | Braquioplastia: recuperación y cicatriz | braquioplastia | Semana a semana: brazos en alto o no, prenda, cuándo volver al trabajo, cómo evoluciona la cicatriz (solo con datos de la ficha y de `hechos.md`) | "braquioplastia en medellin" (4) y "braquioplastia medellin" (2), posición ~73, hoy en la ficha | colombia | pendiente |
| J4 | recuperación de la mentoplastia semana a semana | Mentoplastia: recuperación semana a semana | mentoplastia (y rinoplastia-y-mentoplastia si se hacen juntas) | Hinchazón, comer, dormir, volver a trabajar; qué cambia si va junto con rinoplastia. No repetir la ficha combinada ni poner "rinoplastia" en title, h1 o subtítulos: "mentoplastia y rinoplastia" ya es de rinoplastia-y-mentoplastia y está pasando a esa ficha (`search-console.md`) | "mentoplastia y rinoplastia" (46), "mentoplastia en medellín" (4); es la búsqueda con más impresiones sin la marca | colombia | pendiente |
| J5 | recuperación de la otoplastia: cuándo volver a trabajar o a estudiar | Otoplastia: cuándo volver al trabajo o a clase | otoplastia | Incapacidad, la banda, dormir, deporte, volver a clase o al trabajo, sin días exactos como regla (solo con datos de la ficha y de `hechos.md`) | "otoplastia en medellin" (3) y "otoplastia en medellín" (3), posición 59–70: la ficha de cirugía mejor ubicada después de nutrición | colombia | pendiente |
| J6 | lifting facial: qué incluye el precio y qué preguntar | Lifting facial: qué incluye el precio | lifting-facial (y la guía hilos-tensores-o-lifting-facial) | Qué trae la cotización (técnica según la flacidez, anestesia, quirófano, noches, controles) y qué preguntar; sin comparar con hilos (ya lo hace H4) | Pauta: "lifting facial precio en medellín" (8 visitas en octubre, expediente del Comercializador); Search Console: "lifting facial precio colombia" (1) en la ficha | colombia | en pausa (ya tiene dueña: la ficha lifting-facial responde el precio; orden del 13-nov) |
| J7 | ginecomastia: qué incluye el precio | Ginecomastia: qué incluye el precio | ginecomastia | Qué cambia la cuenta (glándula, grasa, piel), qué preguntar y qué no incluye; hablarle al hombre que busca discreción | "ginecomastia precio" (2) en la ficha, y "gynecomastia surgery colombia" (5) que hoy se reparte entre la ficha en español y la de inglés | colombia | en pausa (ya tiene dueña: la ficha ginecomastia responde el precio; orden del 13-nov) |
| J8 | qué comer antes y después de una cirugía plástica | Qué comer antes y después de operarte | nutricion | La alimentación alrededor de la cirugía (antes, primeros días, semanas siguientes), enlazando a la consulta de nutrición; no tratar "nutrición personalizada" en sí (eso es de la ficha) | "nutrición personalizada medellín" (4 + 3) y "plan de alimentación personalizado medellín" (3) llegan a la ficha de nutrición, la mejor ubicada (61,5) | colombia | pendiente |
| J9 | mastopexia con implantes o sin implantes: cómo se decide | Mastopexia con o sin implantes: cómo se decide | mastopexia-con-implantes y mastopexia-sin-implantes (y mastopexia) | De qué depende la decisión (volumen que se quiere, piel, lo que se ve en la valoración); enlaza a las dos fichas y deja la decisión al cirujano | "mastopexia precio colombia" sale a la vez en las dos fichas y "mastopexia bogota" en /mastopexia y /mastopexia-con-implantes: Google todavía no sabe cuál mostrar | colombia | en pausa (ya tiene dueña: /mastopexia responde "¿con o sin implantes?" y enlaza a las dos fichas; orden del 13-nov) |
| J10 | mamoplastia de reducción o mastopexia: cuál es la diferencia | Reducción de senos o mastopexia: diferencias | mamoplastia-de-reduccion y mastopexia | Comparativa entre dos servicios de noon: reducir volumen o subir y dar forma, quién es candidata a cada una; enlaza a las dos fichas | "mamoplastia de reduccion sin implantes" cae en la ficha de mastopexia sin implantes (confusión real entre las dos), más "mamoplastia de reducción en medellín" (2) y "mamoplastia de reduccion medellin" (1) | colombia | pendiente |

Descartados el 7-nov (no entran, para no repetir la idea):
- "Cuántas sesiones de criolipólisis se necesitan": la landing `criolipolisis.html` ya responde esa
  pregunta en sus preguntas frecuentes y Search Console no trae esa búsqueda. Una guía le competiría a la
  landing.
- "Exámenes antes de una cirugía plástica": ya lo cubre F4 (`como-prepararse-para-una-cirugia-plastica`,
  con su h2 y su pregunta sobre exámenes) y no hay búsqueda en Search Console.
- "Nutrición personalizada: qué incluye la consulta" y "mastopexia sin implantes: para quién sirve":
  competían con la ficha de nutrición y con la de mastopexia sin implantes.

## K. Preguntas de compra que la IA no le responde a noon (29-nov-2026, noche IA; solo español, Colombia)
Salen de la línea base de IA del 29-nov (`~/seo-noche-2026-11-29/noon.md` y `registro-ia-mensual.md`): en 0 de 8 preguntas de compra
la IA nombra a noon. Cuando responde "mejor clínica/cirujano en Medellín", "bótox y rellenos en Medellín" o "cuánto cuesta una lipo",
la IA termina siempre con los mismos consejos (valoración presencial, verificar al médico, verificar que el lugar esté habilitado) y
cita a Doctoralia. Estas guías responden ESOS consejos con el nombre de noon y enlazan a la página que vende. `dueno.py` corrido el
29-nov con cada keyword: "Libre". Sin precios de noon. Title de 46 caracteres o menos.

| # | Keyword ES | Title sugerido | Página dueña (enlazar) | Ángulo | Pregunta de la línea base de donde sale | Público | Estado |
|---|---|---|---|---|---|---|---|
| K1 | qué preguntarle al cirujano plástico en la valoración | Qué preguntar en tu valoración de cirugía | valoracion (y tu-proceso, como-elegir-cirujano-plastico-en-medellin) | Lista de preguntas para llevar a la primera consulta (técnica, quirófano, anestesia, riesgos, controles, qué incluye el presupuesto); qué debe entregarte el cirujano por escrito. No repetir C2 (cómo elegir cirujano): aquí es la consulta, no la elección | "Mejor clínica de cirugía plástica en Medellín" y "Recomiéndame un cirujano plástico en El Poblado": la IA termina con "agenda una consulta antes de decidir" | colombia | publicado 2026-11-30 |
| K2 | médico estético o dermatólogo para bótox y rellenos | Bótox y rellenos: ¿médico estético o dermatólogo? | toxina-botulinica y acido-hialuronico | Qué hace cada profesional, qué preguntar antes de inyectarte (producto con registro INVIMA, quién aplica, controles); por qué siempre un médico. Solo con datos de las fichas y de `hechos.md` | "Medicina estética, bótox y rellenos en Medellín": la IA solo cita Doctoralia y aconseja "confirma que lo haga un médico y pregunta por el registro sanitario" | colombia | en pausa (Verificador bloqueó 2 veces el 3-dic-2026: frases clínicas sobre dermatología sin fuente en hechos.md; borrador guardado en articulos/medico-estetico-o-dermatologo-para-botox-y-rellenos.html; retomar quitando esas 2 frases) |
| K3 | cómo saber si un quirófano está habilitado en Colombia (REPS) | Cómo saber si un quirófano está habilitado | seguridad (y por-que-noon) | Paso a paso para consultar una sede en el REPS del Ministerio de Salud y qué mirar (servicio de cirugía habilitado, sede); señales de un lugar no habilitado. OJO: C2 (`como-elegir-cirujano-plastico-en-medellin`) ya nombra el REPS: si al escribir resulta que C2 lo cubre, se MEJORA C2 en vez de escribir esta | "¿Cuánto cuesta una liposucción en Medellín?" y "Liposucción en Medellín": la IA advierte de cirugías en sitios no habilitados (Gobernación de Antioquia, Publimetro) y dice "verifica la habilitación" sin decir cómo | colombia | pendiente |

## L. Pacientes del extranjero · búsquedas en inglés (30-nov-2026, ronda 2 SEO innovador; ES + EN, `"publico": "eeuu"`)

De las búsquedas reales en inglés del 30-nov (WebSearch) y de Search Console. Lo que hoy sale arriba son directorios (RealSelf,
WhatClinic, Bookimed, PlacidWay) y webs de cirujanos con rangos de precio en dólares; casi nadie cita fuentes. Cada tema lleva su
**dato propio** (la REGLA DEL DATO PROPIO de `RUTINA.md`): si al escribir ese dato no se puede verificar, el tema no se escribe.
Página madre de todos: `/plastic-surgery-medellin` (inglés) y `/pacientes-internacionales` (español). Nada de "<procedure> in
Medellín" en title/h1 (es de la ficha en inglés). No nombrar Florida ni Puerto Rico.

| # | Keyword EN | Keyword ES | Dato propio (fuente abierta) | Dueña o riesgo | Estado |
|---|---|---|---|---|---|
| L1 | best plastic surgeon in Medellin Colombia | mejor cirujano plástico en Medellín | ReTHUS/REPS paso a paso + ISAPS: 960 cirujanos plásticos estimados en Colombia (puesto 13) | YA tiene dueña: `/how-to-choose-a-plastic-surgeon-in-medellin` (posición 18 en Google para esa búsqueda, 30-nov). Es MEJORA (día B), no pieza nueva | pendiente (mejora) |
| L2 | travel insurance for plastic surgery abroad | seguro de viaje para operarse en el exterior | CDC: seguro con evacuación médica, copias de la historia clínica, comunicación si no se habla el idioma (`hechos.md`, ronda 2) | Sin dueña (correr `dueno.py`) | publicado 2026-12-07 |
| L3 | blood clots after plastic surgery and flying home | coágulos después de una cirugía y el vuelo de regreso | ASPS: riesgo mayor las 6 semanas siguientes; CDC: 10 a 14 días tras cirugía mayor; ASPS: 5-7 / 7-10 días | Ojo con B1 y B2 (estadía y volar tras lipo): si `dueno.py` dice que la cubren, MEJORAR B1 | publicado 2026-12-28 |
| L4 | plastic surgery tourism Colombia statistics | turismo de cirugía estética en Colombia: cifras | ISAPS 30 % de pacientes extranjeros; Migración 26.786 entradas por tratamiento médico (2025) | Dueña: `/plastic-surgery-in-colombia-facts-and-figures` y su par. NO escribir otra: mantener esa página al día (día B) | en pausa (ya tiene dueña: cifras) |
| L5 | recovery house Medellin: what to check | casa de recuperación en Medellín: qué revisar | Verificar antes la página de la ASPS sobre "healing houses" / recovery houses y agregarla a `hechos.md` | Ojo con B5 (dónde quedarse a recuperarse): si la cubre, MEJORAR B5 con el dato | pendiente |
| L6 | how much is plastic surgery in Colombia vs the US | cuánto cuesta operarse en Colombia frente a EE. UU. | ASPS: honorario promedio del cirujano por cirugía (`hechos.md`) | Dueña: `/plastic-surgery-medellin#cost` y la guía de precio I. MEJORAR la guía de precio en inglés, no escribir otra | en pausa (ya tiene dueña) |
| L7 | medical records to bring for surgery abroad | qué papeles llevar para operarte en otro país | CDC: copias de historia clínica, exámenes y lista de medicamentos con nombre genérico; pedir copias traducidas al volver | Ojo con B4 (qué llevar): si la cubre, MEJORAR B4 | pendiente |

## M. Artículos que explican (7-dic-2026, RECETA COPILOT de `RUTINA.md`; solo español, Colombia; van PRIMERO los jueves)
Por qué: Copilot (la IA de Bing) citó 125 veces en 6 días los artículos que EXPLICAN de Seravena y 0 veces a noon. Búsqueda real
de cada fila: autocompletado de Google Colombia del 7-dic-2026. `dueno.py` corrido el 7-dic (porcentaje de la página más parecida;
ninguna responde la pregunta "qué es"): igual se corre otra vez el día de escribir. Sin precios de noon.

| # | Keyword ES | Title sugerido | Ficha dueña y madre (enlazar) | Ángulo y fuentes | Búsqueda real (7-dic) | Público | Estado |
|---|---|---|---|---|---|---|---|
| M1 | qué es la diástasis abdominal | Diástasis abdominal: qué es y cómo se sabe | abdominoplastia (y mommy-makeover); madre cirugia-plastica | Qué es (separación de los rectos), por qué pasa (embarazo, peso), cómo se reconoce, qué sí resuelve el ejercicio y cuándo es tema de cirugía; fuentes: StatPearls, MedlinePlus, ASPS | "que es la diastasis abdominal postparto", "… sintomas", "… en hombres"; `dueno.py`: Libre | colombia | publicado 2026-12-10 |
| M2 | fibrosis después de una lipo | Fibrosis después de la lipo: qué es | liposuccion (y lipo-360); madre cirugia-plastica | Qué es, por qué sale, cómo se siente, qué ayuda a prevenirla (controles, prenda, drenaje indicado por el cirujano) y cuándo consultar; sin prometer que no aparece; fuentes: revisiones con enlace (PubMed), ASPS | "que causa la fibrosis despues de una liposuccion", "que hacer con la fibrosis despues de una liposuccion"; `dueno.py`: 67 % cuando-puedo-volar-despues-de-una-lipo (no la responde) | colombia | publicado 2026-12-17 |
| M3 | qué es un seroma después de una cirugía | Seroma después de operarte: qué es | abdominoplastia y liposuccion; madre cirugia-plastica | Qué es (líquido que se acumula), en qué cirugías es más común, señales para avisarle al cirujano el mismo día y cómo se maneja; fuentes: StatPearls, ASPS | "que es el seroma y como se cura", "que es el seroma en una herida"; `dueno.py`: 67 % cuantos-dias-quedarse (no la responde) | colombia | publicado 2026-12-24 |
| M4 | qué es la contractura capsular | Contractura capsular: qué es y sus grados | mamoplastia-de-aumento (y recambio de implantes si existe ficha); madre cirugia-plastica | Qué es la cápsula, la escala de Baker (tabla de 4 grados), señales y cuándo consultar; fuentes: FDA (riesgos de implantes mamarios), StatPearls, ASPS. NO repite la recuperación del aumento de senos (enlázala) | "que es la contractura capsular", "… en el seno"; `dueno.py`: 33 % guías de aumento de senos | colombia | publicado 2026-12-31 |
| M5 | diferencia entre lipo y lipoescultura | Lipo o lipoescultura: ¿qué cambia? | liposuccion y lipo-360; madre cirugia-plastica | Qué es cada término, qué tienen en común, qué cambia (sacar grasa frente a moldear y a veces transferir) y qué preguntar en la valoración; fuentes: ASPS, ISAPS. Si al escribir la ficha liposuccion ya lo responde, se MEJORA la ficha (día B) | "diferencia entre lipo y lipoescultura", "… lipo 360 y lipoescultura"; `dueno.py`: 25 % fichas de lipo | colombia | pendiente |

## Lista de turnos 4 (desde el 30-nov-2026, va PRIMERO, alternando con la 3)
Lunes = L (en orden: L2, L3, L5, L7) · jueves = desde el 7-dic-2026 primero M (M1, M2, M3, M4, M5) y después K (K2, K3). L1 y las demás "mejora" van en los días de mejora (B).

## Lista de turnos (después de E3, en este orden)
F1 · H1 · G1 · F2 · I1 · H2 · G2 · F3 · H3 · G4 · F4 · G3 · H4 · G7 · I2 · F5 · I3 · H6 · G5 · H5 · F6 · G6

## Lista de turnos 2 (desde el 7-nov-2026, después de la anterior)
J1 · J4 · J2 · J7 · J5 · J3 · J10 · J8 · J6 · J9
(13-nov-2026: J1, J2, J6, J7 y J9 en pausa por la orden de arriba; el turno real es J4 · J5 · J3 · J10 · J8.)

## Lista de turnos 3 (desde el 29-nov-2026, va ANTES del turno real de la lista 2)
K1 · K2 · K3 · después sigue J4 · J5 · J3 · J10 · J8

Cuando queden menos de 5 `pendiente`, el Redactor agrega **10 temas de Colombia** (nada de EE. UU.)
sacados de búsquedas reales: `search-console.md` y `python3 _agencia-seo/gsc.py sc-domain:noon.clinic
--sin-indexacion --cruce` (qué página sale para cada búsqueda). Cada tema lleva su ficha dueña, un
ángulo que la ficha no cubre y la búsqueda de donde sale, como en la sección J. Antes de agregarlo,
`dueno.py` con su keyword: si marca DUEÑA o dice que otra guía ya lo cubre, no entra. Las consultas
reales mandan sobre las ideas propias.
