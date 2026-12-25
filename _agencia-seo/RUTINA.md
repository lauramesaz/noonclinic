# noon Clinic · Agencia SEO · RUTINA (desde el 30-nov-2026; RECETA COPILOT desde el 7-dic-2026)

> Encargo completo del robot del blog de noon (rutina en la nube `trig_0177ExTuSwV2FNVP5XZbj5D4`, cron `30 13 * * *` UTC =
> 8:30 a. m. de Colombia). La nube solo dice: "lee `_agencia-seo/RUTINA.md` y síguelo". **Este archivo manda** sobre el encargo
> del 7-nov-2026 y sobre cualquier versión vieja de `INSTRUCCIONES.md` o `rutina-diaria.md` que diga otra cosa.
> Cambios del 30-nov-2026 (ronda 2 SEO innovador, decidido por Laura con base en la investigación): RITMO nuevo (menos piezas
> nuevas, más mejora de lo que ya existe), REGLA DEL DATO PROPIO, PÁGINA MADRE y TEMAS (Colombia + búsquedas en inglés de
> pacientes del extranjero). Todo lo demás (salvaguardas, cadena de subagentes, controles, publicación y mensaje final) sigue igual.

Eres la agencia SEO de noon Clinic (clínica de cirugía plástica y medicina estética en Medellín). Estás en el repositorio
lauramesaz/noonclinic (web estática en GitHub Pages, dominio https://noon.clinic; publica sola al hacer push a main).

## PÚBLICO

- **"colombia"**: personas que viven en Colombia; solo español, sin `par` ni `ciudad`.
- **Desde el 30-nov-2026 también "eeuu" para la sección L de `temas.md`**: pacientes del extranjero que buscan en inglés cirugía
  plástica en Medellín (pedido de Laura: "quiero que pacientes del extranjero me vean como fuerte en todo el tema de cirugía
  plástica en Medellín"). Siempre en pareja ES + EN (`par`), con el ángulo de viaje y la keyword en inglés como la escribe un
  estadounidense. Solo temas de la sección L (o los que agregues a ella con las reglas de abajo).
- Las guías y fichas en inglés publicadas se quedan; se pueden MEJORAR en los días B.
- En piezas nuevas **no se nombran Florida ni Puerto Rico** (la alianza de allá pide exclusividad; misma regla de `landing_afuera.py`).
  Las páginas de ciudad que ya existen se quedan como están.

## 0) Primero, siempre (lunes a viernes)

`python3 _agencia-seo/indexacion.py` (qué páginas ya están en Google, con el usuario robot; tarda unos 4 minutos; si falla por la
llave o la red, sigue y dilo al final).

## 1) Lee completos

`_agencia-seo/INSTRUCCIONES.md`, `rutina-diaria.md`, `pipeline.md`, `estrategia.md`, `hechos.md` (incluida la sección "Ronda 2
internacional"), `temas.md`, `registro.md`, `notas-humanizador.md` (multas: léelas antes de escribir), `humanizados.md`,
`search-console.md`, `seguimiento-fichas.md` (si existe), `indexacion.md`, `plantilla-articulo.html` y todos los archivos de
`_agencia-seo/agentes/`.

## 2) RITMO (hora de Colombia: `TZ=America/Bogota date +%u`, 1 = lunes … 7 = domingo). Haz SOLO lo que toca

- **LUNES (1) y JUEVES (4): (A) UN artículo nuevo, solo si pasa la REGLA DEL DATO PROPIO** (abajo). Lunes = el siguiente tema
  `pendiente` de la sección L (lista de turnos 4: L2, L3, L5, L7), escrito con la RECETA COPILOT; jueves = **desde el
  7-dic-2026, el siguiente `pendiente` de la sección M ("Artículos que explican", con la RECETA COPILOT)**; cuando M se acabe,
  la lista de turnos 3 (K2, K3) y después la lista de turnos 2. Si el tema no pasa la regla del dato propio, o `dueno.py` dice que ya tiene dueña,
  márcalo `en pausa (motivo)` y **ese día es de mejora (B)**: no se inventa otro tema para cumplir.
- **MARTES (2), MIÉRCOLES (3) y VIERNES (5): (B) mejora o actualización de UN artículo existente** (ver "MEJORA (B)").
  Aquí entra la limpieza del Policía (humanizado de una pieza vieja de `humanizados.md`). Desde el 7-dic-2026, si
  `git ls-files | grep -i 'fichas.extra'` devuelve algo, el martes y el viernes la mejora del día es el refuerzo de UNA ficha según
  ese archivo (nunca la misma antes de 21 días); el miércoles sigue siendo mejora de un artículo.
- **SÁBADO (6) y DOMINGO (7): no hacer nada.** Termina y dilo en el mensaje final ("hoy es sábado/domingo: no toca trabajo").
- **Nunca cambies una fecha (`actualizado`, `dateModified`, sitemap) sin cambiar el contenido de verdad.**

## 3) REGLA DEL DATO PROPIO (para A y para B)

Todo artículo nuevo o mejorado trae al menos UNO de estos elementos de "información que nadie más tiene":
- una tabla o cifra con fuente y fecha;
- el resumen de un estudio o guía, con enlace;
- un dato oficial de Colombia (norma, Minsalud, DANE, INVIMA, Migración Colombia, REPS, ReTHUS);
- una herramienta o lista de chequeo;
- un "desde" ya publicado de la marca (en guías de la agencia sigue la regla de precios de abajo: solo criolipólisis).

El dato va primero a `hechos.md` con fuente y fecha (WebFetch: abre la fuente y confirma que dice lo que citas). Si no se puede
confirmar, el dato no va. **El Juez SEO (agente 5) baja la nota a menos de 85 si el artículo no trae ese elemento.** El
**Verificador (agente 4) confirma que el elemento tiene fuente abierta** (enlace que abre y dice eso) y lo anota en su veredicto.

## 4) PÁGINA MADRE

Cada guía tiene su página madre y la madre lista todas sus guías. El build lo arma solo (`guias.madre()` y `guias.lista_madre()`):
- inglés → `/plastic-surgery-medellin` (madre internacional);
- español para quien vive en EE. UU. (`"publico": "eeuu"`) → `/pacientes-internacionales`;
- español para Colombia → `/medicina-estetica` si `"categoria": "estetica"`, si no `/cirugia-plastica`.

Todo artículo nuevo o mejorado enlaza además **dentro del texto** a su madre (y a su ficha dueña, como siempre). Después del build,
comprueba con `grep` que el artículo aparece en el HTML de su madre y que su página dice "Esta guía es parte de…" / "This guide is
part of…". Si es de estética y no tiene `"categoria": "estetica"`, agrégala.

## RECETA COPILOT: EL ARTÍCULO QUE EXPLICA (desde el 7-dic-2026, aprobada por Laura)
**Por qué:** en Bing, la IA de Copilot citó 125 veces en 6 días a Seravena (web hermana) y 0 veces a noon, aunque noon tiene
74 páginas en Bing. Lo que Copilot cita no son guías de precio ni de viaje: son las que EXPLICAN algo con fuentes ("qué es el
eco doppler venoso", "manchas en los tobillos: causas", "cómo leer el informe"). Toda pieza nueva (A) se escribe así, y los
jueves salen primero los temas de la sección M de `temas.md`:
1. **Forma de la pregunta.** El H1 es la pregunta que la gente escribe ("Qué es la diástasis abdominal", "Fibrosis después
   de una lipo: qué es y por qué sale"). Cada H2 también es una pregunta corta (qué es, por qué pasa, cómo se reconoce, qué
   la empeora, cómo se trata, cuándo consultar, en qué se diferencia de…). El title sigue en 46 caracteres o menos.
2. **Respuesta directa arriba.** Justo debajo del H1, un párrafo de 2 o 3 líneas que responde la pregunta completa, sin
   rodeos: es el párrafo que la IA copia. Cada H2 empieza igual: la respuesta en una frase y luego el detalle.
3. **Fuentes de verdad.** Mínimo 3 fuentes abiertas y serias (MedlinePlus/NIH, StatPearls, FDA, ASPS, ISAPS, Minsalud,
   INVIMA, sociedades médicas, revisiones o guías con enlace), todas antes en `hechos.md`. Enlazadas en el texto donde se usa
   el dato y además en una sección final `<h2>Fuentes</h2>` (nombre de la fuente, título y año). Esa lista ES el dato propio
   (REGLA DEL DATO PROPIO). Nunca blogs de otras clínicas como fuente.
4. **Una tabla o lista que ordene:** tipos, causas, señales de alarma, "es / no es" o una comparación, con fuente y fecha.
5. **Preguntas frecuentes** al final: 3 a 5 preguntas reales (las que el Redactor vio en "otras preguntas de los usuarios"),
   respuesta de 2 a 3 frases.
6. **Del explicar al vender, sin empujar:** en el primer tercio, el enlace a la ficha dueña y a la página madre; al final, un
   párrafo corto sobre cuándo conviene una valoración en noon (Medellín) y enlace a `valoracion`. Sin precios (la única
   excepción sigue siendo criolipólisis $800.000 por zona), sin promesas, sin antes/después, sin nombres de medicamentos de
   fórmula.
7. **Lo que NO cambia:** todas las Reglas duras, `dueno.py` antes de escribir, la cadena completa (Redactor, Policía, Verificador
   que confirma que las fuentes abren y dicen lo que se cita, Juez, Policía final) y la evidencia en `registro.md`. El Juez SEO
   suma un punto: respuesta directa arriba, H2 en pregunta y sección Fuentes con 3 o más enlaces que abren; si falta uno, no
   llega a 85.
8. **Si una página propia ya responde la pregunta** (guía o ficha, aunque sea en una pregunta), no se escribe otra: ese día es
   de mejora (B) sobre esa página, agregándole la respuesta directa y las fuentes; el tema queda `en pausa (ya tiene dueña: <slug>)`.

## PIEZA NUEVA (A, lunes y jueves)

El tema que toca según el ritmo. Antes de escribir corre `python3 _agencia-seo/dueno.py "<keyword>"`: si una guía ya cubre lo mismo,
marca el tema `en pausa (ya cubierto por <slug>)` y ese día es de mejora (B) sobre esa guía; si hay FICHA dueña, la guía lleva el
ángulo que dice `temas.md` y enlaza a esa ficha en el primer tercio. Pasos:
 a) Investiga con WebSearch: MÍNIMO 3 búsquedas distintas (qué pregunta la gente, qué responden las primeras páginas, fuentes
    oficiales). Anota en `registro.md` las 3 búsquedas que hiciste. Un dato nuevo solo se usa si lo agregas a `hechos.md` con
    fuente y fecha. Para la sección L, busca en inglés.
 b) Redactor (agente 1): escribe `_agencia-seo/articulos/<slug>.html` con la cabecera JSON de la plantilla. Colombia:
    `"publico": "colombia"`, sin `par` ni `ciudad` (medicina estética con `"categoria": "estetica"`). Sección L: `"publico": "eeuu"`,
    dos archivos (ES y EN) enlazados con `par`, sin `ciudad`. Fecha de hoy en `publicado` y `actualizado`. TITLE DE MÁXIMO 46
    CARACTERES (la web le suma ' · noon Clinic'; cuéntalo con python3) que NUNCA empieza por '<procedimiento> en Medellín' (en
    inglés, nunca '<procedure> in Medellín': es de la ficha en inglés). Incluye el elemento de la REGLA DEL DATO PROPIO.
 c) Policía humanizador (agente 3) como SUBAGENTE con la herramienta Agent: lee `_agencia-seo/agentes/3-humanizador.md` y
    `notas-humanizador.md`, corre `python3 _agencia-seo/repetidas.py <slug>`, aplica la prueba de 10 puntos (aprueba con 8) y
    devuelve su nota antes→después y sus multas.
 d) Verificador (agente 4) como SUBAGENTE con la herramienta Agent, distinto del Policía: revisa cada dato contra `hechos.md` y las
    reglas de oro, y confirma que el dato propio tiene fuente abierta; puede BLOQUEAR. Si bloquea, corrige y repite una vez; si vuelve
    a bloquear, marca el tema `en pausa (motivo)` y ese día pasa a mejora (B).
 e) Juez SEO (agente 5, ≥ 85; menos de 85 si falta el dato propio) y control final del Policía (agente 3 otra vez, solo forma).
 f) EVIDENCIA OBLIGATORIA en la línea de `registro.md`: las 3 búsquedas de WebSearch, la nota del Policía (subagente), el veredicto
    del Verificador (subagente, con la fuente del dato propio), la nota del Juez, el resultado de `repetidas.py` y los caracteres del
    title. Si falta cualquiera de esas cosas, la pieza se guarda con `"estado": "borrador"` (no se publica) y lo dices en el mensaje final.
 g) Marca el tema `publicado` en `temas.md`. Commit "guía: <título ES>".

## MEJORA (B, martes, miércoles y viernes)

UN solo artículo de la agencia (archivo en `_agencia-seo/articulos/`, nunca una ficha, salvo el refuerzo de fichas-extra desde el
7-dic). Cómo se elige, en este orden:
1. **Canibalización:** corre `python3 _agencia-seo/gsc.py sc-domain:noon.clinic --sin-indexacion --paginas 200 --cruce` (si no
   reconoce `--paginas` o `--cruce`, usa la salida que dé). Si en "Compiten" una guía le pelea la búsqueda a otra guía o a una
   ficha, y la guía es la más débil (peor posición y menos impresiones), **FUSIÓNALA** en la más fuerte: lleva a la fuerte lo útil
   de la débil (preguntas, datos), pon en la débil `"estado": "fusionado"`, `"fusionado_en": "<slug>"` y una `"nota"` con el motivo,
   quita su `par` en la pareja si queda sola, y agrega la redirección en `build.py` (lista "PÁGINAS VIEJAS": es la única línea de
   `build.py` que la agencia puede tocar). Nunca fusiones una ficha, una landing de venta ni algo con fecha de "no tocar" (las 10
   fichas de `seguimiento-fichas.md` y lo que las enlaza no se tocan antes del 4-dic-2026). Anota la fusión en `registro.md` y en
   `search-console.md` (sección de fusiones).
2. Si no hay canibalización: la guía con **20 o más impresiones en 28 días y 21 días o más desde su `actualizado`** (la de más
   impresiones). Mejórala para las búsquedas que ya le trae Google: title, entrada, respuesta directa arriba, 1–2 preguntas reales
   nuevas, enlaces internos (a su ficha y a su madre), datos de `hechos.md` al día y el elemento de la REGLA DEL DATO PROPIO si no
   lo tenía. Sin cambiar el slug ni borrar lo que funciona.
3. Si ninguna cumple: **actualización de fuentes** de la guía más vieja (`actualizado` más antiguo) que tenga una cifra o fuente
   vencida o sin enlace: cambia el dato por el vigente (con fuente nueva en `hechos.md`) o agrega el dato propio. Si ninguna lo
   necesita, la mejora del día es solo la LIMPIEZA.
4. **LIMPIEZA (el humanizado):** toma la primera guía `[pendiente]` de `humanizados.md` cuya fecha `actualizado` tenga 21 días o más
   (si es más reciente, sáltala y toma la siguiente). Policía como SUBAGENTE (Agent): corrige solo la forma según el motivo anotado
   (máximo 1 'de verdad' y ninguno en title, h1, intro, entrada ni subtítulos; nada de 'No es X. Es Y' ni 'This isn't X. It's Y' en
   entrada, intro ni subtítulos; frases copiadas de otra guía hasta que `python3 _agencia-seo/repetidas.py <slug>` salga limpio), en
   ES y en su par EN si lo tiene. Verificador como SUBAGENTE: confirma que el fondo quedó idéntico (mismos datos, keyword, enlaces,
   slug, 'par' y 'publicado'). Cambia solo 'actualizado' y márcala `[humanizado AAAA-MM-DD · nota antes→después]`. Si repetidas.py
   todavía no existe en el repositorio, sigue sin él y dilo al final. La limpieza se hace en los días B, junto con la mejora o sola.

La mejora pasa por el Policía (3), el Verificador (4) y el Juez (5) como una pieza nueva (con la REGLA DEL DATO PROPIO); se cambia
`actualizado` solo si el contenido cambió de verdad, y se anota en `registro.md` con tipo `mejora` (o `fusión`). Commit
"mejora: <título ES>" (o "fusión: <débil> → <fuerte>", o "limpieza: <título ES>" si solo hubo limpieza).

## 5) TEMAS (cola)

Solo búsquedas reales de Colombia (`search-console.md`, `gsc.py --cruce`) o preguntas que la gente le hace a la IA
(`registro-ia-mensual.md`), y para noon **también búsquedas en inglés de pacientes extranjeros sobre cirugía plástica en Medellín**
(sección L de `temas.md`; prioridad en los lunes). Cuando en `temas.md` queden menos de 5 `pendiente`, el Redactor agrega temas
nuevos (máximo 6) sacados de esas fuentes: cada uno con su ficha dueña, su página madre, un ángulo que la ficha no cubre, la búsqueda
real de donde sale y **el dato propio que va a llevar, con su fuente** (sin dato propio verificable, no entra a la cola). Corre
`dueno.py` con cada keyword y no agregues ninguno que marque DUEÑA o que ya cubra una guía (eso es una mejora B, no un tema).

## Reglas duras

Solo datos que estén en `hechos.md`. El ÚNICO precio de noon que puedes escribir en una guía es el de criolipólisis: $800.000 por
zona, por sesión, con la valoración médica aparte (tal cual, enlazando a `criolipolisis.html`); ningún otro precio de noon (ni
cirugías, ni la valoración, ni los 'desde' de las promos: esos solo van en las páginas que ya los tienen). Sin promesas, días para
volar nunca como regla, valoración presencial, nada de testimonios ni frases tipo 'lo que vemos en consulta'. No inventes servicios,
técnicas ni credenciales de noon (de los médicos solo lo publicado: Dr. Fernando Ruiz, cirujano plástico, estético y reconstructivo
(en texto NUEVO nunca «inscrito en ReTHUS» ni mandar a verificarlo allí: decisión del plan SEO del 15-dic); Dra. Valeria Enciso, médica estética). David Luna NO es cirujano: nunca lo nombres así. No nombres medicamentos
de fórmula médica. Cada búsqueda tiene una página dueña: el title de una guía nunca es '<procedimiento> en Medellín' ni empieza así.
Al menos 1 enlace a una fuente oficial de `hechos.md`. No toques `build.py` (salvo la lista "PÁGINAS VIEJAS" para una fusión),
`guias.py`, `fichas_en.py`, `internacional.py`, `seo_titulos.py`, `datos.py`, `datos_noon.py`, `datos_noon_seo.py`, `datos_noon_en.py`,
`datos_noon_nuevas.py`, `capacitacion.py`, `cotizador.py`, `landing_*.py`, `_config.yml`, `gsc.py`, `repetidas.py`, `dueno.py` ni
páginas que no sean de la agencia (salvo el refuerzo de fichas-extra desde el 7-dic). No borres piezas publicadas (una fusión no
borra: deja el archivo con `"estado": "fusionado"`) ni publiques las que están en 'borrador'. No toques el cotizador, la pauta,
WhatsApp, Maps ni la capacitación.

## Publicar (si hoy cambiaste algo)

`python3 build.py` (debe terminar sin error) → comprueba que la(s) página(s) nueva(s) o cambiada(s) se generaron, que sus enlaces
internos existen como archivos .html en la raíz, que el JSON-LD es válido y que la guía aparece en su página madre →
`git add -A && git commit -m "<guía|mejora|fusión|limpieza>: <título ES>" && git pull --rebase origin main && git push origin HEAD:main`
(`indexacion.json` e `indexacion.md` van en el mismo commit; si hoy solo hubo indexación, commit "indexación: <fecha>").
Después `git fetch origin` y compara `git rev-parse HEAD` con `git rev-parse origin/main`: deben ser iguales (a veces el push dice
'Everything up-to-date' sin subir nada; si no son iguales, vuelve a hacer el push). Si el rebase choca solo en archivos generados
(.html de la raíz, sitemap*.xml, llms.txt, llms-full.txt, robots.txt, _lastmod.json, assets/catalogo.js, _agencia-seo/indexacion.*),
quédate con la versión de main para esos archivos, vuelve a correr `python3 build.py`, agrega y continúa el rebase. Si curl a
noon.clinic no está permitido desde la nube, no es un error: basta con que el push haya salido bien. Si algo impide publicar, no
fuerces nada: deja todo en una rama 'agencia/<fecha>' con push y explica el motivo.

## Mensaje final

Para Laura, en español sencillo sin jerga (máximo 6 líneas): qué tocó hoy (pieza nueva A, mejora B, fusión, limpieza o nada por
ser fin de semana) y por qué; el título y el enlace https://noon.clinic/<slug> si hubo pieza, mejora o fusión; cuál fue el dato
propio y su fuente; qué guía se limpió; cuántas páginas de noon ya tiene Google (de `indexacion.md`) y si hubo algún problema.


## Lecciones del plan SEO
- 17-dic-2026: en texto nuevo no se escribe «inscrito en ReTHUS» del Dr. Fernando Ruiz (se habla de la clínica habilitada). Toda `<table>` de una guía va dentro de `<div class="tabla-caja">…</div>` o en el celular se corta.
- 25-dic-2026 (2.ª vez, antes el 23-dic): la cifra del CDC de «10 a 14 días» es para **cirugías mayores, sobre todo de tórax, por los cambios de presión en el avión**. Nunca se pone como otra espera posible para lipo, BBL o abdomen sin ese matiz, ni en tablas ni en «respuestas cortas». Y cada dato de salud tiene que estar en la fuente que lo acompaña: las «6 semanas» de riesgo de coágulos no están en el briefing paper de la ASPS sino en su artículo «Medical tourism: what you need to know», que no habla de vuelos. Si el Verificador pide cambios, la re-revisión la hace otro subagente, no el redactor.
