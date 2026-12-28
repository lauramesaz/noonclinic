# Search Console de noon.clinic (foto para la agencia)

Esta foto la saca cada lunes a las 9:30 a. m. la rutina de la nube "revisión SEO de los lunes"
(`trig_01FQqiZS6GTMc8C7tMK83kNj`) con el usuario robot de Search Console (solo lectura), corriendo
`python3 _agencia-seo/gsc.py sc-domain:noon.clinic --paises --marca --cruce --seguimiento`. Ya no
depende del Mac. Lo más nuevo arriba. Úsala para elegir temas (la cola de `temas.md` sale de aquí),
para la mejora de los miércoles y para no escribir sobre búsquedas que ya tienen página dueña.
El seguimiento semanal de las 10 fichas va aparte, en `seguimiento-fichas.md`.

## Plan orgánico 13-nov-2026 (hecho a mano en la sesión con Laura)

**NO TOCAR ANTES DEL 4-DIC-2026** los títulos, los h1 (título grande), las preguntas ni los enlaces de esta sección. Google
necesita unas 3 semanas para volver a leer y mover las páginas; si se cambian antes, no se sabe qué funcionó. La revisión
de los lunes solo mira (foto y seguimiento); el lunes 7-dic se compara con la foto del 9-nov.

**Diagnóstico:** muchas páginas y ninguna gana (0 búsquedas sin la marca en primera página). Menos volumen, más fuerza:
una dueña por búsqueda, las 10 fichas en seguimiento reforzadas y freno a las páginas nuevas parecidas (`temas.md`).

### Dueña de cada búsqueda (las 10 que competían en la foto del 9-nov)

| Búsqueda | Dueña | Qué se hizo para que las otras no le compitan |
|---|---|---|
| mentoplastia y rinoplastia | /rinoplastia-y-mentoplastia | Pregunta nueva con la búsqueda exacta; /mentoplastia y /especialistas la enlazan con el texto "Mentoplastia y rinoplastia en la misma cirugía". El título de Google no se tocó (el del 27-oct está funcionando). |
| mentoplastia en medellín | /mentoplastia | El h1 de /rinoplastia-y-mentoplastia ya no dice "…mentoplastia en Medellín" (ahora "…juntas en Medellín"); /especialistas enlaza "Mentoplastia en Medellín". |
| liposucción medellín · liposuccion en medellin | /liposuccion | Título y h1 con "Liposucción en Medellín"; la guía para EE. UU., /lipo-360 y /especialistas la enlazan con ese texto; la ficha en inglés ya no dice "Lipo 360" en el título; la guía /lipotransferencia-glutea-en-medellin se fusionó (abajo). |
| lipotransferencia precio colombia medellín | /lipotransferencia-glutea | La guía que le competía se fusionó en la ficha y redirige a ella. |
| mastopexia precio colombia · mastopexia bogota | /mastopexia | Las fichas con y sin implantes enlazan a /mastopexia con "Mastopexia en Medellín: precio y viaje". |
| mastopexia sin implantes precio colombia | /mastopexia-sin-implantes | Sin cambio de título; pregunta nueva de incapacidad y bloque "en Medellín, paso a paso". |
| gynecomastia surgery colombia | /gynecomastia-surgery-medellin (inglés) | Par español/inglés revisado: hreflang correcto en los dos sentidos. Sin cambios. |
| rhinoplasty medellin | /rhinoplasty-medellin (inglés) | La otra página es el índice de cirugías en inglés (normal). hreflang correcto. Sin cambios. |

Revisión técnica del mismo día: los 186 pares y páginas del sitemap tienen canónica propia, ninguna tiene noindex, todos
los hreflang son recíprocos y ninguna página queda a más de 2 clics del inicio (las 10 fichas en seguimiento, a 1 clic).

### Títulos y h1 cambiados (antes → después)

| Página | Qué | Antes | Después |
|---|---|---|---|
| /liposuccion | título de Google | Lipo en Medellín: liposucción y lipoescultura | Liposucción en Medellín: lipo y lipoescultura |
| /liposuccion | h1 | Liposucción y lipoescultura en Medellín | Liposucción en Medellín |
| /liposuction-medellin | título de Google (inglés) | Liposuction and Lipo 360 in Medellín, Colombia | Liposuction in Medellín, Colombia |
| /rinoplastia-y-mentoplastia | h1 | Rinoplastia y mentoplastia en Medellín | Rinoplastia y mentoplastia juntas en Medellín |
| /nutricion | h1 | Nutrición en Medellín | Nutrición personalizada en Medellín |

Títulos de Google cambiados: 2 (tope del plan: 10). Los demás se dejaron como estaban a propósito.

### Fusión y redirección

- `/lipotransferencia-glutea-en-medellin` (guía en español para quien viaja de EE. UU.) → **redirige a
  `/lipotransferencia-glutea`** y salió del sitemap. Tres de sus cinco apartados repetían la ficha y su dirección era la
  búsqueda de la ficha. Lo que la ficha no tenía pasó a sus preguntas (poca grasa para transferir, duración y anestesia,
  venir de otra ciudad o de otro país). Su versión en inglés `/bbl-in-medellin-colombia` sigue publicada, ya sin par.
  El archivo queda en `articulos/` con `"estado": "fusionado"` (no se publica).

### Refuerzo de las 10 fichas en seguimiento (solo con datos ya publicados o de `hechos.md`; sin precios)

Lo que tienen los que salen arriba en Google y a noon le faltaba: preguntas de duración y anestesia, cicatriz, incapacidad
y precio, y un bloque de "cómo es en Medellín" con el nombre del cirujano y la sede.

| Ficha | Preguntas nuevas | Otros |
|---|---|---|
| /mentoplastia | duración y anestesia · cicatriz (ASPS) · cuándo se ve el resultado | bloque "Tu mentoplastia en Medellín, paso a paso" |
| /lipotransferencia-glutea | poca grasa para transferir · duración y anestesia · si vives en otra ciudad o país | recibe la guía fusionada |
| /rinoplastia-y-mentoplastia | "¿La mentoplastia y la rinoplastia se pueden hacer al mismo tiempo?" · recuperación | bloque paso a paso · h1 |
| /mastopexia-sin-implantes | días de incapacidad | bloque paso a paso · enlace a /mastopexia |
| /braquioplastia | días de incapacidad · duración y anestesia | — |
| /nutricion | cómo es un plan de alimentación personalizado | h1 |
| /otoplastia | duración y anestesia · cuánto tiempo la banda | bloque paso a paso |
| /liposuccion | qué zonas · duración y anestesia | bloque paso a paso · título y h1 |
| /abdominoplastia | cicatriz · días de incapacidad · abdominoplastia o lipoabdominoplastia · precio (enlaza la guía de precio) | bloque paso a paso |
| /mamoplastia-de-aumento | duración y anestesia · primeras semanas (enlaza la guía) · precio (enlaza la guía de precio) | bloque paso a paso |

El bloque "en Medellín, paso a paso" ahora nombra la sede (Torre Médica El Tesoro 2, El Poblado) en todas las fichas que lo tienen.

### Enlaces internos

- `/especialistas` (de las pocas páginas en primera página, por la marca) no enlazaba ninguna ficha: ahora tiene la lista
  "Lo que más nos consultan" con las 10 fichas en seguimiento y el texto de cada búsqueda.
- Las guías enlazan a /liposuccion con el texto "Liposucción en Medellín" (campo `ancla` de la ficha).
- `/about-noon-clinic` (ya en Google) enlaza 5 guías en inglés que Google todavía no tiene.
- Las fichas de abdominoplastia y aumento de senos enlazan sus guías de precio y de recuperación (dos de ellas sin indexar).

### Páginas sin indexar (25 en la revisión del 13-nov)

Ninguna tiene noindex ni canónica equivocada; todas están en el sitemap, a 2 clics o menos del inicio y con 8 o más enlaces
internos. 23 son páginas en inglés: Google las conoce y todavía no las lee, que es lo normal en un dominio nuevo sin enlaces
desde otras webs. No se arregla con más páginas: se arregla con enlaces de afuera (ficha de Google, directorios médicos,
prensa) y con que las fichas en español empiecen a traer visitas.

### Qué mirar el lunes 7-dic-2026

1. "Búsquedas que compiten": de 10 deberían bajar (meta: 5 o menos).
2. "liposucción medellín": que la página que salga sea /liposuccion.
3. "mentoplastia y rinoplastia": que siga pasando a /rinoplastia-y-mentoplastia, y "mentoplastia en medellín" a /mentoplastia.
4. Seguimiento de las 10 fichas: posición frente a la fila del 11-oct a 7-nov.

## Foto del 28-dic-2026 (últimos 28 días: 29-nov al 26-dic)

**Total:** 20 clics · 3.840 impresiones · CTR 0,5 % · posición media 51,4.
De los 20 clics, 4 son de la búsqueda "noon clinic" (23 impr.), 14 llegan sin búsqueda visible y 2 por búsquedas sin la marca.

**Sin la marca (búsquedas que no dicen "noon"):** 2 clics · 2.333 impresiones en 351 búsquedas distintas ·
posición media 56,8. Por país: España 1/164 · Georgia 1/1 · Colombia 0/1.897 · México 0/97 · Estados Unidos 0/56.
**Búsquedas sin la marca en primera página** (posición media 10 o mejor, 3 o más impresiones): **11** ("diastasis recti" 8,9,
"¿qué desventajas tienen los hilos tensores?" 8,8, "liquido serohemático" 6,0, "diastasis de rectos abdominales" 9,2,
"precio de labios con acido hialuronico" 8,8, "cirugía diastasis abdominal" 8,2, "cirugía diástasis" 8,8,
"engrosamiento de pene medellin" 5,7, "operacion de diastasis abdominal" 8,3, "perfilamiento facial medellin" 3,3, "que es diastasis" 8,0).

**Países (clics / impresiones, todo):** Colombia 12/2.998 · España 3/234 · EE. UU. 2/197 · Francia 1/4 · Suiza 1/3 · Georgia 1/1 ·
México 0/122 · Reino Unido 0/27 · Canadá 0/22 · Argentina 0/21.

**Búsquedas sin la marca (top 10, impresiones · posición):** labioplastia medellin 33 · 28 (1 clic) · melasma 23 · 36 (1 clic) ·
abdominoplastia rionegro 52 · 43 · mastopexia medellin 48 · 81 · blefaroplastia precio medellín 40 · 86 · ginecomastia medellin 36 · 34 ·
braquioplastia rionegro 35 · 40 · lifting facial medellin 34 · 71 · tummy tuck medellin 34 · 80 · braquioplastia medellin 32 · 25.

**Páginas (top 10, clics / impresiones):** / 9/95 · /menton-y-mandibula-con-acido-hialuronico 2/31 · /abdominoplastia 1/272 ·
/labioplastia 1/261 · /braquioplastia 1/156 · /microagujas 1/109 · /melasma-por-que-aparece-y-como-se-trata 1/85 ·
/medicina-estetica 1/72 · /especialistas 1/64 · /sueroterapia 1/59.

**Búsquedas que compiten** (2 o más páginas de noon, 3 o más impresiones): **32 sin la marca** (antes 20; meta del plan: 5 o menos). Las principales:
- "mastopexia medellin" (62): /mastopexia (pos. 85) · /mastopexia-con-implantes (83). También mastopexia rionegro (43), levantamiento de senos (33), mastopexia sin implantes (26).
- "mentoplastia en medellín" (32): /mentoplastia (23) · /rinoplastia-y-mentoplastia (65) · /menton-y-mandibula-con-acido-hialuronico (88). "mentoplastia medellin" (23): las mismas tres.
- "acido hialuronico medellin" (20): /acido-hialuronico (93) · /labios-con-acido-hialuronico (12).
- "aumento de senos medellin" (18), "liposuccion en medellin" (17), "abdominoplastia medellin" (16), "bioestimuladores medellin" (16), "tensado facial sin cirugia medellin" (16).
- Otras: contorno corporal, flacidez de brazos, pexia mamaria, rinomodelación, rinoplastia/rhinoplasty medellin, lipopapada, liposucción (varias formas).

**Cambió de página entre quincenas** (29-nov al 12-dic → 13 al 26-dic): 4 búsquedas.
"liposuccion medellin" y "liposuccion ultrasonica medellin" pasaron de la guía para EE. UU. a /liposuccion (bien: la dueña es /liposuccion);
"mastopexia medellin" pasó de /mastopexia a /mastopexia-con-implantes (30 de 58); "aumento de senos medellin" pasó a /mamoplastia-de-aumento (13 de 17).

**Cerca de la primera página** (sin contar las que salen solo por "noon clinic"): /lipopapada (9,7; 36 impr.), /cuando-puedo-volar-despues-de-una-lipo (9,3),
/operarme-en-diciembre-en-colombia (4,7), /cuantos-dias-quedarse-en-colombia-despues-de-una-cirugia-plastica (4,9), /double-chin-treatment-medellin (8,6),
/nutrition-medellin (8,2), /cirugia-estetica-en-colombia-en-cifras (7,8), /que-es-noon-clinic (6,7), /skinboosters (6,3),
/labios-con-acido-hialuronico (17,0; "precio de labios con acido hialuronico" 9), /plastic-surgery-in-colombia-facts-and-figures (16,2),
/skinboosters-o-bioestimuladores-cual-necesita-tu-piel (15,9; "estimuladores faciales" 9), /collagen-biostimulators-medellin (13,2; "bioestimuladores medellin" 2).
/tu-proceso, /valoracion y /otra-ciudad solo por la marca: no cuentan.

**Seguimiento de las 10 fichas** (posición · impresiones): mentoplastia 23 · 35 · lipotransferencia-glutea 49 · 34 ·
rinoplastia-y-mentoplastia 52 · 18 · mastopexia-sin-implantes sin impresiones · braquioplastia 37 · 156 · nutricion 24 · 114 ·
otoplastia 37 · 39 · liposuccion 82 · 99 · abdominoplastia 71 · 272 · mamoplastia-de-aumento 76 · 152.
La que más subió: otoplastia (55 → 37). En el puesto 40 o mejor: 4 de 10 (mentoplastia, braquioplastia, nutricion, otoplastia; meta al 7-feb-2027: 4, ya alcanzada).

**Indexación:** 200 páginas en el sitemap, **180 en Google**, 20 todavía no (5 "Google no reconoce esta URL",
15 "Descubierta: actualmente sin indexar"). Todas son fichas o guías en inglés para EE. UU. (facelift, hifu, prp, thigh-lift, thread-lift,
chemical-peel, skin-boosters, breast-lift, guides, why-noon-clinic, dos de coágulos…).

**Lectura:** clics 20 (igual) y apariciones 3.840 (antes 2.856). El aumento viene de Colombia (2.998, antes 2.030); EE. UU. subió a 197 (antes 137).
Clics sin la marca: 2 (antes 3). Primera página sin la marca: 11 (antes 9). Indexadas 180 (antes 179). Fichas en el puesto 40 o mejor: 4 (antes 3).
Competencia entre páginas: 32 (antes 20), sube; mastopexia y mentoplastia siguen repartidas.

## Foto del 21-dic-2026 (últimos 28 días: 22-nov al 19-dic)

**Total:** 20 clics · 2.856 impresiones · CTR 0,7 % · posición media 53,0.
De los 20 clics, 5 son de la búsqueda "noon clinic" (22 impr.), 12 llegan sin búsqueda visible y 3 por búsquedas sin la marca.

**Sin la marca (búsquedas que no dicen "noon"):** 3 clics · 1.499 impresiones en 257 búsquedas distintas ·
posición media 57,3. Por país: España 2/200 · Georgia 1/1 · Colombia 0/990 · México 0/141 · Estados Unidos 0/55.
**Búsquedas sin la marca en primera página** (posición media 10 o mejor, 3 o más impresiones): **9** ("diastasis recti" 8,9,
"¿qué desventajas tienen los hilos tensores?" 8,8, "diastasis de rectos abdominales" 9,2, "precio de labios con acido hialuronico" 8,8,
"cirugía diastasis abdominal" 8,2, "cirugía diástasis" 8,8, "mastopexia bogota" 9,0, "operacion de diastasis abdominal" 8,3, "que es diastasis" 8,0).

**Países (clics / impresiones, todo):** Colombia 11/2.030 · España 3/264 · EE. UU. 3/137 · Francia 1/4 · Suiza 1/1 · Georgia 1/1 ·
México 0/172 · Reino Unido 0/24 · Chile 0/22 · Panamá 0/16.

**Búsquedas sin la marca (top 10, impresiones · posición):** melasma 41 · 33 (2 clics) · labioplastia medellin 19 · 31 (1 clic) ·
blefaroplastia precio medellín 59 · 85 · hilos tensores en senos 44 · 54 · hilos tensores senos 32 · 55 ·
nutrición personalizada medellín 32 · 13 · mastopexia medellin 30 · 85 · nutricion personalizada medellin 29 · 14 ·
tratamiento melasma medellin 28 · 87 · cirugia de parpados en medellin 27 · 84.

**Páginas (top 10, clics / impresiones):** / 9/92 · /melasma-por-que-aparece-y-como-se-trata 2/128 · /labioplastia 1/140 ·
/abdominoplastia 1/129 · /braquioplastia 1/86 · /microagujas 1/57 · /medicina-estetica 1/51 · /especialistas 1/37 ·
/plastic-surgery-in-colombia-facts-and-figures 1/30 · /hifu 1/20.

**Búsquedas que compiten** (2 o más páginas de noon, 3 o más impresiones): **20 sin la marca** (antes 17; meta del plan: 5 o menos). Las principales:
- "mentoplastia en medellín" (36): /mentoplastia (pos. 28) · /rinoplastia-y-mentoplastia (63) · /menton-y-mandibula-con-acido-hialuronico (88) · /cirugia-plastica (96).
- "mastopexia medellin" (37): /mastopexia (91) · /mastopexia-con-implantes (82).
- "acido hialuronico medellin" (24): /acido-hialuronico (96) · /labios-con-acido-hialuronico (19).
- "liposuccion en medellin" (20), "liposuccion medellin" (12), "liposucción medellín" (11): /liposuccion (69 a 93) · guía para EE. UU. (4 a 46).
- "mentoplastia medellin" (17): /menton-y-mandibula-con-acido-hialuronico (28) · /mentoplastia (46) · /rinoplastia-y-mentoplastia (75).
- Otras: bioestimuladores medellin, mastopexia rionegro, mamoplastia medellin/medellín, aumento de senos medellin, levantamiento de senos medellin, mastopexia en medellin, rhinoplasty/rinoplastia medellin, rinomodelacion, acido hialuronico en medellin, lipopapada (2).

**Cambió de página entre quincenas** (22-nov al 5-dic → 6 al 19-dic): 6 búsquedas.
"liposuccion medellin" pasó de la guía para EE. UU. a /liposuccion (2 impr.); "mastopexia medellin" pasó de /mastopexia a /mastopexia-con-implantes (17 de 32);
"mentoplastia medellin" pasó a /menton-y-mandibula-con-acido-hialuronico (6 de 9); "rinoplastia medellin" pasó a la ficha en inglés (1 de 2);
"aumento de senos medellin" pasó a /mamoplastia-de-aumento (5 de 9); "rinomodelacion medellin" pasó a /acido-hialuronico (2 de 6).

**Cerca de la primera página** (sin contar las que salen solo por "noon clinic"): /diastasis-abdominal-que-es-y-como-se-sabe (18,9; "diastasis recti" 9, 115 impr.),
/labios-con-acido-hialuronico (17,4; "precio de labios con acido hialuronico" 9), /lipo-en-medellin-para-pacientes-de-estados-unidos (17,1; "liposuccion ultrasonica medellin" 11),
/skinboosters-o-bioestimuladores-cual-necesita-tu-piel (14,8; "bioestimuladores" 11), /especialistas (13,7), /plastic-surgery-in-colombia-facts-and-figures (16,5),
/collagen-biostimulators-medellin (13,2; "bioestimuladores medellin" 2), /cuando-puedo-volar-despues-de-una-lipo (9,2), /operarme-en-diciembre-en-colombia (4,3).
/tu-proceso, /valoracion y /otra-ciudad solo por la marca: no cuentan.

**Seguimiento de las 10 fichas** (posición · impresiones): mentoplastia 30 · 24 · lipotransferencia-glutea 66 · 34 ·
rinoplastia-y-mentoplastia 55 · 23 · mastopexia-sin-implantes 93 · 1 · braquioplastia 40 · 86 · nutricion 29 · 113 ·
otoplastia 55 · 28 · liposuccion 81 · 52 · abdominoplastia 74 · 129 · mamoplastia-de-aumento 72 · 94.
La que más subió: rinoplastia-y-mentoplastia (67 → 55). En el puesto 40 o mejor: 3 de 10 (mentoplastia, braquioplastia en el 40, nutricion; meta al 7-feb-2027: 4).

**Indexación:** 197 páginas en el sitemap, **179 en Google**, 18 todavía no (6 "Google no reconoce esta URL",
12 "Descubierta: actualmente sin indexar"). Todas son fichas en inglés para EE. UU. (facelift, hifu, prp, thigh-lift, thread-lift,
chemical-peel, skin-boosters, breast-lift, guides, why-noon-clinic…).

**Lectura:** clics 20 (antes 18) y apariciones 2.856 (antes 1.772). El aumento viene de Colombia (2.030, antes 988); EE. UU. bajó a 137 (antes 153).
Clics sin la marca: 3 (antes 4). Primera página sin la marca: 9 (antes 5), casi todo la guía de diástasis. Indexadas 179 (antes 176). Fichas en el puesto 40 o mejor: 3 (igual).
Competencia entre páginas: 20 (antes 17), sube; mastopexia y mentoplastia siguen repartidas.

## Foto del 14-dic-2026 (últimos 28 días: 15-nov al 12-dic)

**Total:** 18 clics · 1.772 impresiones · CTR 1,0 % · posición media 47,5.
De los 18 clics, 4 son de la búsqueda "noon clinic" (17 impr.), 10 llegan sin búsqueda visible y 4 por búsquedas sin la marca.

**Sin la marca (búsquedas que no dicen "noon"):** 4 clics · 1.179 impresiones en 227 búsquedas distintas ·
posición media 53,0. Por país: España 3/199 · Georgia 1/1 · Colombia 0/661 · México 0/142 · Estados Unidos 0/84.
**Búsquedas sin la marca en primera página** (posición media 10 o mejor, 3 o más impresiones): **5** ("¿qué desventajas tienen los hilos tensores?" 8,8,
"diastasis recti" 7,3, "cirugía diástasis" 8,8, "precio de labios con acido hialuronico" 8,5, "melasma dermico" 5,7).

**Países (clics / impresiones, todo):** Colombia 9/988 · España 4/258 · EE. UU. 3/153 · Francia 1/4 · Georgia 1/1 · México 0/166 ·
Reino Unido 0/24 · Chile 0/21 · Perú 0/14 · Panamá 0/13.

**Búsquedas sin la marca (top 10, impresiones · posición):** melasma 64 · 29 (3 clics) · labioplastia medellin 3 · 19 (1 clic) ·
blefaroplastia precio medellín 50 · 85 · hilos tensores en senos 40 · 53 · hilos tensores senos 33 · 53 ·
bichectomia medellin 27 · 26 · cirugia de parpados en medellin 27 · 84 · melasma que es 26 · 40 ·
nutrición personalizada medellín 26 · 15 · cirugia de parpados caidos medellin 25 · 85.

**Páginas (top 10, clics / impresiones):** / 8/76 · /melasma-por-que-aparece-y-como-se-trata 3/200 ·
/plastic-surgery-in-colombia-facts-and-figures 1/30 · /especialistas 1/26 · /hifu 1/19 · /medicina-estetica 1/19 ·
/menton-y-mandibula-con-acido-hialuronico 1/13 · /abdominoplastia 1/12 · /labioplastia 1/11 · /tu-proceso 1/10.

**Búsquedas que compiten** (2 o más páginas de noon, 3 o más impresiones): **17 sin la marca** (antes 18; meta del plan: 5 o menos). Las principales:
- "mentoplastia en medellín" (35): /mentoplastia (pos. 28) · /rinoplastia-y-mentoplastia (63) · /menton-y-mandibula-con-acido-hialuronico (88) · /cirugia-plastica (96). La dueña (/mentoplastia) va primera.
- "mentoplastia medellin" (12): /mentoplastia (46) · /rinoplastia-y-mentoplastia (75) · /menton-y-mandibula-con-acido-hialuronico (54).
- "liposuccion en medellin" (17) y "liposucción medellín" (13): /liposuccion (72 y 80) · guía para EE. UU. (31 y 6).
- "acido hialuronico medellin" (21): /acido-hialuronico (97) · /labios-con-acido-hialuronico (18).
- "rhinoplasty medellin" (10) y "rinoplastia medellin" (8): /rinoplastia (88 y 97) · páginas en inglés (7 a 50).
- "aumento de senos medellin" (11): guía para EE. UU. (21) · /mommy-makeover (10).
- Otras: bioestimuladores medellin/bioestimuladores, rinomodelacion, mastopexia medellin, mamoplastia medellin/medellín, acido hialuronico en medellin, lipo papada, liposuction medellin.

**Cambió de página entre quincenas** (15 al 28-nov → 29-nov al 12-dic): 4 búsquedas.
"liposuccion en medellin" pasó de la guía para EE. UU. a /liposuccion (la dueña: buena señal);
"acido hialuronico en medellin" pasó a /acido-hialuronico (1 impr.); "rhinoplasty medellin" pasó a /rinoplastia (4 de 6);
"bioestimuladores" pasó a la guía skinboosters (1 impr.).

**Cerca de la primera página** (sin contar las que salen solo por "noon clinic"): /operarme-en-diciembre-en-colombia (4,5),
/lipo-en-medellin-para-pacientes-de-estados-unidos (14,6; "liposuccion ultrasonica medellin" 11), /skinboosters-o-bioestimuladores-cual-necesita-tu-piel (14,0; "estimuladores faciales" 9),
/medicina-estetica (13,2), /collagen-biostimulators-medellin (13,2; "bioestimuladores medellin" 2), /plastic-surgery-in-colombia-facts-and-figures (16,5),
/especialistas (17,4; "valeria enciso" 7), /labios-con-acido-hialuronico (18,5; "precio de labios con acido hialuronico" 8),
/how-to-choose-a-plastic-surgeon-in-medellin (18,7; "top 5 plastic surgeons in medellin colombia" 11). /tu-proceso, /valoracion y /otra-ciudad solo por la marca: no cuentan.

**Seguimiento de las 10 fichas** (posición · impresiones): mentoplastia 32 · 22 · lipotransferencia-glutea 64 · 35 ·
rinoplastia-y-mentoplastia 67 · 29 · mastopexia-sin-implantes 93 · 1 · braquioplastia 34 · 18 · nutricion 31 · 97 ·
otoplastia 64 · 21 · liposuccion 71 · 27 · abdominoplastia 47 · 12 · mamoplastia-de-aumento 65 · 35.
La que más subió: otoplastia (75 → 64). En el puesto 40 o mejor: 3 de 10 (mentoplastia, braquioplastia, nutricion; meta al 7-feb-2027: 4). Abdominoplastia está cerca (47).

**Indexación:** 194 páginas en el sitemap, **176 en Google**, 18 todavía no (8 "Google no reconoce esta URL",
10 "Descubierta: actualmente sin indexar"). Casi todas son fichas en inglés para EE. UU. (facelift, hifu, prp, thigh-lift, thread-lift,
chemical-peel, skin-boosters, breast-lift, guides, why-noon-clinic…).

**Lectura:** clics 18 (igual) y apariciones 1.772 (antes 1.423). El aumento viene de Colombia (988, antes 819); EE. UU. 153 (antes 130).
Clics sin la marca: 4 (igual). Primera página sin la marca: 5 (antes 4). Indexadas 176 (antes 172). Fichas en el puesto 40 o mejor: 3 (igual).
Competencia entre páginas: 17 (antes 18), aún lejos de la meta de 5; mentoplastia y ácido hialurónico siguen repartidos.
(Sección "Salen pero casi nadie abre": /plastic-surgery-in-colombia-facts-and-figures, /especialistas, /medicina-estetica, /labios-con-acido-hialuronico, /lipo-en-medellin-para-pacientes-de-estados-unidos, /how-to-choose-a-plastic-surgeon-in-medellin, /operarme-en-diciembre-en-colombia.)

## Foto del 7-dic-2026 (últimos 28 días: 8-nov al 5-dic)

**Total:** 18 clics · 1.423 impresiones · CTR 1,3 % · posición media 49,3.
De los 18 clics, 4 son de la búsqueda "noon clinic" (15 impr.), 10 llegan sin búsqueda visible y 4 por búsquedas sin la marca.

**Sin la marca (búsquedas que no dicen "noon"):** 4 clics · 967 impresiones en 195 búsquedas distintas ·
posición media 53,8. Por país: España 3/143 · Colombia 1/552 · México 0/120 · Estados Unidos 0/85 · Chile 0/15.
**Búsquedas sin la marca en primera página** (posición media 10 o mejor, 3 o más impresiones): **4** ("acido hialuronico labios precio colombia" 7,8,
"precio de labios con acido hialuronico" 8,5, "melasma dermico" 5,7, "que es el melasma y como se quita" 7,0).

**Países (clics / impresiones, todo):** Colombia 12/819 · España 3/188 · EE. UU. 2/130 · Francia 1/4 · México 0/140 · Chile 0/16 ·
Panamá 0/13 · Brasil 0/10 · Argentina 0/7 · Perú 0/7.

**Búsquedas sin la marca (top 10, impresiones · posición):** melasma 69 · 29 (3 clics) · mentoplastia medellin 8 · 68 (1 clic) ·
blefaroplastia precio medellín 42 · 85 · hilos tensores en senos 28 · 52 · cirugia de parpados en medellin 27 · 84 ·
hilos tensores senos 27 · 51 · cirugia de parpados caidos medellin 25 · 85 · bichectomia medellin 22 · 27 ·
melasma que es 19 · 28 · acido hialuronico medellin 18 · 67.

**Páginas (top 10, clics / impresiones):** / 10/60 · /melasma-por-que-aparece-y-como-se-trata 3/186 · /especialistas 1/21 ·
/mentoplastia 1/19 · /hifu 1/13 · /medicina-estetica 1/11 · /menton-y-mandibula-con-acido-hialuronico 1/6 · /tu-proceso 1/5 ·
/hilos-tensores-que-esperar-y-cuanto-dura-el-efecto 0/145 · /blefaroplastia 0/133.

**Búsquedas que compiten** (2 o más páginas de noon, 3 o más impresiones): **18 sin la marca** (antes 14; meta del plan: 5 o menos). Las principales:
- "mentoplastia en medellín" (24): /mentoplastia (pos. 26) · /rinoplastia-y-mentoplastia (63) · /menton-y-mandibula-con-acido-hialuronico · /cirugia-plastica. La dueña elegida (/mentoplastia) va primera.
- "mentoplastia medellin" (12): /mentoplastia (61) · /rinoplastia-y-mentoplastia (82) · /menton-y-mandibula-con-acido-hialuronico.
- "liposuccion en medellin" (18) y "liposucción medellín" (14): /liposuccion (83 y 76) · guía para EE. UU. (45 y 32) · /lipotransferencia-glutea-en-medellin (2 y 1, la fusión aún se nota).
- "acido hialuronico medellin" (18): /acido-hialuronico (97) · /labios-con-acido-hialuronico (19).
- "rhinoplasty medellin" (11): cinco páginas en inglés (puestos 16 a 88).
- "aumento de senos medellin" (10): guía para EE. UU. (18) · /mommy-makeover (10).
- Otras: bioestimuladores (2 búsquedas), rinoplastia medellin, mamoplastia medellin/medellín, "acido hialuronico en medellin", lipo papada, liposuction columbia, liposuction medellin, lipotransferencia precio, rinomodelacion.

**Cambió de página entre quincenas** (8 al 21-nov → 22-nov al 5-dic): 8 búsquedas.
"liposuccion en medellin" y "liposucción medellín" pasaron de la guía para EE. UU. a /liposuccion (la dueña elegida: buena señal);
"lipotransferencia precio colombia medellín" pasó a /lipotransferencia-glutea (la dueña elegida: buena señal);
"mentoplastia medellin" pasó de /mentoplastia a /rinoplastia-y-mentoplastia (4 de 8: al revés de lo previsto);
"acido hialuronico medellin" y "...en medellin" pasaron de /labios-con-acido-hialuronico a /acido-hialuronico; "rhinoplasty medellin" pasó a /rinoplastia; "bioestimuladores" pasó a la guía skinboosters (1 impr.).

**Cerca de la primera página** (sin contar las que salen solo por "noon clinic"): /hifu (18,5; "hifu medellin" 7),
/how-to-choose-a-plastic-surgeon-in-medellin (18,7; "top 5 plastic surgeons in medellin colombia" 11),
/skinboosters-o-bioestimuladores-cual-necesita-tu-piel (8,3; "bioestimuladores faciales" 8), /collagen-biostimulators-medellin (13,2; "bioestimuladores medellin" 2),
/lipo-360-medellin (10,3), /operarme-en-diciembre-en-colombia (5,1), /cuantos-dias-quedarse-en-colombia-despues-de-una-cirugia-plastica (10,8),
/cirugia-estetica-en-colombia-en-cifras (10,7), /por-que-noon (10,3). /especialistas, /medicina-estetica, /tu-proceso y /otra-ciudad solo por la marca: no cuentan.

**Seguimiento de las 10 fichas** (posición · impresiones): mentoplastia 37 · 19 · lipotransferencia-glutea 69 · 28 ·
rinoplastia-y-mentoplastia 72 · 30 · mastopexia-sin-implantes 93 · 1 · braquioplastia 36 · 13 · nutricion 34 · 68 ·
otoplastia 75 · 15 · liposuccion 77 · 20 · abdominoplastia 56 · 10 · mamoplastia-de-aumento 66 · 33.
La que más subió: braquioplastia (62 → 36). En el puesto 40 o mejor: 3 de 10 (mentoplastia, braquioplastia, nutricion; meta al 7-feb-2027: 4).

**Indexación:** 193 páginas en el sitemap, **172 en Google**, 21 todavía no (12 "Google no reconoce esta URL",
9 "Descubierta: actualmente sin indexar"). Son casi todas fichas en inglés para EE. UU. (facelift, hifu, prp, thigh-lift, thread-lift,
chemical-peel, skin-boosters, breast-lift, guides, why-noon-clinic…) y 2 en español (/cirugia-plastica-en-medellin-desde-atlanta, /seguro-de-viaje-para-operarse-en-el-exterior).

**Lectura:** clics 18 (antes 15) y apariciones 1.423 (antes 1.097). El aumento viene de Colombia (819, antes 623); EE. UU. 130 (antes 120).
Clics sin la marca: 4 (antes 3). Primera página sin la marca: 4 (antes 3). Indexadas 172 (antes 170). Fichas en el puesto 40 o mejor: 3 (antes 0).
Competencia entre páginas: 18 (antes 14), peor que la meta de 5; la liposucción y lipotransferencia ya pasaron a su dueña, pero mentoplastia y ácido hialurónico aún se reparten.
(Sección "Salen pero casi nadie abre": /especialistas, /hifu, /medicina-estetica, /how-to-choose-a-plastic-surgeon-in-medellin y /operarme-en-diciembre-en-colombia.)

## Foto del 30-nov-2026 (últimos 28 días: 1-nov al 28-nov)

**Total:** 15 clics · 1.097 impresiones · CTR 1,4 % · posición media 51,2.
De los 15 clics, 4 son de la búsqueda "noon clinic" (9 impr.), 8 llegan sin búsqueda visible y 3 por búsquedas sin la marca.

**Sin la marca (búsquedas que no dicen "noon"):** 3 clics · 746 impresiones en 187 búsquedas distintas ·
posición media 54,1. Por país: España 2/116 · Colombia 1/402 · Estados Unidos 0/89 · México 0/81 · Chile 0/14.
**Búsquedas sin la marca en primera página** (posición media 10 o mejor, 3 o más impresiones): **3** ("liposuccion medellin" 10,0,
"acido hialuronico labios precio colombia" 7,8, "melasma dermico" 5,7).

**Países (clics / impresiones, todo):** Colombia 12/623 · España 2/154 · EE. UU. 1/120 · México 0/93 · Chile 0/15 ·
Panamá 0/14 · Brasil 0/7 · Venezuela 0/7 · Argentina 0/5 · Reino Unido 0/4.

**Búsquedas sin la marca (top 10, impresiones · posición):** melasma 70 · 30 (2 clics) · mentoplastia medellin 5 · 69 (1 clic) ·
blefaroplastia precio medellín 24 · 86 · mentoplastia y rinoplastia 23 · 78 · cirugia de parpados en medellin 19 · 83 ·
blefaroplastia en medellin 18 · 83 · cirugia de parpados caidos medellin 17 · 84 · melasma que es 17 · 24 ·
bichectomia medellin 15 · 24 · hilos tensores senos 14 · 54.

**Páginas (top 10, clics / impresiones):** / 9/39 · /melasma-por-que-aparece-y-como-se-trata 2/170 · /especialistas 2/12 ·
/mentoplastia 1/11 · /hifu 1/9 · /blefaroplastia 0/96 · /hilos-tensores-que-esperar-y-cuanto-dura-el-efecto 0/87 ·
/manejo-medico-del-peso 0/67 · /nutricion 0/43 · /mastopexia 0/40.

**Búsquedas que compiten** (2 o más páginas de noon, 3 o más impresiones): **14 sin la marca** (antes 19). Las principales:
- "liposuccion en medellin" (16) y "liposucción medellín" (16): guía para EE. UU. · /liposuccion · /lipotransferencia-glutea-en-medellin (la fusión del 13-nov aún no se nota en Google).
- "acido hialuronico medellin" (13): /labios-con-acido-hialuronico (pos. 19) · /acido-hialuronico (pos. 97).
- "aumento de senos medellin" (10): guía para EE. UU. · /mommy-makeover (pos. 10).
- "mentoplastia en medellín" (9) y "mentoplastia medellin" (8): /mentoplastia · /rinoplastia-y-mentoplastia · /cirugia-plastica.
- "rhinoplasty medellin" (9): /rhinoplasty-medellin · /how-to-choose-a-plastic-surgeon-in-medellin · /rinoplastia · otra.
- "mamoplastia medellín" (7) y "mamoplastia medellin" (6): /mamoplastia-de-aumento · /mamoplastia-de-reduccion; más: lipotransferencia (2 búsquedas), bioestimuladores, lipo papada, liposuction columbia.

**Cambió de página entre quincenas** (1 al 14-nov → 15 al 28-nov): "liposucción medellín" pasó de la guía para EE. UU. a /liposuccion (3 de 5): va hacia la dueña elegida;
"rhinoplasty medellin" pasó de /rhinoplasty-medellin a /how-to-choose-a-plastic-surgeon-in-medellin (2 de 4);
"acido hialuronico medellin" pasó de /labios-con-acido-hialuronico a /acido-hialuronico (6 de 12).

**Cerca de la primera página** (sin contar las que salen solo por "noon clinic"): /hifu (6,7; "hifu medellin" 7),
/how-to-choose-a-plastic-surgeon-in-medellin (18,7; "top 5 plastic surgeons in medellin colombia" 11), /mommy-makeover (18,0; "aumento de senos medellin" 10),
/lipoabdominoplastia-con-transferencia-glutea (11,2), /lipo-360-medellin (10,3; "liposuction columbia" 14). /especialistas, /otra-ciudad y /tu-proceso solo por la marca: no cuentan.

**Seguimiento de las 10 fichas** (posición · impresiones): mentoplastia 52 · 11 · lipotransferencia-glutea 71 · 19 ·
rinoplastia-y-mentoplastia 75 · 32 · mastopexia-sin-implantes 89 · 13 · braquioplastia 62 · 5 · nutricion 43 · 43 ·
otoplastia 67 · 8 · liposuccion 77 · 16 · abdominoplastia 82 · 1 · mamoplastia-de-aumento 67 · 34.
La que más subió: mentoplastia (80 → 52). En el puesto 40 o mejor: 0 de 10 (meta al 7-feb-2027: 4); nutricion está en el 43.

**Indexación:** 192 páginas en el sitemap, **170 en Google**, 22 todavía no (9 "Google no reconoce esta URL",
13 "Descubierta: actualmente sin indexar"). Faltan sobre todo fichas en inglés para EE. UU. (facelift, hifu, prp, thigh-lift, thread-lift,
chemical-peel, skin-boosters, breast-lift, guides, why-noon-clinic…) y 3 en español (/que-es-noon-clinic, /cirugia-plastica-en-medellin-desde-atlanta, /que-preguntar-en-tu-valoracion-de-cirugia).

**Lectura:** clics iguales (15, antes 15) pero las apariciones subieron mucho: 1.097 (antes 654). El aumento viene de Colombia (623, antes 317);
EE. UU. bajó un poco (120, antes 134). Clics sin la marca: 3 (antes 2). Primera página sin la marca: 3 (antes 6). Indexadas 170 (antes 166).
Mentoplastia subió 28 puestos tras el refuerzo del 13-nov. Competencia entre páginas: 14 (antes 19).
(Sección "Salen pero casi nadie abre": /how-to-choose-a-plastic-surgeon-in-medellin, puesto 19 con 26 impr. y 0 clics.)

## Foto del 23-nov-2026 (últimos 28 días: 25-oct al 21-nov)

**Total:** 15 clics · 654 impresiones · CTR 2,3 % · posición media 46,6.
De los 15 clics, 5 son de la búsqueda "noon clinic" (13 impr.), 8 llegan sin búsqueda visible y 2 por búsquedas sin la marca.

**Sin la marca (búsquedas que no dicen "noon"):** 2 clics · 472 impresiones en 167 búsquedas distintas ·
posición media 52,2. Por país: Colombia 1/216 · España 1/71 · Estados Unidos 0/110 · México 0/34 · Chile 0/8.
**Búsquedas sin la marca en primera página** (posición media 10 o mejor, 3 o más impresiones): **6** ("melasma facial" 8,7,
"liposuccion medellin" 6,6, "acido hialuronico labios precio colombia" 7,8, "causas del melasma" 10,0, "melasma dermico" 5,7,
"que es melasma en la cara" 6,7).

**Países (clics / impresiones, todo):** Colombia 14/317 · España 1/80 · EE. UU. 0/134 · México 0/38 · Brasil 0/12 ·
Chile 0/8 · Venezuela 0/6 · Argentina 0/5 · Pakistán 0/5 · Reino Unido 0/4.

**Búsquedas sin la marca (top 10, impresiones · posición):** melasma 52 · 30 (1 clic) · mentoplastia y rinoplastia 30 · 76 ·
melasma que es 14 · 21 · mastopexia bogota 12 · 71 · melasma facial 12 · 9 · bioestimulador 11 · 66 ·
otoplasty columbia sc 9 · 75 · liposuccion en medellin 8 · 59 · bioestimuladores 8 · 57 · mentoplastia medellin 4 · 76 (1 clic).

**Páginas (top 10, clics / impresiones):** / 9/37 · /especialistas 5/22 · /melasma-por-que-aparece-y-como-se-trata 1/127 ·
/mentoplastia 1/11 · /rinoplastia-y-mentoplastia 0/33 · /lipo-en-medellin-para-pacientes-de-estados-unidos 0/27 ·
/bioestimuladores-de-colageno-que-son-y-para-quien 0/26 · /how-to-choose-a-plastic-surgeon-in-medellin 0/26 ·
/labios-con-acido-hialuronico 0/20 · /ear-surgery-medellin 0/19.

**Búsquedas que compiten** (2 o más páginas de noon, 3 o más impresiones): **19** (antes 14). Las principales:
- "mentoplastia y rinoplastia" (32): /rinoplastia-y-mentoplastia 26 (la principal) · /mentoplastia 6.
- "liposuccion en medellin" (16) y "liposucción medellín" (15): guía para EE. UU. · /liposuccion · /lipotransferencia-glutea-en-medellin · /liposuction-medellin.
- "mastopexia bogota" (14): /mastopexia · /mastopexia-con-implantes.
- "rhinoplasty medellin" (8), "plastic surgery in colombia medellin" (5), "plastic surgery in medellin" (4): /rhinoplasty-medellin o /plastic-surgery-medellin · /how-to-choose-a-plastic-surgeon-in-medellin · otras.
- "mentoplastia medellin" (6) y "mentoplastia en medellín" (6): /mentoplastia · /rinoplastia-y-mentoplastia · /cirugia-plastica.
- "aumento de senos medellin" (7): guía para EE. UU. · /mommy-makeover; "acido hialuronico medellin" (4); "bioestimuladores medellin" (3);
  "lipotransferencia" (3 búsquedas): /lipotransferencia-glutea · /lipotransferencia-glutea-en-medellin; gynecomastia/gyno surgery colombia (2); "liposuction columbia" (3); mastopexia precio colombia (3).
Ojo: las fusiones y los cambios de dueña del 13/16-nov (liposucción, lipotransferencia, mentoplastia) todavía no se notan: Google tarda semanas.

**Cambió de página entre quincenas** (25 al 7-nov → 8 al 21-nov): "plastic surgery in colombia medellin" y "plastic surgery in medellin" pasaron
a /how-to-choose-a-plastic-surgeon-in-medellin (1 impr. cada una); "rhinoplasty medellin" pasó en parte a esa misma guía (2 de 5);
"cuanto cuesta una lipotransferencia en medellin" y "lipotransferencia precio colombia medellín" cambiaron entre /lipotransferencia-glutea y la guía para EE. UU. (1 impr. cada una; pocos datos).

**Cerca de la primera página** (sin contar las que salen solo por "noon clinic"): /how-to-choose-a-plastic-surgeon-in-medellin (18,7; "top 5 plastic surgeons in medellin colombia" pos. 11),
/bichectomia (11,1; "bichectomia medellin"), /aumento-de-senos-en-medellin-desde-estados-unidos (15,8), /lipo-360-medellin (10,3; "liposuction columbia" 14),
/lipoabdominoplastia-con-transferencia-glutea (11,7). /cuantos-dias-quedarse... sale por "si": no cuenta. /especialistas, /tu-proceso, /otra-ciudad y /medicina-estetica solo por la marca: no cuentan.

**Seguimiento de las 10 fichas** (posición · impresiones): mentoplastia 80 · 11 · lipotransferencia-glutea 72 · 14 ·
rinoplastia-y-mentoplastia 81 · 33 · mastopexia-sin-implantes 86 · 16 · braquioplastia 84 · 4 · nutricion 49 · 17 ·
otoplastia 66 · 7 · liposuccion 75 · 10 · abdominoplastia 82 · 1 · mamoplastia-de-aumento 84 · 3.
La que más subió: nutricion (62 → 49). En el puesto 40 o mejor: 0 de 10 (meta al 7-feb-2027: 4).

**Indexación:** 189 páginas en el sitemap, **166 en Google**, 23 todavía no (9 "Google no reconoce esta URL",
14 "Descubierta: actualmente sin indexar"). Faltan sobre todo fichas en inglés para EE. UU. (facelift, hifu, prp, thigh-lift,
thread-lift, chemical-peel, skin-boosters, breast-lift, guides, why-noon-clinic, nutrition…) y 2 en español
(/cirugia-plastica-en-medellin-desde-atlanta, /rinomodelacion-con-acido-hialuronico-o-rinoplastia).

**Lectura:** parecido a la semana pasada: 15 clics (antes 14), 654 impresiones (antes 452) y 2 clics sin la marca (antes 1). El aumento de apariciones
viene de Colombia (317, antes 228) y también de EE. UU. (134, antes 91); los clics siguen casi todos de Colombia. Primera página sin la marca: 6 búsquedas (antes 1),
sobre todo de melasma. Indexadas 166 (antes 164). Ninguna ficha de las 10 está aún en el puesto 40 o mejor.
(Sección "Salen pero casi nadie abre": /how-to-choose-a-plastic-surgeon-in-medellin, puesto 19 con 26 impr. y 0 clics.)

## Foto del 16-nov-2026 (últimos 28 días: 18-oct al 14-nov)

**Total:** 14 clics · 452 impresiones · CTR 3,1 % · posición media 59,0.
De los 14 clics, 6 son de la búsqueda "noon clinic" (12 impr.), 7 llegan sin búsqueda visible y 1 por una búsqueda sin la marca.

**Sin la marca (búsquedas que no dicen "noon"):** 1 clic · 305 impresiones en 126 búsquedas distintas ·
posición media 67,5. Por país: Colombia 1/141 · Estados Unidos 0/77 · España 0/48 · México 0/14 · Chile 0/3.
**Búsquedas sin la marca en primera página** (posición media 10 o mejor, 3 o más impresiones): **1** ("melasma facial", pos. 5).

**Países (clics / impresiones, todo):** Colombia 14/228 · EE. UU. 0/91 · España 0/53 · México 0/16 · Brasil 0/11 ·
Venezuela 0/6 · Pakistán 0/5 · Argentina 0/3 · Bangladés 0/3 · Chile 0/3.

**Búsquedas sin la marca (top 10, impresiones · posición):** mentoplastia y rinoplastia 35 · 75 · melasma 25 · 38 ·
bioestimulador 9 · 66 · otoplasty columbia sc 9 · 75 · redondo beach nonsurgical rhinoplasty 7 · 75 ·
brachioplasty nora 6 · 54 · hilos tensores barranquilla 6 · 70 · liposucción medellín 6 · 79 ·
lipotransferencia medellín 6 · 77 · mentoplastia medellin 4 · 76 (1 clic).

**Páginas (top 10, clics / impresiones):** / 10/32 · /especialistas 4/23 · /mentoplastia 1/25 ·
/melasma-por-que-aparece-y-como-se-trata 0/48 · /rinoplastia-y-mentoplastia 0/24 ·
/bioestimuladores-de-colageno-que-son-y-para-quien 0/20 · /plastic-surgery-medellin 0/19 ·
/ear-surgery-medellin 0/18 · /lipotransferencia-glutea 0/17 · /mastopexia-sin-implantes 0/17.

**Búsquedas que compiten** (2 o más páginas de noon, 3 o más impresiones): **14** (antes 10).
- "mentoplastia y rinoplastia" (37): /mentoplastia 20 · /rinoplastia-y-mentoplastia 17 (la principal).
- "liposucción medellín" (13) y "liposuccion en medellin" (13): guía para EE. UU. · /liposuccion · /lipotransferencia-glutea-en-medellin · /liposuction-medellin.
- "mentoplastia medellin" (6) y "mentoplastia en medellín" (6): /mentoplastia · /rinoplastia-y-mentoplastia · /cirugia-plastica.
- "rhinoplasty medellin" (6): /rhinoplasty-medellin 4 · /plastic-surgery-medellin 1 · /rhinoplasty-in-medellin-colombia 1.
- "gynecomastia surgery colombia" (5) y "gyno surgery colombia" (3): /gynecomastia-surgery-medellin · /ginecomastia.
- "mastopexia bogota" (5), "mastopexia precio colombia" (3), "mastopexia sin implantes precio colombia" (3): /mastopexia · /mastopexia-con-implantes · /mastopexia-sin-implantes.
- "lipotransferencia precio colombia medellín" (4), "cuanto cuesta una lipotransferencia en medellin" (3), "lipotrasferencia medellin" (3): /lipotransferencia-glutea · /lipotransferencia-glutea-en-medellin.

**Cambió de página entre quincenas** (18 al 31-oct → 1 al 14-nov): "mentoplastia y rinoplastia" pasó de /mentoplastia
a /rinoplastia-y-mentoplastia (14 de 14); "gynecomastia surgery colombia" y "gyno surgery colombia" pasaron a /ginecomastia;
"rhinoplasty medellin" pasó a /rhinoplasty-medellin (4 de 5); "mastopexia sin implantes precio colombia" a /mastopexia;
"cuanto cuesta una lipotransferencia en medellin" a /lipotransferencia-glutea.

**Cerca de la primera página:** solo /cuantos-dias-quedarse-en-colombia-despues-de-una-cirugia-plastica (4,3; la búsqueda "si", poco útil)
y dos páginas por búsquedas que Google no muestra (/plastic-surgery-in-colombia-as-a-us-resident 7,0 y /por-que-noon 10,3).
/especialistas (8,3), /medicina-estetica, /tu-proceso y /otra-ciudad solo salen por "noon clinic": no cuentan.

**Seguimiento de las 10 fichas** (posición · impresiones): mentoplastia 77 · 25 · lipotransferencia-glutea 80 · 17 ·
rinoplastia-y-mentoplastia 82 · 24 · mastopexia-sin-implantes 86 · 17 · braquioplastia 76 · 8 · nutricion 62 · 14 ·
otoplastia 66 · 7 · liposuccion 81 · 8 · abdominoplastia 82 · 1 · mamoplastia-de-aumento 83 · 2.
La que más subió: otoplastia (70 → 66). En el puesto 40 o mejor: 0 de 10 (meta al 7-feb-2027: 4).

**Indexación:** 187 páginas en el sitemap, **164 en Google**, 23 todavía no (15 "Google no reconoce esta URL",
8 "Descubierta: actualmente sin indexar"). Faltan sobre todo fichas en inglés para EE. UU. (facelift, hifu, prp,
thigh-lift, chemical-peel, skin-boosters, breast-lift, guides, why-noon-clinic…) y 2 en español
(/cirugia-plastica-en-medellin-desde-atlanta, /skinboosters-o-bioestimuladores-cual-necesita-tu-piel).

**Lectura:** sube un poco: 14 clics (antes 8), 452 impresiones (antes 377) y el primer clic por una búsqueda sin la marca
("mentoplastia medellin"). El aumento viene de Colombia (228 impresiones, antes 180); EE. UU. 91 (antes 80). Indexadas 164 (antes 160).
Ojo: las búsquedas que compiten subieron a 14. Plan orgánico vigente: no tocar títulos/h1 antes del 4-dic.
(Sección "Salen pero casi nadie abre": ninguna.)

## Foto del 9-nov-2026 (últimos 28 días: 11-oct al 7-nov)

**Total:** 8 clics · 377 impresiones · CTR 2,1 % · posición media 64,9.
De los 8 clics, 4 son de la búsqueda "noon clinic" y 4 llegan sin búsqueda visible (Google no muestra la consulta).

**Sin la marca (búsquedas que no dicen "noon"):** 0 clics · 241 impresiones en 99 búsquedas distintas ·
posición media 76,5. Por país: Colombia 0/107 · Estados Unidos 0/68 · España 0/52 · Hungría 0/2 · Puerto Rico 0/2.
**Búsquedas sin la marca en primera página** (posición media 10 o mejor, 3 o más impresiones): **0**.

**Países (clics / impresiones, todo):** Colombia 7/180 · España 1/67 · Estados Unidos 0/80 · Brasil 0/12 ·
Pakistán 0/4 · Venezuela 0/4 · Argentina 0/3 · Rusia 0/3 · Bangladés 0/2 · Canadá 0/2.

**Búsquedas sin la marca (top 10, impresiones · posición):** mentoplastia y rinoplastia 46 · 75 ·
lipotransferencia medellín 9 · 80 · otoplasty columbia sc 9 · 75 · melasma 7 · 53 · redondo beach nonsurgical
rhinoplasty 7 · 75 · brachioplasty nora 6 · 54 · hilos tensores barranquilla 6 · 70 · gynecomastia surgery
colombia 5 · 79 · bioestimulador 4 · 67 · braquioplastia en medellin 4 · 74.

**Páginas (top 10, clics / impresiones):** / 5/31 · /especialistas 4/22 · /mentoplastia 0/41 ·
/lipotransferencia-glutea 0/20 · /plastic-surgery-medellin 0/19 · /ear-surgery-medellin 0/18 ·
/mastopexia-sin-implantes 0/17 · /rinoplastia-y-mentoplastia 0/17 · /nutricion 0/14 · /ginecomastia 0/10.

**Búsquedas que compiten** (2 o más páginas de noon, 3 o más impresiones): **10** (igual que el 7-nov).
- "mentoplastia y rinoplastia" (48): /mentoplastia 37 · /rinoplastia-y-mentoplastia 11 (la principal).
- "liposucción medellín" (8) y "liposuccion en medellin" (7): guía para EE. UU. · /liposuccion · /lipotransferencia-glutea-en-medellin · /liposuction-medellin.
- "mentoplastia en medellín" (6): /rinoplastia-y-mentoplastia 4 · /cirugia-plastica 2.
- "gynecomastia surgery colombia" (5): /gynecomastia-surgery-medellin 3 · /ginecomastia 2.
- "mastopexia bogota" (4): /mastopexia 2 · /mastopexia-con-implantes 2.
- "lipotransferencia precio colombia medellín" (3): /lipotransferencia-glutea 2 · /lipotransferencia-glutea-en-medellin 1.
- "mastopexia precio colombia" (3): /mastopexia-con-implantes 2 · /mastopexia-sin-implantes 1.
- "mastopexia sin implantes precio colombia" (3): /mastopexia-sin-implantes 2 · /mastopexia 1.
- "rhinoplasty medellin" (3): /rhinoplasty-medellin 2 · /plastic-surgery-medellin 1.

**Cambió de página entre quincenas** (11 al 24-oct → 25-oct al 7-nov): "mentoplastia y rinoplastia" sigue
pasando de /mentoplastia a /rinoplastia-y-mentoplastia (11 de 17); "gynecomastia surgery colombia" pasó a la ficha
en inglés; "mastopexia sin implantes precio colombia" pasó a /mastopexia (1 de 2).

**Cerca de la primera página:** ninguna por búsquedas que no sean la marca. /especialistas (9,4),
/medicina-estetica (11) y /tu-proceso (11,5) solo salen por "noon clinic": no cuentan.
/plastic-surgery-in-colombia-as-a-us-resident (5,7) con 3 impr. por búsquedas que Google no muestra.

**Seguimiento de las 10 fichas** (posición · impresiones): mentoplastia 77 · 41 · lipotransferencia-glutea
81 · 20 · rinoplastia-y-mentoplastia 83 · 17 · mastopexia-sin-implantes 86 · 17 · braquioplastia 76 · 8 ·
nutricion 62 · 14 · otoplastia 70 · 8 · liposuccion 84 · 4 · abdominoplastia 82 · 1 ·
mamoplastia-de-aumento 83 · 2. La que más subió: rinoplastia-y-mentoplastia (84 → 83).
En el puesto 40 o mejor: 0 de 10 (meta al 7-feb-2027: 4).

**Indexación:** 186 páginas en el sitemap, **160 en Google**, 26 todavía no (15 "Google no reconoce esta URL",
11 "Descubierta: actualmente sin indexar"). Faltan sobre todo fichas en inglés para EE. UU. (breast-lift, facelift,
hifu, prp, thigh-lift, guides, international-patients, why-noon-clinic…) y 2 en español
(/cirugia-plastica-en-medellin-desde-atlanta, /recuperacion-del-aumento-de-senos-que-esperar-las-primeras-semanas).

**Lectura:** casi igual a la línea base: 8 clics (antes 7), 377 impresiones (antes 363), y siguen sin llegar clics por
búsquedas sin la marca. Colombia 180 impresiones y EE. UU. 80 (sube de 73): el grueso viene de Colombia, con EE. UU.
creciendo despacio. Indexadas 160 (antes 151, método comparable con el 2-nov).

## Línea base del plan de 90 días (leída el 7-nov-2026 con el robot; datos del 9-oct al 5-nov)

**Total:** 7 clics · 363 impresiones · CTR 1,9 % · posición media 64,5.
De los 7 clics, 4 son de la búsqueda "noon clinic" y 3 llegan sin búsqueda visible (Google no muestra
la consulta).

**Sin la marca (búsquedas que no dicen "noon"):** 0 clics · 231 impresiones en 92 búsquedas distintas ·
posición media 76,7. Por país: Colombia 0/106 · Estados Unidos 0/61 · España 0/51.
**Búsquedas sin la marca en primera página** (posición media 10 o mejor, 3 o más impresiones): **0**.

**Países (clics / impresiones, todo):** Colombia 6/178 · Estados Unidos 0/73 · España 1/66 · Brasil 0/12 ·
Venezuela 0/4 · Argentina 0/3 · Rusia 0/3 · Canadá 0/2 · Hungría 0/2 · México 0/2.

**Búsquedas sin la marca (top 10, impresiones · posición):** mentoplastia y rinoplastia 46 · 74 ·
lipotransferencia medellín 9 · 80 · otoplasty columbia sc 9 · 75 · redondo beach nonsurgical rhinoplasty
7 · 75 · brachioplasty nora 6 · 54 · hilos tensores barranquilla 6 · 70 · gynecomastia surgery colombia
5 · 79 · braquioplastia en medellin 4 · 74 · liposucción medellín 4 · 83 · melasma 4 · 52.

**Búsquedas que compiten** (2 o más páginas de noon para la misma búsqueda, 3 o más impresiones): **10**.
- "mentoplastia y rinoplastia" (48): /mentoplastia 39 · /rinoplastia-y-mentoplastia 9.
- "liposucción medellín" (8) y "liposuccion en medellin" (7): reparten entre la guía para EE. UU.
  /lipo-en-medellin-para-pacientes-de-estados-unidos, /liposuccion, /lipotransferencia-glutea-en-medellin
  y /liposuction-medellin.
- "mentoplastia en medellín" (6): /rinoplastia-y-mentoplastia 4 · /cirugia-plastica 2.
- "gynecomastia surgery colombia" (5): /gynecomastia-surgery-medellin 3 · /ginecomastia 2.
- "mastopexia bogota" (4): /mastopexia 2 · /mastopexia-con-implantes 2.
- "lipotransferencia precio colombia medellín" (3): /lipotransferencia-glutea 2 · la guía para EE. UU. 1.
- "mastopexia precio colombia" (3): /mastopexia-con-implantes 2 · /mastopexia-sin-implantes 1.
- "mastopexia sin implantes precio colombia" (3): /mastopexia-sin-implantes 2 · /mastopexia 1.
- "rhinoplasty medellin" (3): /rhinoplasty-medellin 2 · /plastic-surgery-medellin 1.
- (La marca "noon clinic" sale en 6 páginas: es normal y no cuenta.)

**Cambió de página entre quincenas** (9 al 22-oct → 23-oct al 5-nov): "mentoplastia y rinoplastia" pasó
de /mentoplastia (33) a /rinoplastia-y-mentoplastia (9 de 15): el arreglo de títulos del 27-oct está
funcionando, no hay que tocarlo. "gynecomastia surgery colombia" pasó de /ginecomastia a la ficha en inglés.

**Cerca de la primera página:** ninguna por búsquedas que no sean la marca. /especialistas (9,8),
/medicina-estetica (11) y /tu-proceso (11,5) solo salen por "noon clinic": no cuentan como avance.

**Seguimiento de las 10 fichas** (posición · impresiones): mentoplastia 76 · 43 · lipotransferencia-glutea
82 · 24 · rinoplastia-y-mentoplastia 84 · 15 · mastopexia-sin-implantes 86 · 17 · braquioplastia 76 · 8 ·
nutricion 62 · 14 · otoplastia 70 · 8 · liposuccion 84 · 4 · abdominoplastia 82 · 1 ·
mamoplastia-de-aumento 83 · 2. En el puesto 40 o mejor: 0 de 10 (meta al 7-feb-2027: 4).

**Lectura:** lo que trae Google es de Colombia y casi todo pregunta por una cirugía concreta o por su
precio, lejos de la primera página (puestos 60 a 98). Por eso la cola nueva de `temas.md` (sección J) sale
de estas búsquedas, y la agencia deja de reescribir guías con 4 a 9 impresiones.

