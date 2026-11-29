# Historia del repo (hasta el 30 oct 2026)

Archivo único: junta lo que antes estaba en `docs/historia/`, `docs/lote-1`, `lote-2` y `lote-3`.

---

## memory-hasta-2026-10-30.md

# Memory — Preferencias y Aprendizajes

## Tono y comunicación

- Directo y eficiente, sin introducciones. Respuestas concisas, sin textos largos.
- Actualizar este archivo de forma proactiva cuando el usuario indique nuevas preferencias; confirmar en el chat.

## Videos de Karen

- Flujo con una aprobación por etapa (ver la skill). Orden desde el 17 oct 2026: transcripción → tabla → portada → video → copy → hecho. Cada etapa se envía y se espera su «aprobado».
- La portada va como primer cuadro del video y debe quedar entre y=300 y y=1620 (Instagram la recorta a 3:4). Ganchos cortos (≈30 caracteres máximo): los largos tapan la cara.
- Encuadre de ojos fijo en la línea del tercio superior (`encuadre.py`), sin seguimiento. El script sube el zoom solo si ella está muy abajo en el cuadro (08: 1.26).
- **Zooms:** punch-ins (1.0 ↔ 1.08, 0.3 s) en cambios de bloque solo si el zoom base es ≈1.15 (06). Con zoom base alto o ella muy cerca de la cámara, `"zooms": []` (08, 09, 10). Ante la duda, mostrar la prueba y preguntar. No usar otras transiciones.
- **Archivos de prueba:** siempre en 720p con `SendUserFile` (los de ≈70–90 MB no cargan en el visor); el guardado final es 1080p (`-crf 26`, ≈27–37 MB). No enviar un archivo hasta que el `ffmpeg` del render termine y `ffprobe` confirme la duración.
- **Identidad gráfica (17 oct 2026, pedido de Karen):** desde el 09, los videos nuevos llevan gancho, rótulo con cédula 11009616, escenas gráficas (máx. 40 % del video, 3 a 5 s cada una, transición de línea con nodo) y aviso «Este video orienta y no diagnostica.». Los 01 a 08 no se rehacen. La marca vive en `docs/marca/` del repo del portafolio. Sonido de marca: solo borrador, no usar.
- Los cambios aprobados se suben directo a `main`.

## Cómo le gusta editar (aprendido en V11 a V14)

- **Regla de trabajo:** al terminar cada video, actualizar `memory.md` y la skill con lo aprendido (preferencias, errores, trucos). No esperar a que lo pida.
- **Aprobaciones:** responde «Aprobado», «Continúa» o elige una opción por número/nombre. Si una opción es ambigua, tomar la lectura literal y decirlo en una línea.
- **Cuando rechaza una tabla** («dame algo nuevo», «más retenedor»): no repetir la anterior con retoques. Rehacerla con otra idea o preguntar antes con `AskUserQuestion`. Si pregunta «¿cuál es la diferencia?», responder con una tabla comparada corta.
- **Portada:** primero se elige el gancho entre 3 y luego el cuadro entre 3 (hoja con 3 portadas lado a lado). Prefiere cuadros con sonrisa leve o mirada serena a cámara; descartó uno hablando con la boca abierta.
- **Ritmo y retención:** quiere elementos que mantengan al espectador: gancho fuerte, algo en pantalla cada 3 a 5 s, pastillas numeradas como avance y cierre que repite los pasos. Pidió menos zooms en V12 (2 a 3) y aceptó 5 a 6 en V13 y V14.
- **Guiones:** respeta lo que Karen dice; corregir solo errores de Whisper, anotar el resto en «Por confirmar». Los videos de un mismo tema (11 a 14) llevan aviso de «no publicar seguidos».
- **Formatos que le funcionan:** guía práctica (pasos 1/2/3), mitos con escena `dividida`, mapas `esquema` y pasos `proceso`; cierre con pregunta para comentarios cuando ella la hace.
- **Respuestas:** cortas, con tabla cuando se compara o se muestra la tabla de elementos.

- **Karen visible (corrección de Eduardo en V15):** las escenas suman como máximo ≈30 % (aunque el tope duro sea 40 %) y entre escenas debe haber ≥3 s de Karen en cámara; ninguna racha de escenas pegadas debe pasar de ≈8 s. Antes de enseñar el video, correr `revisar.sh` y auditar el spec (racha sin Karen, % real con las duraciones finales). Las listas largas van como destacados sobre ella, no como escena.
- **Fusión de tomas (V15):** cuando Karen manda dos tomas del mismo guion y quiere «lo mejor de cada una»: transcribir ambas, elegir frase por frase (menos errores, mejor pausa, frase completa), minimizar los cambios de toma (2 fue lo ideal) y taparlos con escenas a pantalla completa porque el fondo cambia (seto verde / pared blanca). Se usa `scripts/fusionar.py`; encuadre por toma con `encuadre.py`; cortes en pausas con fundidos de 30 ms.
- **Portada de un video sin TDAH:** pedir/confirmar la etiqueta («Consejo de bienestar»). Eduardo prefiere ganchos muy cortos (≤25 caracteres) que llamen la atención («¿Qué me pasa?») y rechaza cuadros hablando con la boca abierta; si rechaza las 3 opciones, revisar ≈28 cuadros en una hoja y proponer otros 3.
- **Etiquetas de escena:** `servicio: adultos` pinta «TDAH ADULTOS»; usar `informativo` en videos que no hablan de TDAH.
- **Esperas:** no usar `pgrep -f` con un texto que aparezca en el propio comando del bucle; guardar el PID del script (`pgrep -f "^bash …/renderizar.sh"`) y esperar con `kill -0`.

- **Tomas con encuadre cercano (V16):** ella casi llena el cuadro aunque el zoom base sea 1.15; se pregunta y, si Eduardo dice sin zooms, `"zooms": []`. Con cámara cercana, todos los elementos van fuera de la cara (gancho arriba, cierre abajo).
- **Cierre:** que el aviso «Este video orienta y no diagnostica.» se vea ≥3 s: `url_en` ≈4 s antes del final (el aviso entra 0.1 s después) y chips cortos (≤3 palabras) para que no se parta en 3 líneas y choque con el subtítulo.
- **Anclas de `componer.py`:** la palabra buscada debe empezar *después* del tiempo dado; usar 0.1 a 0.3 s antes (por redondeos) y sin puntuación. Whisper puede saltarse palabras tras una pausa: volver a transcribir ese tramo y parchar `words.json`.
- **Etiquetas de `dividida`:** que se lean bien al decirlas (`Antes/Después`, `Elige/Sin convertirla`), no «De/A».
- **Portada rechazada dos veces (V15, V16):** Eduardo prefiere cuadros con sonrisa hablando o mirada abierta a cámara; mostrar 3 nuevos con una hoja de ≈24 cuadros revisada por mí.

- **Datos de Whisper a revisar siempre:** género/número que no concuerdan («rutina… lo abandonas») se dejan como suenan y se anotan; imperativo «revise» vs «revisa» se unifica con el trato de «tú» del video; frases con preguntas se puntúan con signos (`ajustes` con «¿Te», «ayuda?»).
- **Cierre de la serie V11 a V17:** los 7 videos son de TDAH adulto, rutinas y bienestar; avisar siempre qué videos se parecen para no publicarlos seguidos y proponer orden de subida si lo piden.

- **Calendario y página (23 oct 2026):** `index.html` + `web/data.json` (los genera `python3 -I scripts/exportar_web.py` desde `calendario.md` y cada `copy.md`; correrlo y commitear `web/` cada vez que cambie una fecha o un copy). Orden de subida aceptado por Eduardo para 11 a 17: **11, 16, 13, 17, 12, 15, 14** (25 a 31 oct); la numeración de carpetas no cambia, solo las fechas. Al terminar un video nuevo: guardar con `guardar.sh`, correr `exportar_web.py`, agregar su fila (descarga + copy IG/FB, TikTok, hashtags y título de YouTube, sacados de su `copy.md`) a `tabla-publicacion.md` y commitear `web/` en el mismo push.

## Videos hechos (23 oct 2026)

- 01 a 05 y 07 entregados antes; 06 «Cambia la pregunta que te haces» (V8 de Drive); 08 «Otra vez sin encontrar tus llaves» (V9); 09 es el 08 con gráficos (misma toma y guion; se publica uno u otro, no ambos); 10 «Un lugar fijo para cada objeto» (V10).
- El V6 de Drive se descartó: era una regrabación del guion del 01.
- 08, 09 y 10 tratan el mismo tema (objetos que se pierden): no publicarlos seguidos.
- 11 «La hiperactividad en adultos se ve diferente» (V11, TDAH en adultos, zoom 1.15 con punch-ins; portada con cuadro de cierre sonriendo, elegido por Karen tras rechazar el primero).
- 12 «Antes de pensar en TDAH, tres preguntas» (V12, mismo tema que el 11; no publicarlos seguidos).
- 13 «3 frases que parecen ciertas sobre el TDAH» (V13, 3 mitos; mismo tema que 11 y 12, no publicarlos seguidos).
- 14 «Esto explica toda mi vida» (V14; toca el mito 3 del 13, no publicarlos seguidos).
- 15 «Qué me pasa, cambia la pregunta» (V15 = fusión de 15.1 y 15.2; no habla de TDAH; parecido al 06, no publicarlos seguidos).
- 16 «Sientes que no avanzas, 3 preguntas» (V16; ubicación nueva con sofá morado, encuadre cercano y sin zooms aprobado por Eduardo; parecido a 12, 14 y 15).
- 17 «Abandonas tu rutina, 3 ideas» (V17; encuadre cercano y sin zooms, mismo estilo de guía numerada que 12, 14 y 16).
- **Todos los pendientes de Drive (V11 a V17) están hechos.** Antes de empezar otro video, listar la carpeta con `pageSize` alto y buscar archivos nuevos.
- Pendientes anteriores: ninguno (preguntar qué número/tema corresponde antes de asignar `NN`). Ninguno «Publicado»; cada `copy.md` trae un «Por confirmar con Karen» sin resolver.
- Antes de la etapa 1 de cada video, comparar la transcripción con los `guion.md` existentes por si es una regrabación.

- **Portadas:** si no le gusta el cuadro, mandar una hoja con 3 opciones (cuadros distintos, mismo gancho) y que elija; mirar a cámara con la boca cerrada sonriendo suele gustarle más.
- **Monitor/espera de render:** no usar `pgrep -f renderizar.sh` dentro de un bucle que mencione ese texto (se encuentra a sí mismo y nunca termina); mirar el log o `ls` del archivo final.

- **Tablas de elementos:** si Karen pide «algo nuevo» o rechaza una tabla, preguntar antes con `AskUserQuestion` (estilo, qué no convenció, protagonista, zooms) y rehacerla. En V12 aprobó: guía práctica, pastillas numeradas 1/2/3, ritmo pausado (≈14 elementos), solo 2 punch-ins y cierre con las 3 preguntas como checklist. Escenas `numero` (sin cifra de datos), `esquema` y `proceso` funcionan bien.
- Si cambia la tabla tras renderizar, se rehace el video completo y se vuelve a pedir el «aprobado».

- **Videos de mitos:** pastilla numerada por mito + escena `dividida` mito/realidad + destacados; cierre con pregunta a la audiencia (`icono: pregunta`). Si Whisper deja una frase incompleta, volver a transcribir el tramo y dejarla como la dijo, anotándola en «Por confirmar».
- **`ajustes` del spec:** la clave es el inicio con 2 decimales (`"60.60"`, no `"60.6"`).

- **Más retención (pedido en V14):** una escena mito/realidad en los primeros 5 a 9 s, pastillas numeradas 1/2/3 como avance, sin huecos de más de 2 s sin elemento en pantalla, destacados cortos y cierre que repite los pasos. Se ofrecen opciones con `AskUserQuestion` o una tabla comparada («cuál es la diferencia») antes de aprobar. «Opción 2» = la segunda de las que se listaron.
- Si dice «Continúa» ante una tabla o texto, se toma como aprobación y se avisa.
- El `renderizar.sh` termina antes que su `ffmpeg` final en el log: esperar al PID de `ffmpeg` y confirmar con `ffprobe`.

## Repo

- Este repo se creó el 17 oct 2026 para sacar los videos del repo del portafolio (pesaban ~290 MB y ese repo es público). La skill `videos-karen` se movió aquí.
- Hecho el 17 oct 2026: se borraron `marketing/videos/` y `videos/` de todo el historial del repo del portafolio (`git filter-repo` + force-push a todas las ramas; el repo bajó de 290 MB a 21 MB). SHA anterior de `main`: `7e7b87a`. Cualquier clon antiguo del portafolio debe volver a clonarse.
- El `hyperframes check` a veces no abre el navegador («Browser session never ran», se agota el tiempo): si pasa, validar con `snapshot` y el render.

## V20 → video 18 (27 oct 2026)

- 18 «¿Y si no era ansiedad?» (V20 de Drive, `20.mp4`, video respuesta a una pregunta sobre el 11; se sube el 27 oct). Encuadre cercano, sin zooms, 5 escenas (27 %). Parecido a 11 a 14: no publicarlo seguido. Fecha del 18 y del 13 coinciden (27 oct): Eduardo decide.
- Eduardo pide al terminar: actualizar la página (`exportar_web.py` + fila en `tabla-publicacion.md`) en el mismo flujo, sin esperar a que lo repita. Cuando avisa «se sube hoy», poner esa fecha en `calendario.md`.
- Portada: el gancho B («¿Y si no era {ansiedad}?», frase de ella) gustó; rechazó los 3 primeros cuadros y eligió el de sonrisa abierta (87.8 s, cierre del video). Los mejores cuadros suelen estar al final, cuando sonríe al despedirse.
- `ficha` con `titulo` largo se desborda: usar `titulo_tam` 86 desde el principio.
- Un master de 1080p sale a ≈66 MB y con la portada ≈87 MB: recomprimir a `-crf 28 -preset medium` (≈25 MB) antes de `guardar.sh`.
- `check` volvió a fallar sin navegador; `snapshot` basta. `encuadre.py` necesitó reinstalar mediapipe/opencv y las libs de apt.

## Versiones v2 sin cara (27 oct 2026, piloto con el 18)

- **Qué es:** por cada video pendiente (09 a 18) se hace una v2 sin la cara de Karen, para prueba A/B: **guion nuevo** (mismo tema, otro gancho, otros ejemplos), 100 % animación y voz clonada de Karen en ElevenLabs. Mientras no esté su voz, la provisional es la de Checa (Fernando Martínez, `dlGxemPxFMTY7iXagmOj`, velocidad 1.0), solo para pruebas.
- **Estilo elegido:** «propuesta 3, dibujo a dos tintas»: rellenos planos lavanda, rosa y arena con contorno ciruela profundo, trazo que vibra 12 veces por segundo (feTurbulence + feDisplacementMap), entradas con rebote elástico y palabras clave como calcomanía (arena, inclinada −2.5°, sombra lavanda). Textos fuera del filtro para que se lean limpios.
- **Personaje:** Open Peeps de DiceBear (CC0, sin atribución), `seed: 'Mar'`, `head: long`, piel arena, ropa lavanda, trazo ciruela. **Solo aparece donde suma** (gancho, momentos emocionales, cierre); el resto son gráficos. Cambia de cara en cada giro del guion (Preocupada → Tranquila). Sin manos: los gestos se hacen con movimiento.
- **No dibujar personajes a mano en SVG:** salieron feos tres veces. Usar una librería ilustrada y recolorear. Trampas: cada avatar necesita ids con prefijo (comparten `viewboxMask`) y no recolorear el blanco de dentro de `<mask>`.
- **Render:** HyperFrames (`npx hyperframes@0.8.163 render`), el audio se pega después con ffmpeg. Propuestas de estilo en clips de ≤6 s antes de hacer el video completo.
- **Voz clonada de Karen (30 oct 2026):** ElevenLabs `sSQiAF9Uq1K3xnyvFi8w`, ya en `VOZ_KAREN` de `voz.py`. El 19 se regeneró con ella.
- **Personaje (27 oct 2026):** se queda el genérico. Se probó un avatar de Karen en el mismo estilo (cabello a los hombros, sonrisa con dientes y labios rojos); está guardado en `avatar-karen.cjs` pero no se usa por ahora.
- **Audio Tags (30 oct 2026):** a Eduardo le gustó más la voz en Eleven v3 con tags, pero con los silencios recortados (máx. 0.35 s). Pocos tags, solo en giros emocionales. Antes de rehacer todo, prueba corta con comparación.

### ✅ Receta aprobada por Karen (30 oct 2026): así se hacen los videos de ahora en adelante

Karen vio el 19 y le gustó mucho. Las siguientes v2 (09 a 17) y los videos nuevos sin cara se hacen igual, sin volver a proponer estilos ni voces:
1. **Guion nuevo** del tema (≈190 palabras, ≈80 s) → aprobación.
2. **Voz de Karen en Eleven v3** con 4 a 6 Audio Tags solo en giros emocionales (`[pause]`, `[sighs]`, `[curious]`, `[softly]`, `[warmly]`) y silencios recortados: `voz.py guion.txt <trabajo> --modelo v3 --max-silencio 0.35`.
3. **Animación a dos tintas** (HyperFrames) con el personaje genérico solo donde suma, como en `v2-sin-cara/ejemplo-19/`.
4. Portada, copy y guardado con el flujo de siempre (una aprobación por etapa).
Todo el detalle está en `.claude/skills/videos-karen/v2-sin-cara/README.md`.
- **Calendario intercalado (30 oct 2026, Karen):** un día video sin cara (v2), al día siguiente video con Karen, y así. El 19 se sube el sáb 31 oct. Al planear fechas o el orden de las v2, respetar la alternancia (y que dos videos seguidos no repitan tema).
- **Publicados (30 oct 2026):** Karen ya subió todos los videos hasta el 18. Siguen: el 19 (sáb 31 oct, sin cara) y lo nuevo. Los días con Karen necesitan videos que ella grabe; las v2 sin cara salen de los temas 09 al 17.

### ⏳ PENDIENTE: hacer la v2 (sin cara) de TODOS los videos hechos hasta ahora

Pedido de Eduardo el 30 oct 2026. Con la receta aprobada (guion nuevo, voz de Karen en Eleven v3 con tags y silencios recortados, animación a dos tintas; ver `.claude/skills/videos-karen/v2-sin-cara/README.md`).

| Video original | v2 |
|---|---|
| 01 Organiza tus pendientes | pendiente |
| 02 No todo olvido es TDAH | **hecha: es el 25** (plan jue 12 nov 2026) |
| 03 Solo una tarea, no diez | pendiente |
| 04 10 minutos que se vuelven una hora | **hecha: es el 20** (plan lun 2 nov 2026) |
| 05 Planifica tu salida | **hecha: es el 24** (plan mar 10 nov 2026) |
| 06 Cambia la pregunta que te haces | pendiente |
| 07 Reducir todo a flojera no ayuda | **hecha: es el 21** (plan mar 4 nov 2026) |
| 08 Otra vez sin encontrar tus llaves (el 09 es el 08 con gráficos) | pendiente |
| 10 Un lugar fijo para cada objeto | **hecha: es el 22** (plan jue 6 nov 2026) |
| 11 La hiperactividad en adultos se ve diferente | **hecha: es el 23** (plan sáb 8 nov 2026) |
| 12 Antes de pensar en TDAH, tres preguntas | pendiente |
| 13 3 frases que parecen ciertas sobre el TDAH | pendiente |
| 14 Esto explica toda mi vida | pendiente |
| 15 Qué me pasa, cambia la pregunta | pendiente |
| 16 Sientes que no avanzas, 3 preguntas | pendiente |
| 17 Abandonas tu rutina, 3 ideas | pendiente |
| 18 Y si no era ansiedad | **hecha: es el 19** |

- Cada v2 lleva su propio número (desde el 20) y su `guion.md` dice de qué video viene.
- Van en los días **sin cara** del calendario intercalado (un día sin cara, al siguiente con Karen).
- Al terminar cada una: marcar «hecha» aquí con su número.

- **v2 del 04 = video 20 «Solo voy a revisar un mensaje»** (30 oct 2026, hecho, plan lun 2 nov): receta aprobada de principio a fin, una aprobación por etapa. Fuente reutilizable en `v2-sin-cara/ejemplo-20/` (`build.py` con `sc()`, `anim.js`, `avs.json`; caras: awe, tired, hectic, suspicious, calm, smile). Render ≈6 min; `snapshot` con 22 tiempos revisa todo. Con tiempos directos, `warp.json` es identidad `[[0,0],[100,100]]`. Portada hecha en HTML + Playwright (`portada.py` es solo con foto). Tras revisar el snapshot, subir los textos `.q` si tapan el avatar. El `guardar.sh` empuja a `main`: en esta rama se guardó a mano. Siguen las v2 de 01 a 03, 05 a 08 y 10 a 17.
- **Avance v2 (30 oct 2026):** 2 de 17 hechas (19 = v2 del 18; 20 = v2 del 04). Faltan 15: 01, 02, 03, 05, 06, 07, 08, 10, 11, 12, 13, 14, 15, 16, 17. Calendario: 31 oct = 19, 1 nov = Karen, 2 nov = 20, 3 nov = Karen, 4 nov = siguiente v2 (número 21).
- **v2 del 07 = video 21 «Querer y arrancar no son lo mismo»** (30 oct 2026, hecho, plan mar 4 nov). Avance: 3 de 17 hechas (19, 20, 21); faltan 14: 01, 02, 03, 05, 06, 08, 10, 11, 12, 13, 14, 15, 16, 17. Fuente en `v2-sin-cara/ejemplo-21/`.
- **Lecciones del 21 (Eduardo):** (1) **No abrir el guion con `[pause]`**: un video no empieza en silencio. (2) **Sin cuadros vacíos:** en cada escena entran elementos desde el principio (tarjetas atenuadas que se encienden al decirlas, burbujas que se sustituyen); nunca más de ≈1.5 s con solo el título. Revisar con `snapshot` cada ≈3 s, sobre todo justo después del título de cada escena. (3) Revisar signos en portada (salió «=» donde iba «≠»).
- **v2 del 10 = video 22 «Crea tu zona de aterrizaje»** (30 oct 2026, hecho, plan jue 6 nov). Avance: 4 de 17 hechas (19, 20, 21, 22); faltan 13: 01, 02, 03, 05, 06, 08, 11, 12, 13, 14, 15, 16, 17. Fuente en `v2-sin-cara/ejemplo-22/` (trae funciones de dibujo de llaves, celular, cartera, bandeja y audífonos de diadema; Eduardo pidió redibujar los objetos cuando no se reconocían: llaves con aro, celular de pie, audífonos de diadema).
- **Lecciones del 22:** (1) Dibujar objetos cotidianos con formas reconocibles y revisar la portada antes de aprobar. (2) En `build.py` no llamar `H` a una función propia: pisa el alias `html as H` del encabezado (usar `HD`). (3) Los grupos SVG con `pop` dentro de otro `<g transform>` se desplazan: para elementos de contorno usar `fade`. (4) Si el usuario escribe «Aprobado» antes de que se le muestre la etapa, no cuenta: mostrar y volver a pedir.
- **Estado al cierre de sesión (30 oct 2026):** 4 de 17 v2 hechas (19 a 22). Calendario: 31 oct = 19, 1 nov = Karen, 2 nov = 20, 3 nov = Karen, 4 nov = 21, 5 nov = Karen, 6 nov = 22, 7 nov = Karen, 8 nov = siguiente v2 (número 23). Propuestos para el 23 (Eduardo aún no elige): 11 «La hiperactividad en adultos se ve diferente» (recomendado), 02 «No todo olvido es TDAH», 13 «3 frases que parecen ciertas». Pendientes aparte: PR de `ccr-e888ef99-4kw93u` hacia `main` (Eduardo no ha respondido) y repo de Checa (elegir A nocturno, B cómic o C neón antes de tocarlo).
- **Flujo que funcionó con cada v2 (unos 12 pasos):** guion con «cómo se diferencia» y «por confirmar» → aprobación → `voz.py` v3 → mp3 con `SendUserFile` → tabla de elementos → 3 ganchos de portada (con recomendación) → portada en HTML + Playwright (`shot.js`) → `build.py` + `anim.js` desde el ejemplo más reciente → `snapshot` cada ≈2 s (revisar huecos) → render en segundo plano (≈6 min) → mux con la voz + `portada_primer_cuadro.sh` → enviar `final.mp4` → copy y `revisar.sh` → guardar a mano (no `guardar.sh`, empuja a `main`).
- **v2 del 11 = video 23 «Por dentro no paras»** (30 oct 2026, hecho, plan sáb 8 nov, 65.2 s). Avance: 5 de 17 hechas (19 a 23); faltan 12: 01, 02, 03, 05, 06, 08, 12, 13, 14, 15, 16, 17. Fuente en `v2-sin-cara/ejemplo-23/`. Eduardo eligió el 11 de entre 11/02/13. Formato narrativo (reunión → motor interno → chequeo), no lista numerada; tarjetas que se encienden y casillas que se marcan.
- **Lecciones del 23:** (1) Portada rechazada una vez: la primera (avatar con engranaje) no gustó; aprobó «Por fuera: calma / Por dentro» con dos paneles. (2) El mismo avatar usado en dos escenas comparte ids de máscara y desaparece: generar una clave nueva por aparición (`sonrisa2`). (3) Trazos ciruela sobre fondo ciruela no se ven (la lupa): usar arena. (4) Para dibujar con `draw` un trazo concreto, darle clase propia (`.sl`), no `path:last-of-type`. (5) Prolongar el video 0.6 s tras la voz para que el aviso final se vea ≥3 s (`apad` + `-t`).
- **v2 del 05 = video 24 «Planea al revés»** (30 oct 2026, hecho, plan mar 10 nov, 61.9 s). Avance: 6 de 17 hechas (19 a 24); faltan 11: 01, 02, 03, 06, 08, 12, 13, 14, 15, 16, 17. Fuente en `v2-sin-cara/ejemplo-24/`. Eduardo eligió el 05 de entre 05/02/16. Formato: historia (cita a las diez) → tareas invisibles → línea de tiempo al revés con reloj → medir una semana → alarma. Etiqueta de portada «Consejo de bienestar».
- **Lecciones del 24:** (1) Portada rechazada una vez (reloj + línea de tiempo con tres bloques); aprobó reloj grande con flecha antihoraria y avatar cansado. (2) No hacer `replace` sobre `class="m1…"` en elementos con clases generadas (`m10`): rompe la clase y el elemento nunca se anima. (3) El monitor de render con `grep error` se dispara por «0 error(s)» del lint: esperar a la línea `assemble`. (4) Los videos salen de ≈61 a 65 s con 166 a 170 palabras; la voz v3 recorta más de lo esperado.
- **v2 del 02 = video 25 «No todo olvido es TDAH»** (30 oct 2026, hecho, plan jue 12 nov, 72.5 s). Avance: 7 de 17 hechas (19 a 25); faltan 10: 01, 03, 06, 08, 12, 13, 14, 15, 16, 17. Fuente en `v2-sin-cara/ejemplo-25/`. Eduardo eligió el 02 de entre 02/16/06. Formato: escena (cocina) → un olvido, cuatro causas (ramas) → una escena por causa (luna y barras, cabeza con notas, burbujas, torre de tareas) → «qué me pasa» → años y tres lugares → profesional → tres acciones → cierre con pregunta. Etiqueta «Consejo de bienestar».
- **Lecciones del 25:** (1) La voz salió de 71.7 s con 182 palabras (más larga que las ≈65 s previas). (2) Un `span.st` con `stick` (scale) no anima si es inline: darle clase a un `div` contenedor y animar `up` en el div. (3) Avatar `concerned` sale con la boca abierta y asusta: para el gancho usar `solemn` o `suspicious`. (4) Evitar dibujar una estufa con perillas redondas y rectángulo: parece una cara; usar olla encima y ventana de horno. (5) No repetir en pantalla lo que ya dice el subtítulo (se quitó «Sin asustarte»). (6) Luna: usar el path de Feather (`M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z`).
- **Repo de Checa descartado (30 oct 2026, Eduardo):** ya no se elige entre A, B o C; no volver a preguntarlo.

---

## skill-videos-karen-hasta-2026-10-30.md

---
name: videos-karen
description: Editar los videos de la psicóloga Karen Trujillo (9:16, ella hablando a cámara) con la identidad de su marca (ciruela y lavanda, Outfit y Maven Pro, nada que ver con Checa) y entregar video editado, portada con gancho y copy .md guardados en `NN - Nombre/` (repo privado `jeal1498/PWA-KT-Videos`) del repo. Úsala cuando Eduardo o Karen pasen un video nuevo, pidan portada, copy, o continuar con el siguiente video. No usar `videos-checa` para esto.
---

# Videos de Karen Trujillo (Neuropsicóloga Clínica)

Flujo con aprobación por etapa (ver más abajo). Probado con el video 1 (`01 - Organiza tus pendientes/`). Meta: **un video completo en ~40–60 min de trabajo y pocos tokens**. No leer las skills `hyperframes-*` ni `talking-head-recut` salvo que algo falle: ya están resumidas aquí y en los scripts.

## Marca (de `DESIGN.md` y `PRODUCT.md` del repo del portafolio, `jeal1498/Portfolio-Karen-Trujillo`)
- Colores: ciruela `#433860` (principal), ciruela medio `#6B5F8A`, ciruela profundo `#2E2545`, lavanda `#C6BCE2`, rosa `#F9DEE3`, arena `#F5E7D6`, azul grisáceo `#E1E9EA`, éxito `#10b77f`.
- Fuentes: **Outfit** (titulares) y **Maven Pro** (texto). Ya están en `assets/fonts/`.
- Voz: clínica, confiable, cálida. Precisa sin ser fría. **Sin promesas vagas** ni «transformar vidas».
- Evitar: efectos de startup, emojis en pantalla, textos gigantes sin sentido, fotos de stock, gradientes decorativos, música fuerte.
- Público: madres y padres de hijos de 5 a 17 años con dudas de atención, conducta o comunicación, y adultos que sospechan TDAH. Ciudad: Cancún. Web: `psicologakarentrujillo.com.mx` (**confirmada por Eduardo el 16 oct 2026**). WhatsApp de ventas: ver `src/components/Footer.tsx`.
- Es información de ayuda, no diagnóstico: no afirmar que algo «cura» ni diagnosticar por video.
- **Identidad gráfica (17 oct 2026):** la fuente única es `docs/marca/identidad-grafica.md` del repo del portafolio, con `tokens.css`, `tokens.json` y `recursos/*.svg` (trazo de conexión, cuatro puntos, íconos). Color según servicio: lavanda = TDAH infantil, rosa = autismo, arena = TDAH adultos, azul grisáceo = informativo. Plum Ink escribe siempre. Si algo de esta skill contradice esa carpeta, manda la carpeta.

## ⭐ Fuente de los videos (carpeta de Drive)
Todos los videos grabados por Karen se suben a esta carpeta, que es la **fuente oficial**: https://drive.google.com/drive/folders/1VUra8EiQS0sDd22CKZCnpvy4Q5XMyYKV (ID `1VUra8EiQS0sDd22CKZCnpvy4Q5XMyYKV`).
- Al empezar, listarla con `search_files` (`parentId = '1VUra8EiQS0sDd22CKZCnpvy4Q5XMyYKV'`) y comparar con los videos ya hechos en la raíz de este repo y `calendario.md` para saber cuáles faltan.
- Descargar con `curl -L "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"` (el conector limita a 10 MB). Si falla por permisos, pedir que compartan el archivo.
- Usar siempre el original de la carpeta, no el de WhatsApp. Si un video no dice a qué tema o número corresponde, preguntar antes de asignarle `NN`.

## ⭐ Aprender sobre la marcha
Al terminar **cada** video (etapa 6), antes de pasar al siguiente: actualizar `memory.md` (sección «Cómo le gusta editar») y esta skill con lo nuevo (preferencias de Karen/Eduardo, errores, trucos de scripts), y subirlo en el mismo push. Es una regla fija pedida por Eduardo el 23 oct 2026; no hay que esperar a que la repita. Antes de empezar un video, releer esa sección de `memory.md`.

## ⭐ Antes de editar
Al empezar una sesión de videos: **`git pull origin main`** y lee la sección «Estado y pendientes» de abajo. Revisa también `calendario.md` para saber qué número toca.

## ⭐ Dos versiones
La «segunda versión» de un tema es **otro video con un guion diferente que habla del mismo tema**, y se sube en otro momento en la misma cuenta. No es una subcarpeta, ni un recorte del mismo video, ni una v2 para otra cuenta. Lleva su propio número y su propia carpeta, y su `guion.md` dice de qué tema viene («Mismo tema que el 03, otro guion»). No repite el gancho, los ejemplos ni el texto del primero. Como el video lo graba Karen, la segunda versión parte de un video nuevo suyo; si solo se pide «otra versión» de un video ya editado, se pregunta qué guion se quiere antes de empezar.

## ⭐ Versiones v2 sin cara (prueba A/B, desde el 27 oct 2026)
Si piden la v2 de un video «sin su cara»: guion nuevo del mismo tema, animación a dos tintas con personaje ilustrado (solo donde suma) y voz clonada de Karen, renderizado con HyperFrames. **Todo el método, el estilo, los scripts (`voz.py`, `avatares.cjs`) y el ejemplo completo del 19 están en `v2-sin-cara/README.md`**: leerlo antes de empezar. Mismo flujo de una aprobación por etapa.

## ⭐ Carpetas (Marca Personal)
Todo vive en `NN - Nombre del video/` en la raíz de **este repo** (`jeal1498/PWA-KT-Videos`, privado). Checa usa `CHECA` y `PERSONAL`; **aquí no aplica**. **`NN` lo determina el momento en que se va a subir** (01, 02, 03… 09, 10…), no el orden en que se editó; si Karen o Eduardo cambian el orden de subida, se renombra la carpeta y se actualiza `calendario.md` del repo de videos. Cada carpeta lleva `video.mp4`, `portada.png`, `copy.md` y `guion.md` (transcripción corregida + tabla de elementos aprobada). La fecha de subida y el estado «Hecho» / «Publicado» van solo en el calendario.

## ⭐ Git
- El `video.mp4` final se commitea **una sola vez, ya aprobado** (etapa 6). Las versiones de prueba se mandan con `SendUserFile` desde la carpeta de trabajo del scratchpad (fuera del repo) y **no se commitean**; `renders/` está en `.gitignore`. Cada re-render commiteado engorda el repo para siempre.
- Commit y push directo a `main` (así lo pidió Eduardo). GitHub rechaza archivos de más de 100 MB: la versión que se guarda es la ligera (`-crf 26`, ≈30–45 MB).

## Antes de empezar
1. **Pedir el original sin pasar por WhatsApp.** El del chat viene a 386×686 px; el de Drive/galería trae 880×1562. Viene de la carpeta de Drive: ver «Fuente de los videos».
2. Confirmar solo lo necesario: nada, si el estilo ya está elegido (sí lo está: **propuesta B** = subtítulos sobrios + tarjetas por idea + extras de «antes → después» y alarma/ejemplo + cierre «Guarda este video»; portada **estilo gancho 1**).

## ⭐ Flujo con una aprobación por etapa (como en Checa; pedido por Eduardo el 16 oct 2026)
Una etapa a la vez; **no pases a la siguiente sin su «aprobado»** y no adelantes archivos de etapas futuras (copy). El estilo visual de Karen **no cambia**: ciruela y lavanda, Outfit y Maven Pro, subtítulos sobrios, cierre sobrio.
Antes de la etapa 1 solo se hace trabajo de análisis (descargar el video, `preparar.sh`, leer la transcripción); no se compone ni se renderiza nada.
1. **Transcripción y estructura.** En el chat: el texto corregido y de corrido, las palabras dudosas marcadas, y en 3–4 líneas cómo se divide el video (ideas, ejemplos y cierre). Karen/Eduardo aprueban o corrigen el texto.
2. **Tabla de elementos por toma**, en el chat: `Segundo · Frase que dice · Elemento en pantalla` (gancho de los primeros 3 s, etiqueta de tema, lista, destacado, tarjeta «antes → después», alarma/temporizador de ejemplo, **escenas gráficas**, cierre, zooms). Los guiones y las escenas se piensan con `plantillas/guion-pilares.md`; cada escena va con su frase exacta. Se marca con «Ejemplo» todo dato que ella no dijo. Se aprueba antes de componer.
3. **Portada** (orden nuevo, Eduardo 17 oct 2026: va **antes** del video). Se proponen 3 ganchos con su frase exacta (salen de lo que ella dice; sin «siempre» ni «todos») y el estilo 1; se hace el que elijan y se envía para aprobarla. Se saca del `input-video.mp4` que deja `preparar.sh`, así que no necesita el video renderizado. **Zona segura para todas las redes** (se publica en TikTok, Instagram, YouTube Shorts y Facebook): todo el contenido entre y=300 y y=1620, porque la cuadrícula de Instagram recorta a 3:4 (240 px arriba y abajo). `portada.py` ya la respeta.
4. **Video.** Con la tabla y la portada aprobadas: **encuadre de ojos** (`encuadre.py`, ver paso 1b), `componer.py`, `check`, `snapshot`, render y versión ligera. Se envía la **versión de prueba** con `SendUserFile` desde el scratchpad; **no se commitea** (cada re-render engorda el repo para siempre). Con portada y video aprobados, la portada se pone como **primer cuadro** del video con `bash $SK/scripts/portada_primer_cuadro.sh <video_web.mp4> portada.png <video_final.mp4>` (0.2 s, para que las redes la tomen de portada), se envía esa versión y **ese es el video que se guarda** en la etapa 6.
5. **Copy.** `copy.md` completo (título, textos por plataforma, hashtags, subtítulos, «Por confirmar con Karen»), enviado para aprobarlo.
6. **Hecho.** Con el copy aprobado se guarda con `guardar.sh` (video **con la portada incluida**, portada, copy y guion en `NN - Nombre/` , **un solo commit, ya aprobado**) y la fila queda como «Hecho» en `calendario.md` del repo de videos. «Hecho» no es «Publicado»: «Publicado» solo lo marcan Karen o Eduardo al subirlo.
Si piden cambios en una etapa, se rehace solo esa etapa y no se avanza hasta su «aprobado». Si piden varios videos a la vez, cada uno lleva su propia etapa y se pueden preparar en paralelo, pero un render no empieza sin la tabla aprobada.

## Pasos técnicos (con scripts de `scripts/`; `SK=.claude/skills/videos-karen`; se ejecutan dentro de las etapas de arriba)
1. **Preparar** (≈4 min): `bash $SK/scripts/preparar.sh <original.mp4> <trabajo>`
   Re-codifica a 1080×1920 (¡el celular guarda con rotación!), GOP denso, nivela la voz a −16 LUFS y transcribe con Whisper *medium* (`words.json`). Usar la carpeta de trabajo en el scratchpad, no en el repo.
1b. **Encuadre de ojos (regla de los tercios, fijo, sin seguimiento)**, justo después de `preparar.sh` (así la portada y el video usan el mismo encuadre) y antes de `componer.py`: `python3 $SK/scripts/encuadre.py <trabajo>`. Mide la posición de los ojos (MediaPipe, mediana de todo el video) y recorta con zoom fijo 1.15 para que queden sobre la línea del tercio superior y centrados. Guarda el original en `<trabajo>/input-video-orig.mp4` y deja el reencuadrado en `public/input-video.mp4` (lo usan también la portada y el render). **Revisar `<trabajo>/tercios.png`** (cuadrícula amarilla: los ojos sobre la línea horizontal superior). Sin seguimiento de movimiento: Karen casi no se mueve y el zoom/pan variable distrae. Una sola vez por entorno: `pip install mediapipe opencv-python-headless` y `apt-get install -y libegl1 libgles2 libgl1`. Si no detecta la cara, dejar el original. Ya se aplicó a V7; los videos 01 a 05 no lo llevan.
2. **Revisar la transcripción** y anotar palabras dudosas (en el video 1: «honor/horario/hora específica»). Se corrigen con `correcciones` del spec y **se listan en «Por confirmar» del copy**.
3. **Escribir el spec** del video (copiar `ejemplos/video1-spec.json`): nametag, **pastillas** (una por idea numerada), **antes_despues** (ejemplos concretos que ella dice), **alarma** u otra tarjeta de ejemplo (solo si aplica; marcar «Ejemplo» y no inventar cifras reales), **cierre** (acción que ella pide), `zooms` suaves (1.0↔1.04 al cambiar de idea) y `claves` (palabras en lavanda). Los tiempos se anclan a palabras: `["escribe", 22]` = primera «escribe» después de 22 s. Si el video no tiene ejemplos, bastan nametag + pastillas + cierre.
4. **Componer**: `python3 $SK/scripts/componer.py <trabajo> spec.json` → `public/index.html` y `subtitulos.json`. Revisar que los subtítulos queden en frases cortas (2 líneas máx.).
5. **Verificar**: `cd <trabajo> && npx --yes hyperframes@0.8.163 check public` y `snapshot public --at t1,t2,…` (hoja `contact-sheet.jpg`). Mirar: nametag sin tapar manos/cara, tarjetas en la zona del torso (y 1050–1380), subtítulos en y≈1400 (zona segura: nada debajo de y≈1580 ni arriba de 220).
6. **Renderizar**: `bash $SK/scripts/renderizar.sh <trabajo> <video_web.mp4>` (≈5–6 min en software; **no esperar con `until`/grep en segundo plano**: usar `while pgrep -f "hyperframes render"`). Genera el master y una versión ligera ≈33 MB para GitHub.
7. **Portada con gancho** (se hace en la etapa 3, antes de componer y renderizar; el cuadro sale de `input-video.mp4`): `python3 $SK/scripts/portada.py --estilo 1 --video <trabajo>/public/input-video.mp4 --tiempo <s con buena cara> --hook "Frase con {palabra}" --sub "…" --tag "Consejo para TDAH" --salida portada.png`. Escoger un cuadro donde mire a cámara y sonría (probar 3–4 tiempos con ffmpeg). Estilos 2 (`--antes/--despues`) y 3 (`|` = salto de línea) si ella los pide. **Ganchos**: salen de lo que ella dice (el video 1: «Deja de confiar en tu memoria»); proponer 3 y que elija. Prohibido el clickbait que culpa o promete curas.
8. **Copy**: partir de `plantillas/copy.md`. Escribirlo con la skill `copywriting` (sin rayas largas, sin «no es X, es Y», sin listas «sin A, sin B»): título YouTube, texto IG/FB (con la lista de lo que ella dice y su llamada a guardar/compartir), texto corto TikTok, hashtags (#TDAH #neuropsicologia #saludmental #psicologia #Cancun + del tema), tabla de subtítulos (de `subtitulos.json`) y **«Por confirmar con Karen»**.
8b. **Portada como primer cuadro** (etapa 4, con portada y video aprobados): `bash $SK/scripts/portada_primer_cuadro.sh <video_web.mp4> portada.png <video_final.mp4>`.
8c. **Revisar antes de guardar** (etapa 5, con el copy ya escrito): `bash $SK/scripts/revisar.sh <video_final.mp4> portada.png copy.md spec.json`. Comprueba 1080×1920, audio, ≈30 fps, tamaño <100 MB, volumen ≈ −16 LUFS, portada como primer cuadro, «Por confirmar» y frases prohibidas en el copy, y el tope de 40 % de escenas. Imprime una lista corta de cosas que se miran a ojo. Si falla algo, se corrige antes de pedir el «aprobado».
9. **Guardar (etapa 6, solo con el copy aprobado)**: usa `<video_final.mp4>` (con la portada incluida) en lugar de `<video_web.mp4>`; `bash $SK/scripts/guardar.sh NN "Nombre del video" <video_web.mp4> portada.png copy.md "<gancho>" guion.md` desde la raíz del repo → crea la carpeta, agrega la fila al calendario y hace **un solo commit** a `main`. Enviar al chat con `SendUserFile` el video y la portada (ya se enviaron como pruebas en las etapas 3 y 4).

## Elementos del spec (ver `ejemplos/videoN-spec.json`; `video9-spec.json` y `video10-spec.json` son los dos con identidad gráfica completa; `video-escenas-spec.json` muestra todos los tipos de escena)
- `pastillas` (con `n` numeradas o sin `n` como etiqueta de tema), `antes_despues` (con `etiquetas` y `tachar:false` para «Tarea → Primer paso»), `alarma` (también sirve de temporizador: `etiqueta`, `ejemplo:false`), `listas` (chips que aparecen al decir cada palabra), `destacados` (frase clave), `cierre` (`icono:"pregunta"` o bookmark, `chips_anclas`, `titulo_tam`) y `zooms`.
- **Punch-ins (aprobados por Eduardo el 17 oct 2026, desde el 06):** los `zooms` ya no son solo suaves. En cada cambio de bloque (causas, soluciones, matiz clínico, mensaje final) se añade un corte con acercamiento rápido, alternando 1.0 ↔ 1.08 con transición de 0.3 s: `[[6.0,6.3,1.08],[12.0,12.3,1.0],[26.5,26.8,1.08],…]` (ver `ejemplos/video8-spec.json`; el del cierre usa 1.06). Son discretos. **Excepción desde el 17 oct 2026 (pedido de Karen):** la única transición permitida es la línea con nodo que barre la pantalla para entrar y salir de una escena gráfica (ver abajo); fuera de eso, **no usar wipes, deslizamientos ni flashes**. Se aplica a los videos nuevos; los ya guardados no se rehacen.
- **Apertura, aviso y escenas gráficas (17 oct 2026, pedido de Karen; desde el siguiente video, los 01 a 08 no se rehacen):**
  - `gancho`: `{"texto": "¿Tu hijo no pone atención?", "ini": 0.3, "fin": 3.6}`. Placa arriba (y=300) con la pregunta que ella dice; sale de sus palabras. No coincide en tiempo con una pastilla (ambas van arriba).
  - `nametag.cedula`: `"11009616"` agrega la línea «Cédula profesional 11009616» al rótulo.
  - `cierre.aviso`: por defecto `true`; agrega «Este video orienta y no diagnostica.» bajo la web (`"aviso": false` lo quita).
  - `escenas`: lista de escenas a pantalla completa que ilustran una frase del guion; la voz no se corta y los subtítulos quedan encima. Campos comunes: `id`, `tipo`, `servicio` (`infantil`, `autismo`, `adultos`, `informativo`), `ini`, `fin`. Tipos: `ficha` (`titulo`, `texto`, `etiqueta`?, `icono`? = prueba, informe, pregunta, atencion, escuela, familia), `lista` (`titulo`, `items[{texto, en}]`), `dividida` (`mito`, `realidad`, `realidad_en`?), `proceso` (`titulo`, `pasos[{texto, en}]`), `numero` (`numero`, `estrellas`?, `texto`), `esquema` (`centro`, `nodos[{texto, en}]`, máx. 4). `en` ancla cada punto a una palabra, como en `listas`. Ejemplo completo: `ejemplos/video-escenas-spec.json`.
  - **Transición (automática):** una línea con nodo cruza la pantalla de izquierda a derecha en 0.38 s y deja la escena a su paso; al terminar regresa igual. Sin sonido.
  - Reglas: 3 a 5 s por escena, una idea por escena, máximo 12 palabras, las escenas suman como máximo el 40 % del video (`revisar.sh` lo comprueba con el spec), y no coinciden en tiempo con el rótulo, el gancho ni una tarjeta. Cifras solo si son reales (5.0 y 18 reseñas); lo demás, «Ejemplo». Los pasos de `proceso` son los de Karen: confirmarlos. No hay cuenta animada en `numero` (el render por cuadros no ejecuta callbacks); entra con fundido.
  - **Sonido de marca:** hay un borrador (dos notas suaves) en el artifact «Identidad gráfica Karen», sin aprobar. No se agrega a los videos hasta que Eduardo y Karen lo aprueben.
- `ajustes`: `{"16.46": "acercar", "16.72": null}` cambia o quita la palabra que empieza en ese segundo (ojo: dos palabras con el mismo inicio se afectan juntas).
- Las tarjetas deben **entrar justo antes de su primer elemento** (si no, salen vacías) y no solaparse en tiempo: todas ocupan la zona y≈1050–1380.
- Los ganchos de portada salen de lo que ella dice; **no generalizar** («siempre», «todos»). Probar 3–4 cuadros y elegir uno donde sonría a cámara.

## Lecciones y trampas
- **Varios videos a la vez**: la preparación (transcripción) de un video y el render de otro pueden correr en paralelo (nohup en segundo plano); cada render tarda 8–10 min con CPU compartida. Esperar con un bucle acotado (`for i in $(seq 1 30); do pgrep … || break; sleep 15; done`), nunca con `until` sin límite.
- Los videos de la carpeta de Drive se llaman `v2.mp4`…`v5.mp4` (el primero es `2026_10_15_12_46_52 (1)~3.mp4`). Los fondos con textura (pared verde) pesan más: usar `-crf 26` para quedar en ≈30–45 MB.
- **Drive**: el conector solo recibe archivos *dentro* de la llamada (base64), así que **no se puede subir** el video ni la portada a Drive (96 MB). Para **bajar**: el conector limita a 10 MB; un archivo compartido se descarga con `curl -L "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"`. Listar la carpeta con `search_files` y `parentId = '<ID>'`. **No usar `list_recent_files`**: devuelve documentos clínicos de pacientes; no abrirlos ni citarlos nunca.
- Este repo es **privado**: los videos no se ven antes de publicarse. GitHub rechaza archivos >100 MB; por eso la versión web.
- `faster-whisper` falla con `metadata_errors` al abrir el audio: `transcribir.py` ya lo evita decodificando con ffmpeg. Whisper *small* se equivoca más con términos clínicos; usar *medium* con `initial_prompt`.
- La transcripción nunca es definitiva: leer el texto completo antes de componer.
- El lector de HyperFrames no expande `var(--x)` en `font-family`: el CSS ya usa nombres concretos. Elementos animados llevan `class="clip"` y `data-start/duration/track-index`.
- Si la página de instalación o el CSS parecen viejos en el teléfono, es caché (agregar `?v=`). No aplica a estos videos, solo a la web.
- Animar zoom en `#video-wrap`, no en el `<video>`. Sin `Math.random` ni `Date.now`.
- **Probado en los videos 1 a 5:** `preparar.sh`, `componer.py` (con listas, destacados, ajustes de palabras y etiquetas) y `portada.py` funcionan; el render se corrió a mano con `hyperframes@0.8.163 render` (como en `renderizar.sh`). `guardar.sh` se corrió con éxito con el 07 (V7): crea la carpeta, agrega la fila al calendario y hace un solo commit a `main`.

- **Zoom base alto = sin punch-ins**: si `encuadre.py` sube el zoom por encima de ≈1.2 (ella grabó muy abajo en el cuadro, como en el 08), los punch-ins se ven como movimiento excesivo; dejar `"zooms": []`. Con zoom base 1.15 sí se usan (06). Ante la duda, mostrar la prueba y preguntar.
- **Nametag y tarjetas**: el nametag (0.5 a ≈3 s) no debe coincidir con una tarjeta que entre antes de los 3 s; `check` marca `content_overlap`. Acortar el nametag o retrasar la tarjeta.
- **Portadas**: un gancho de más de ≈30 caracteres sale en 4 o 5 líneas y tapa la cara; acortarlo (el 08 pasó de «¿Otra vez has salido tarde por no encontrar tus llaves?» a «¿Otra vez sin encontrar tus llaves?»).
- **Whisper se salta tramos**: si `words.json` tiene un hueco largo entre palabras, volver a transcribir ese tramo (`vad_filter=False`, `condition_on_previous_text=False`, audio como arreglo numpy, no ruta) y parchar `words.json`.
- **`check` sin navegador**: a veces `hyperframes check` devuelve «Browser session never ran» (se agota el tiempo, no es un error de diseño); validar con `snapshot` (≈15 cuadros) y con el render, y avisar a Eduardo.
- **Escenas: lo que no encaja**: `proceso` pide pasos anclados dentro de 5 s; si los pasos están separados ≈15 s, usar pastillas. `dividida` admite `etiqueta_mito` y `etiqueta_realidad` para no decir «Mito» y «Realidad» si no aplica. Las fichas llevan `etiqueta` propia (si no, dicen «Qué mide»).
- **Números dictados**: si Whisper escribe «1.», «2.», «3.», corregirlos con `ajustes` a «Uno.», «Dos.», «Tres.» (si no, salen como oraciones de una palabra). Cuando ordena mal dos palabras seguidas, intercambiarlas con `ajustes`.
- **Encuadre muy cerca**: si ella ocupa casi todo el cuadro (10), sin zooms y portada con gancho corto.
- **Render incompleto**: `renderizar.sh` termina el `hyperframes render` y luego corre `ffmpeg` para la versión web; no mandar el archivo hasta que ese `ffmpeg` acabe (`pgrep -f "renderizar.sh|ffmpeg"`) y `ffprobe` confirme la duración. Un archivo a medias («moov atom not found») no carga en el visor. La duración del spec debe ser la de `input-video.mp4` (ffprobe), no la de la última palabra.
- **Pruebas ligeras**: si el visor del chat no abre el 1080p (≈70–90 MB), enviar una copia 720p `-crf 27` (≈14 MB) solo para revisar; lo que se guarda es el 1080p (`-crf 26`, ≈35 MB; el master a `-crf 22` pesa ≈70–90 MB, recomprimir antes de guardar).
- **Encuadre**: `encuadre.py` necesita `pip install mediapipe opencv-python-headless` y `apt-get update` antes de `apt-get install libegl1 libgles2 libgl1`.
- **Videos repetidos**: antes de la etapa 1, comparar la transcripción con los `guion.md`/`copy.md` existentes (el V6 de Drive resultó ser una regrabación del 01 y se descartó).

- **Portada rechazada**: ofrecer hoja con 3 cuadros (`portada.py --tiempo`) y que elija. **Esperas**: no usar `pgrep -f "renderizar.sh"` en un bucle de Monitor cuyo propio texto contiene ese patrón (nunca termina).

- **`componer.py` y anclas**: las palabras de `en`/`ancla` se escriben sin puntuación (`"olvidar"`, no `"olvidar,"`). **Ficha**: un `titulo` largo con `titulo_tam` 100 roza el borde; usar ≈86.

- **`ajustes`**: la clave es el inicio de la palabra con 2 decimales (`"60.60"`); con `"60.6"` no aplica.

- **Karen visible**: escenas ≤≈30 % y ≥3 s de Karen entre escenas; sin rachas de escenas de más de ≈8 s; listas largas como destacados sobre ella. Auditar el spec con las duraciones finales y correr `revisar.sh` **antes** de enseñar el video (en V15 se pasó al 41 % sin darse cuenta).
- **Fusión de dos tomas**: ver `scripts/fusionar.py` (cortes en pausas, fundidos de 30 ms, tiempos de `words.json` desplazados). Elegir frase por frase, pocos cambios y taparlos con escenas si el fondo cambia. `ajustes` se aplica a los tiempos del video fusionado.
- **`servicio` de escenas**: `adultos`/`infantil`/`autismo` ponen etiqueta de TDAH o servicio; para videos generales usar `informativo`.

- **Anclas**: la palabra de `en`/`chips_anclas`/`url_en` debe empezar después del tiempo dado (usar 0.1 a 0.3 s antes y sin puntuación). Cierre: `url_en` ≈4 s antes del final para que el aviso se vea ≥3 s, y chips de ≤3 palabras.

- **Página de calendario**: después de `guardar.sh`, correr `python3 -I scripts/exportar_web.py` (desde la raíz del repo de videos) y commitear `web/` para que `index.html` muestre el video nuevo con su copy; agregar también su fila a `tabla-publicacion.md` (enlace de descarga + copy de IG/FB, TikTok, hashtags y título de YouTube desde su `copy.md`). Las fechas «(propuesta)» de `calendario.md` las decide Eduardo/Karen; el orden de subida de 11 a 17 es 11, 16, 13, 17, 12, 15, 14.

- **V20 (video 18):** poner `titulo_tam` 86 en toda `ficha`; recomprimir el master+portada con `-crf 28 -preset medium` antes de guardar (de ≈87 a ≈25 MB); al terminar, actualizar la página (`exportar_web.py` y fila en `tabla-publicacion.md`) en el mismo push sin que lo pidan; los mejores cuadros para portada suelen estar al final (sonrisa de despedida).

## Presupuesto de tiempo (referencia, video de 72 s)
Preparar 4 min · spec 10 min · componer+verificar 10 min · render 6 min · portada 5 min · copy 10 min · guardar 2 min.

## Estado y pendientes (23 oct 2026)
- **v2 sin cara:** el 19 es la v2 del 18 y **Karen aprobó su receta el 30 oct 2026** (voz clonada `sSQiAF9Uq1K3xnyvFi8w` en Eleven v3 con Audio Tags y silencios recortados, animación a dos tintas). Es el estándar. **Pendiente (30 oct 2026):** la v2 de **todos** los videos hechos hasta ahora (01 al 17; la del 18 es el 19), con el mismo método (`v2-sin-cara/README.md`). La lista con su avance está al final de `memory.md`.
- **Entregados:** 17 Abandonas tu rutina, 3 ideas (V17; `ejemplos/video17-spec.json`), 16 Sientes que no avanzas, 3 preguntas (V16; `ejemplos/video16-spec.json`, sin zooms por encuadre cercano), 15 Qué me pasa, cambia la pregunta (V15, fusión de 15.1 y 15.2 con `scripts/fusionar.py`; `ejemplos/video15-spec.json`), 14 Esto explica toda mi vida (V14; `ejemplos/video14-spec.json`, versión «más retenedora»), 13 3 frases que parecen ciertas sobre el TDAH (V13; `ejemplos/video13-spec.json`, mitos con `dividida` y `esquema`), 12 Antes de pensar en TDAH, tres preguntas (V12; `ejemplos/video12-spec.json`, guía práctica con `numero`, `esquema` y `proceso`), 11 La hiperactividad en adultos se ve diferente (V11; spec en `ejemplos/video11-spec.json`), 01 a 05 (antes del flujo por etapas), 06 Cambia la pregunta que te haces (V8), 07 Reducir todo a flojera no ayuda (V7), 08 Otra vez sin encontrar tus llaves (V9), 09 el 08 con gráficos (misma toma y guion), 10 Un lugar fijo para cada objeto (V10). Ninguno está «Publicado»; cada `copy.md` trae un «Por confirmar con Karen» sin resolver. El V6 de Drive se descartó (regrabación del 01).
- **Numeración:** 01 a 10 confirmada; no se renombra. Los nuevos siguen según el momento de subida (el siguiente es el 18). Un mismo video con otro tratamiento (como el 09) lleva su propio número y su `guion.md` dice de cuál viene.
- **Origen de los videos:** carpeta de Drive oficial (ver «Fuente de los videos»). No quedan videos pendientes de Drive (V11 a V17 hechos). Al empezar, listar la carpeta y detectar videos nuevos. Al iniciar, listar la carpeta (con `pageSize` alto, hay más de una página) y detectar videos nuevos. No se puede subir nada a Drive desde aquí.
- **Versiones:** una «versión con gráficos» de un video ya hecho parte de su `spec.json`, reutiliza portada y guion, y se guarda en carpeta nueva (el 09). Una segunda versión de un tema es otro video con otro guion (el 10 repite el tema de 08 y 09). No publicar seguidos los que comparten tema.
- **Web del cierre:** `psicologakarentrujillo.com.mx`, confirmada.
- **Orden de etapas (17 oct 2026):** transcripción → tabla → **portada** → video → copy → hecho; la portada se pone como primer cuadro (`portada_primer_cuadro.sh`) y todo va dentro de y=300–1620.
- **Identidad gráfica (desde el 09):** gancho, cédula, aviso de cierre y escenas gráficas en `componer.py` (`ficha` admite `titulo_tam`); guion por pilar en `plantillas/guion-pilares.md`; revisión en `scripts/revisar.sh`. Pendientes: aprobar el sonido de marca y exportar a 1:1 y 16:9 (hoy todo es 9:16).
- **Zooms:** punch-ins solo con zoom base ≈1.15; con zoom alto o ella muy cerca, ninguno (08, 09, 10).
- **Repo de videos:** esta skill vive aquí desde el 17 oct 2026. `guardar.sh` guarda en este mismo repo, actualiza `calendario.md` y hace un solo commit y push a `main`; si la fila queda fuera de orden, corregirla en un commit aparte.

---

## v2-sin-cara-README-hasta-2026-10-30.md

# Videos v2 sin cara (versión B para prueba A/B)

> **✅ Receta aprobada por Karen el 30 oct 2026** con el 19: guion nuevo, voz clonada de Karen en Eleven v3 con Audio Tags y silencios recortados (`--modelo v3 --max-silencio 0.35`), animación a dos tintas y personaje solo donde suma. Es el estándar para las v2 del 09 al 17 y para los videos nuevos sin cara; no volver a proponer estilos ni voces salvo que lo pidan.

> **Voz de Karen:** clonada en ElevenLabs, `sSQiAF9Uq1K3xnyvFi8w` (30 oct 2026). Ya es la que usa `voz.py` por defecto.

Aprobado por Eduardo el 27 oct 2026 con el 19 (v2 del 18). Se repite igual para las v2 del 09 al 17.

**Qué es:** el mismo tema de un video ya hecho, con **guion nuevo** (otro gancho, otros ejemplos, otra estructura), sin la cara de Karen: 100 % animación a dos tintas y voz clonada de Karen. Lleva su propio número y carpeta (`19 - … (v2 sin cara)`), y su `guion.md` dice de qué video viene. No publicarla seguida de su versión A.

## Flujo (las mismas etapas con una aprobación cada una)

1. **Guion nuevo** (etapa 1): escribirlo en el chat (≈190 palabras ≈ 75 s), con «Cómo se diferencia del original» en 4 líneas y «Por confirmar con Karen» (ejemplos que ella no dijo). Respetar las reglas de siempre: orienta, no diagnostica.
2. **Voz:** `python3 -I voz.py guion.txt <trabajo> --modelo v3 --max-silencio 0.35` (aprobado el 30 oct 2026) → `voz.mp3` y `words.json` con tiempos por palabra (ElevenLabs *with-timestamps*; la clave `ELEVENLABS_API_KEY` no tiene permiso de *speech-to-text*). Sale con la voz clonada de Karen (`VOZ_KAREN`); para otra voz, pasar su `voice_id` como tercer argumento.
3. **Tabla de elementos** (etapa 2): `Segundo · Frase · Escena · Personaje`, con los tiempos de `words.json`. Escenas de 3 a 7 s, una idea cada una.
4. **Portada** (etapa 3): 3 ganchos, eligen uno; tipográfica con ilustración (sin cuadro de Karen), zona segura y=300–1620.
5. **Video** (etapa 4): copiar `ejemplo-20/` (el más limpio: sin `warp.json` real, tiempos directos; el 19 sirve de ejemplo de cambio de voz) a la carpeta de trabajo, cambiar escenas en `build.py` y tiempos en `anim.js`, generar las caras con `avatares.cjs` (el 19 usa `avs.json duda:suspicious preocupada:concerned tranquila:calm sonrisa:smile preocupada2:concerned sonrisa2:smile`; una clave por aparición), y:
   ```
   python3 build.py                                  # → public/index.html
   npx --yes hyperframes@0.8.163 snapshot public --at t1,t2,…   # revisar la hoja
   npx --yes hyperframes@0.8.163 render public --fps 30 -o mudo.mp4   # ≈9 min por 75 s; no cortar su salida con | head
   ffmpeg -i mudo.mp4 -i voz.mp3 -t <dur> -c:v copy -c:a aac -b:a 160k -movflags +faststart master.mp4
   bash ../scripts/portada_primer_cuadro.sh master.mp4 portada.png final.mp4   # ≈17 MB
   ```
   `public/` lleva `gsap.min.js` y `fonts/` (de `assets/`). Prueba en 720p con `SendUserFile`.
6. **Copy** (etapa 5) con la plantilla de siempre; en «Relación»: «Versión B del NN para prueba A/B». En «Por confirmar»: que Karen apruebe su voz clonada, el guion del editor y el personaje ilustrado.
7. **Hecho** (etapa 6): carpeta, calendario («por definir»), `tabla-publicacion.md` y `exportar_web.py`, en un solo commit.
8. **Cambiar la voz de un video ya armado** (así se pasó el 19 de Fernando a Karen): regenerar con `voz.py`, crear `warp.json` con pares `[inicio_viejo, inicio_nuevo]` de cada palabra (mismo guion = mismas palabras) y volver a correr `build.py`. `anim.js` envuelve `tl` para trasladar cada posición con esa tabla (`tl0` es el timeline real: subtítulos, cámara y vibración van directo en `tl0`). Revisar con `snapshot`, renderizar y reemplazar `video.mp4` (un commit). `ejemplo-19/` ya trae esto.

## Voz con Audio Tags (Eleven v3, aprobado el 30 oct 2026)

- **Pocos tags y solo en giros emocionales**, 5 en el 19: `[pause]` para la intriga del gancho, `[sighs]` en la frase de empatía, `[curious]` en el giro a la pregunta, `[softly]` en la frase más sensible y `[warmly]` en la invitación final.
- **Nunca** en la explicación clínica, las pistas, «no es un diagnóstico» ni el aviso. Sin `[laughs]` ni `[excited]`: chocan con la voz clínica y cálida.
- **v3 deja silencios de hasta 1.8 s** (sobre todo con `[pause]`): `--max-silencio 0.35` los acorta en el audio y corrige los tiempos por palabra. A Eduardo le gustó así.
- v3 sí devuelve tiempos por palabra; `voz.py` quita los `[tags]` de `words.json`. Cada toma de v3 sale distinta: si una gusta, guardarla.
- Antes de rehacer un video completo, mandar una **prueba corta** (un párrafo) con la versión actual al lado.

## Estilo «dos tintas» (propuesta 3, elegida por Karen y Eduardo)

- **Gráficos:** rellenos planos lavanda `#C6BCE2`, rosa `#F9DEE3` y arena `#F5E7D6` con contorno ciruela profundo `#2E2545` de 6 a 8 px; check en verde `#10b77f`. Fondo ciruela con resplandor radial, viñeta y garabatos (destellos y ondas) que se mecen.
- **Trazo que vibra:** filtro `#rough` (`feTurbulence` + `feDisplacementMap` escala 6) con la semilla cambiando 12 veces por segundo. Los textos van **fuera** del filtro.
- **Movimiento:** entradas con `elastic.out(1,0.55)`, ramas y líneas que se dibujan, la nube se revienta en burbujas. Palabras clave como **calcomanía**: arena, inclinada −2.5°, sombra lavanda `7px 8px`.
- **Transición:** la línea con nodo de la marca, hecha a mano, entre escenas.
- **Personaje:** Open Peeps de DiceBear (CC0, sin atribución), `seed: 'Mar'`, `head: long`. **Solo donde suma:** gancho, momentos emocionales y cierre (4 de 13 escenas en el 19). Cambia de cara en cada giro del guion (cruce de 0.25 s entre dos avatares). Sin manos: gestos con movimiento (asentir, negar, inclinar, temblar, respirar, rebote).
- **Personaje elegido (27 oct 2026):** el genérico (`seed: 'Mar'`). Hay un avatar de Karen en el mismo estilo (`avatar-karen.cjs`: lentes rosas, labios rojos, puntas caramelo, blusa floreada), pero por ahora **no se usa**.
- **Caras útiles:** problema → `concerned`, `concernedFear`, `fear`, `hectic`, `tired`; duda → `suspicious`, `solemn`, `blank`, `serious`; «¡ah!» → `awe`, `driven`; solución → `calm`, `smile`, `smileBig`, `eyesClosed`; explicar → `explaining`.

## Trampas que ya costaron tiempo

- **No dibujar personajes a mano en SVG**: salieron feos tres veces. Librería ilustrada y recolorear.
- En HTML, un atributo sin comillas pegado a `/>` (`opacity=.55/>`) deja el elemento abierto y se traga todo lo que sigue: **siempre comillas**.
- Dos elementos con el mismo `id` en la página (por ejemplo la línea de transición y una rama) se pisan las animaciones.
- En GSAP, `fromTo` muestra su estado inicial desde el cuadro 0 (`immediateRender`): para algo que aparece después, `immediateRender:false`.
- `page.evaluate(()=>tl.seek(t))` sin llaves intenta serializar el timeline y se cuelga; con HyperFrames no hace falta.

---

## 26-veinte-pendientes-v2-del-03.txt

Abres tu lista de pendientes y son veinte. [sighs] Cierras la lista y revisas el celular. [curious] ¿Te suena? Cuando todo parece urgente, el cerebro no sabe por dónde entrar, y no hacer nada se siente más fácil que elegir.

Prueba esto. Primero, escoge una sola tarea: la que más pesaría mañana si hoy no la haces. Segundo, busca su primer gesto, el movimiento más pequeño que la pone en marcha. Pagar el recibo de la luz es abrir la aplicación. Llamar al dentista es buscar el número. Ordenar el escritorio es guardar tres cosas. Tercero, hazlo ahora, con lo que tienes a la mano.

[softly] Si después de ese primer gesto quieres seguir, sigue. Si necesitas parar, también vale. Solo observa qué fue lo que te costó.

Esto no resuelve por sí solo una dificultad de atención, pero puede ser una forma distinta de empezar. Si llevas años sintiendo que no logras arrancar, y eso afecta tu trabajo o tu casa, consúltalo con un profesional.

[warmly] Cuéntame: ¿cuál es el primer gesto de tu tarea de hoy? Este video orienta y no diagnostica.

---

## 27-hablate-como-a-un-amigo-v2-del-06.txt

Es domingo en la noche y ese correo lleva tres días sin respuesta. Y una voz dentro de ti pregunta: [sighs] ¿por qué lo dejas todo para el último minuto? Esa pregunta no te lleva a ningún lado. Suma culpa y no te da información.

[curious] Imagina que un amigo te cuenta lo mismo. No le dirías «eres un desastre». Le preguntarías con calma. Haz lo mismo contigo y cambia esa pregunta por tres más útiles.

Una: ¿qué parte de esto me estorba? Quizá no sé cómo empezar, o me faltan datos. Dos: ¿qué lo haría un poco más fácil? Apagar notificaciones, dividirlo, pedir ayuda. Tres: ¿qué necesito ahora, descansar o empezar con algo pequeño?

[softly] No hay una respuesta correcta. La pregunta es una puerta para observar lo que pasa.

Si estas dificultades llevan años y aparecen en varias áreas de tu vida, consultarlo con un profesional puede darte más claridad. Esto no sustituye una evaluación.

[warmly] Hablarte como le hablarías a alguien que quieres no es ser blando, es ser útil. ¿Qué pregunta te vas a hacer hoy? Este video orienta y no diagnostica.

---

## 28-tres-frases-v2-del-13.txt

Tres frases sobre el TDAH que escuchas seguido y que merecen una segunda mirada. [curious] La segunda es la que más confunde.

Una: «Me va bien en el trabajo, así que no puedo tener TDAH». Un buen desempeño no descarta nada. Algunas personas compensan con mucho esfuerzo extra, listas y alarmas, y se agotan sin que nadie lo note.

[sighs] Dos: «Es falta de disciplina». El TDAH es una condición del neurodesarrollo, no una cuestión de carácter ni de ganas. Decirle flojo a alguien no le enseña a organizarse.

Tres: «Ahora todos tienen TDAH, es moda». Que se hable más del tema ayuda a que más personas pidan orientación, pero identificarte con un video tampoco es un diagnóstico. [softly] Lo importante es tu historia: desde cuándo, en qué lugares y cuánto afecta tu vida.

Si te preguntas cuál de estas frases has creído, observa sin juzgarte. Una evaluación con un profesional puede darte respuestas que un video no puede.

[warmly] Cuéntame: ¿cuál de estas frases ya habías escuchado? Este video orienta y no diagnostica.

---

## 29-piloto-automatico-v2-del-08.txt

Sales con prisa, abres la puerta y las llaves no están. Las tenías hace un minuto en la mano. [curious] ¿Dónde las dejaste?

Muchas veces las cosas no se pierden: se dejan en piloto automático. Mientras sueltas las llaves, tu cabeza ya va en el siguiente pendiente, y ese momento nunca queda registrado.

Prueba tres ideas. Primera: antes de buscar por toda la casa, [sighs] detente diez segundos y haz el camino al revés: ¿dónde estabas la última vez que las usaste? Segunda: cuando sueltes algo importante, dilo en voz alta: «las llaves van aquí». Suena raro, pero le da un punto de apoyo a tu atención. Tercera: elige un solo lugar para esos objetos y hazlo parte de llegar a casa, igual que quitarte los zapatos.

Sin un lugar fijo, el hábito no tiene dónde apoyarse. Y si pasan semanas, sigues perdiendo cosas a diario y eso afecta tu trabajo o tu casa, [softly] vale la pena platicarlo con un profesional. Puede haber muchas explicaciones: cansancio, estrés o dificultades de atención.

[warmly] Cuéntame: ¿qué objeto se te pierde más? Este video orienta y no diagnostica.

---

## 30-llega-con-tu-historia-v2-del-14.txt

Son las dos de la mañana y sigues viendo videos sobre TDAH. Cada uno describe un poco de ti. [curious] ¿Y ahora qué?

Un video puede darte una pista, pero no una respuesta. Lo que sí puedes hacer es llegar a una evaluación con tu historia ordenada.

Anota tres cosas. Una: ejemplos concretos con fecha. No «me distraigo mucho», sino «la semana pasada perdí dos veces el mismo documento». Dos: tu historia. ¿Qué decían tus boletas o tus maestros? Si puedes, pregúntale a alguien de tu familia. Tres: lo que hoy te cuesta, en qué lugares aparece y cuánto afecta tu trabajo, tu casa o tus relaciones.

[sighs] Sentir que un video te describe puede dar alivio, y eso importa. Pero ordenar la historia es lo que permite separar el TDAH de otras explicaciones, como el sueño, el estrés o la ansiedad. [softly] Tus experiencias merecen ser escuchadas, aunque todavía no tengas una respuesta.

Esto es material para conversar con un profesional capacitado en evaluación de adultos.

[warmly] Guarda este video y dime: ¿cuál de las tres te costaría más reunir? Este video orienta y no diagnostica.

---

## 31-rutina-para-tu-peor-dia-v2-del-17.txt

Empiezas una rutina nueva con toda la motivación. Al tercer día ya no la haces, y piensas: [sighs] otra vez fallé.

Quizá no falló tu voluntad. Quizá diseñaste la rutina para tu mejor día, y los días reales no son así.

Tres ideas. Una: diséñala para tu peor día. Pregúntate qué versión podrías hacer con cansancio y prisa. Si tu meta es ejercitarte media hora, esa versión puede ser cinco minutos de estiramiento. Dos: pégala a algo que ya haces. Después del café, abres tu agenda. Después de lavarte los dientes, dejas lista tu ropa. Así no dependes de acordarte. Tres: no falles dos veces. Si un día se te pasa, no pasa nada; lo que cuenta es que al siguiente hagas aunque sea la versión mínima.

[curious] Y cada semana pregúntate: ¿esto me ayuda o lo estoy complicando? Una rutina que no funciona es información para ajustarla.

[softly] Si por más que lo intentas te cuesta sostener casi todo, y eso afecta tu vida, consúltalo con un profesional.

[warmly] Cuéntame: ¿cuál sería tu versión del peor día? Este video orienta y no diagnostica.

---

## 32-antes-de-ponerle-nombre-v2-del-12.txt

Estás en la sala de espera, en el cine o en la cena familiar, y tu cuerpo no logra quedarse quieto. [curious] ¿Será TDAH? Antes de ponerle nombre, hazte tres preguntas.

Primera: ¿cuánto dura? Inquietud después de tres cafés, o en una semana de mucha presión, cuenta una historia distinta a la que lleva años. Segunda: ¿dónde aparece? ¿Solo en el trabajo, solo en casa, o en casi todos lados? Si solo aparece en un lugar, conviene mirar qué pasa ahí. Tercera: ¿desde cuándo? En una evaluación importa mucho cómo era tu infancia y cuánto afecta hoy tus actividades.

[sighs] Mucha gente vive años con esa inquietud sin saber que podía preguntar.

Para ordenar la información, durante una semana anota en tu celular cuándo ocurrió, dónde estabas, cómo dormiste y si interfirió con algo importante. No es una prueba. Es material ordenado para quien te escuche.

[softly] No necesitas una etiqueta para empezar a observarte con curiosidad. Si es persistente y afecta tu vida, busca orientación profesional.

[warmly] Cuéntame: ¿en qué lugar notas más tu inquietud? Este video orienta y no diagnostica.

---

## 33-vacia-tu-cabeza-v2-del-01.txt

Tienes pendientes en tres libretas, en el celular y en un post-it pegado a la pantalla. Y aun así, algo se te olvida. [curious] ¿Cuál es el problema?

Cuando los pendientes viven en muchos lugares, tu cabeza tiene que cuidarlos todos. Eso cansa.

Prueba un vaciado en tres pasos. Uno: escribe todo lo que traes en la cabeza en una sola lista, sin ordenarlo. Con diez minutos basta, y se siente como soltar una mochila. Dos: ponle a cada cosa una acción concreta. En vez de «trámites», escribe «buscar mis documentos para el trámite». Tres: sepáralos en hoy, esta semana y más adelante. Hoy no debería pasar de tres cosas.

Cada noche, dedica dos minutos a mirar la lista y mover lo que no se hizo.

[sighs] Si tu sistema se rompe en una semana, no significa que no sirvas para organizarte: quizá es demasiado complicado. Hazlo más simple. Estas ideas ayudan a muchas personas, tengan o no TDAH.

[softly] Si llevas años con estas dificultades y afectan tu vida, consúltalo con un profesional. [warmly] Cuéntame: ¿dónde guardas hoy tus pendientes? Este video orienta y no diagnostica.

---

## 34-que-me-pasa-v2-del-15.txt

Es martes por la tarde, miras tu lista y no te mueves. Y esa voz que conoces pregunta: [sighs] ¿qué me pasa?

Esa pregunta suena a que algo está descompuesto. Pero cuando se prende una luz en el tablero de tu coche, no preguntas qué defecto tiene el coche. Lo revisas.

[curious] Haz lo mismo contigo, con tres revisiones. Una: combustible. ¿Dormí, comí y tomé agua? Sin recursos, el cuerpo rinde distinto. Dos: carga. ¿Cuánto llevo encima hoy, entre trabajo, casa y preocupaciones? A veces el problema no es la tarea, es la mochila completa. Tres: ruta. ¿Sé cuál es el primer paso, o solo veo una tarea enorme? Si no hay ruta, escríbela en una línea.

[softly] Tal vez descubras que no te pasa nada raro: hoy te faltaba gasolina.

Si estas dificultades llevan años, aparecen en varios lugares y afectan tu vida, consúltalo con un profesional. Esto no sustituye una evaluación.

[warmly] La próxima vez que te oigas decir «¿qué me pasa?», revisa una de las tres. ¿Cuál se te acaba primero: combustible, carga o ruta? Este video orienta y no diagnostica.

---

## 35-sientes-que-no-avanzas-v2-del-16.txt

Es sábado, revisas tu lista y se ve igual que hace dos semanas. [sighs] Sientes que corres y no avanzas.

Tal vez sí avanzas, pero tu lista no lo registra. Hazte tres preguntas, mirando el tiempo.

Uno: ¿dónde estaba hace un mes? Compárate contigo, no con alguien más. Quizá hoy ya hiciste esa llamada que evitabas. Dos: ¿qué hice que no estaba en mi lista? Resolver un imprevisto, acompañar una tarea, dormir mejor. [softly] Eso también es trabajo, aunque nadie lo tache. Tres: [curious] ¿qué una sola cosa quiero mover esta semana, y en qué momento exacto? Por ejemplo, el miércoles a las siete, abrir el documento.

Si sentir que no avanzas viene con tristeza persistente o pérdida de interés durante semanas, consúltalo con un profesional. Esto no sustituye una evaluación.

Escribe hoy tu respuesta a la pregunta dos. [warmly] Avanzar también es lo que no se ve en la lista. ¿Qué hiciste esta semana que no estaba en la tuya? Este video orienta y no diagnostica.

## Parte detallado hasta el 29 nov 2026 (archivado al compactar `parte.md`)

- nov1 a nov4 de Drive son los videos 36 (Instrucciones de una en una), 37 (Camuflaje en mujeres adultas), 38 (Qué esperar de la evaluación de tu hijo) y 39 (Dormir tarde por tiempo para ti).
- Video 36 aprobado con el estilo nuevo para videos con cara: subtítulos palabra por palabra con rebote, gráficos arriba y Karen abajo, animación por bloques (máx. 4 palabras, analogías literales), sin silencios y con color grading natural. Quedó en el skill `videos-karen` (`references/con-cara.md`).
- Color grading correctivo y sutil (blancos neutros, piel natural, fondo un poco menos saturado); sin viñeta, afilado ni saturación general.
- Skill `videos-karen` actualizada con lo aprendido: `recortar.py` (silencios), `color.sh` + `assets/karen.cube` (grading), `grade.py`, `scopes.py` y el ejemplo `ejemplos/video36-bloques.py`. Probada con el 37. Ya está en `main` (12 nov).
- 36 (jue 12 nov) y 37 (sáb 14 nov) guardados en el repo y en el calendario; Karen los sube en esas fechas. «Publicado» lo marcan ellos. El 37 se rehízo con el estilo nuevo y Karen lo aprobó.
- Copy único para Instagram, Facebook, TikTok y descripción de YouTube (mismo texto largo); solo cambia el título de YouTube (≤60 caracteres). Cada `copy.md` lleva SEO, GEO y AEO.
- 38 (lun 16 nov) y 39 (mié 18 nov) hechos con el estilo del 36, aprobados por Karen y guardados en `main` con calendario, tabla y página. Los videos 36 a 39 están hechos; solo falta el 40.
- Karen confirmó los «Por confirmar» de los copys 36, 37, 38 y 39 (el 39, el 13 nov).
- Con cara, el rótulo con cédula se sube a y≈620 (`.nametag{top:620px!important}` en el bloque custom) para no tapar los ojos.
- 41 Cobran la terapia si no voy (vie 4 dic): video 100 % gráfico y sin voz, aprobado el 15 nov y guardado en la rama de la sesión `ccr-5d2398ee-dcl86a` (falta pasarlo a `main`). Zona segura de TikTok (x 60 a 960, y 250 a 1440), centrado, loop (termina en la portada) y textos corregidos por Karen («terapia psicológica»). Recetas en `references/estilo-v2.md` y `loop.sh`.
- Hooks virales (voz en off de ElevenLabs, Karen sin cara): guiones de `docs/hooks-virales/fuentes/` reescritos a tercera persona (001–028 y los de contenido nuevo 029–040); los diálogos de ejemplo entre comillas se dejaron igual.
- Hooks virales: se borraron las 9 carpetas viejas (solo encabezado) del 029 al 037; quedan 40 carpetas, una por número, con el guion completo.
- Voces de los hooks virales 001 a 030 aprobadas y guardadas en cada carpeta (`voz.mp3` + `words.json`): voz clonada de Karen en Eleven v3, CTA hablado al final, velocidad 1.10x (ffmpeg `atempo`, no gasta créditos). Plan ElevenLabs: Starter.
- ElevenLabs: la clave `ELEVENLABS_API_KEY` ya tiene permisos de lectura de voces y cuenta; plan Starter (39,781 créditos). La receta de los hooks virales es guion con CTA hablado, Eleven v3 y velocidad 1.10x (`atempo`); el guion 001 quedó recortado a 60 s.
- Hooks virales: gráficos del 001 aprobados (v4, 27 nov) y guardados en `graficos/`: pantalla completa sin Karen, 30 fps, sincronizados con la voz. La instrucción de Eduardo (acciones por bloque, ≤4 palabras, analogías literales, escala, persistencia, zonas seguras, escenas modulares) quedó en `references/hooks-virales.md` y `PLANTILLA-DISTRIBUCION.md` pasó a pantalla completa.
- Hooks virales: portada del 001 aprobada (estilo de los gráficos v4: «Es inteligente, pero no pone atención», bombilla y engranajes Comprender ≠ Atención); guardados `portada.png`, `graficos/portada.html` y `video.mp4` con la portada como primer cuadro y en bucle (el aviso final se funde 0.5 s en la portada; 60.8 s). Aprobado como receta para los siguientes: `final-hook.sh` (bucle + portada) y `plantilla-hooks/portada.html` en el skill.
- Hooks virales: 002 aprobado y guardado (gráficos, portada «¿Desobediente… o necesita otro apoyo?», `video.mp4` en bucle con portada como primer cuadro, 58 s).
- Hooks virales: 003 aprobado y guardado (portada «3 señales que se confunden con mala conducta», 69.6 s, bucle). Regla nueva de Eduardo: cada video con elementos gráficos nuevos (lista de usados en `references/hooks-virales.md`).
- Hooks virales: 004 aprobado y guardado con elementos nuevos (portada «¿3 horas jugando y 20 min de tarea no?», 65.6 s, bucle).
- Hooks virales: 005 aprobado y guardado con elementos nuevos (portada «¿La tarea termina en llanto?», 64.2 s, bucle).
- Hooks virales: 006 aprobado y guardado con elementos nuevos (portada «¿Se lo repites 20 veces?», 64.7 s, bucle; la mochila se cambió por caja de juguetes y escritorio porque ya se usó en el 003).
- Hooks virales: 007 aprobado y guardado con elementos nuevos (portada «¿Lo sabe en casa y se bloquea?», 64.6 s, bucle).
- Hooks virales: 008 v2 aprobado y guardado como el 008 (reemplaza a la v1, ilustrada) con el estilo de los videos de referencia (portada «¿Media hora y ni una palabra?», 60.6 s, bucle). Desde ahora es la receta para los siguientes: plantilla en `plantilla-hooks/`, la ilustrada anterior en `plantilla-hooks-v1/`, referencias en `docs/hooks-virales/_referencias/`.
- Hooks virales: 009 aprobado y guardado con la receta nueva (portada «¿Dos niños con autismo tan distintos?», 71.6 s, bucle).
- Hooks virales: 010 aprobado y guardado (portada «¿Tu hijo juega diferente a los demás niños?», 65.8 s, bucle) con la regla nueva de Eduardo: textos ≥40 px (se ve en celular, adultos con lentes).
- Hooks virales: 008, 009 y 010 rehechos con textos ≥40 px (portadas y videos en bucle regenerados el 28 nov, pedido de Eduardo); 001–007 siguen ilustrados y sin cambio.
- Hooks virales: 011 aprobado y guardado (portada «Tres características que pasan desapercibidas», 70.8 s). Del 008 al 011 llevan la leyenda fija «Neuropsicóloga Karen Trujillo» y el cierre con nombre, «Neuropsicóloga · Cancún», cédula y web (sin avatar); así se hacen los siguientes.
- Hooks virales: 012 aprobado y guardado (portada «¿Es timidez o algo más?», 66 s, bucle, con leyenda y cierre con datos de Karen).
- Hooks virales: 013 aprobado y guardado (portada «Tu hijo no tiene que ser igual a los demás», 65 s, bucle).
- Hooks virales: 014 aprobado y guardado (portada «¿Cambió la rutina y tuvo esa reacción?», 68.6 s, bucle).
- Repo simplificado (28 nov 2026): raíz con 3 carpetas de mes, `docs/`, `index.html`, `data.json`, `calendario.md`, `parte.md`, `CLAUDE.md` y `README.md`; fuentes de hooks en `docs/hooks-virales/fuentes/NNN/`; sin `web/`, `scripts/`, `tabla-publicacion.md` ni `memory.md` (preferencias en `CLAUDE.md`).
- Carpetas reorganizadas por mes de subida y numeradas desde 01 en cada mes (el # del calendario es el ID fijo) (`10-26 Octubre/`, `11-26 Noviembre/`, `12-26 Diciembre/`), con los hooks 001–030 dentro; los hooks 031–040 siguen en `hooks virales/` hasta tener fecha.
- Copys de los hooks 001–030 escritos (SEO, GEO, AEO, hashtags generales); falta que Karen los revise.
- Calendario: desde el 29 nov, máx. 2 videos al día; hooks 001–030 hasta el 14 dic en el orden de `calendario.md` (sección «Orden de publicación de los hooks virales») (temas alternados). 031–040 entran con su video. Videos 20–33 y 36–40 siguen con fechas vencidas: por decidir.
- Hooks virales: 021 a 030 aprobados y guardados (≈62–72 s, bucle; en 022, 023 y 025 se corrigieron los tiempos por palabra de `words.json`; en 026–030 coincidían).
- Hooks virales: 015 a 020 aprobados y guardados (portadas «¿Te mira a los ojos? Eso no descarta», «Evita, repite o prefiere estar solo», «Tienes 30 años y apenas lo descubres», «Quieres empezar. No consigues», «Cinco horas en lo que amas», «Dos semanas para entregar»; ≈64–70 s, bucle).
- Hooks virales (28 nov, Eduardo): regla para todos los hooks nuevos: leyenda fija «Neuropsicóloga Karen Trujillo» durante el video y cierre de texto (sin avatar) con «Karen Trujillo», «Neuropsicóloga · Cancún» (sin «clínica»), cédula 11009616 y web; el video dura 2.1 s más que la voz para que el cierre se lea. Quedó en `references/hooks-virales.md` y en la plantilla `plantilla-hooks/`. Del 008 al 014 ya la llevan.
- Todo cambio a `parte.md` se guarda directo en `main` (Karen).
- Editor IA (29 nov 2026): carpeta `editor-ia/` con `referencias/con-cara/`, `referencias/sin-cara/` (ref-1 y ref-2 movidas ahí) y `brutos/` (fuera de Git), adaptada del video de referencia. Antes de producir se lee la referencia del tipo y se dice qué se toma.

## Pendientes por lote (archivado al unificar `docs/pendientes.md` en `parte.md`)
Actualizar al guardar cada lote. Fechas en `calendario.md` (`calendario.py fechas` propone las siguientes).

## Lote 1 (hecho; aprobado por Karen el 30 oct 2026)
26 Veinte pendientes (v2 del 03, sáb 14 nov), 27 Háblate como a un amigo (v2 del 06, lun 16 nov) y 28 Tres frases sobre el TDAH (v2 del 13, mié 18 nov). Guardados en `main`-rama de la sesión; falta que Karen o Eduardo los marquen «Publicado» al subirlos. Cada `copy.md` conserva su «Por confirmar» (ejemplos del 26, escena del correo del 27, mito de «es moda» del 28).

## Lote 2 (hecho; aprobado por Karen el 30 oct 2026)
29 En piloto automático (v2 del 08, vie 20 nov), 30 Llega con tu historia (v2 del 14, dom 22), 31 Rutina para tu peor día (v2 del 17, mar 24), 32 ¿Te cuesta estar quieto? (v2 del 12, jue 26) y 33 Vacía tu cabeza (v2 del 01, sáb 28 nov). Falta que Karen o Eduardo los marquen «Publicado». Cada `copy.md` conserva su «Por confirmar».

## Lote 3 (hecho; aprobado por Karen el 31 oct 2026)
34 Qué me pasa (v2 del 15, dom 29 nov) y 35 Sientes que no avanzas (v2 del 16, jue 3 dic). Sin cara, últimas v2 del plan. Falta que Karen o Eduardo los marquen «Publicado». Cada `copy.md` conserva su «Por confirmar». Guiones en `docs/lote-3/`.

## Lote 4 (guiones aprobados por Karen el 30 oct 2026; falta que ella grabe)
36 Instrucciones de una en una (sáb 31 oct), 37 Camuflaje en mujeres adultas (lun 2 nov), 38 Qué esperar de la evaluación de tu hijo (mié 4), 39 Dormir tarde por tiempo para ti (vie 6) y 40 Cambios de rutina (dom 8 nov). Todos con Karen; cada `guion.md` conserva su «Por confirmar». Se escribieron como 34 a 38 y se renumeraron el 31 oct 2026 porque los números del lote sin cara (34 y 35) tienen prioridad.

## Siguiente
- **Siguiente número:** 41.
- **Días sin cara:** el 19 salió el vie 30 oct (Karen lo subió un día antes); del 20 al 33 se recorrieron un día antes (30 oct). Ocupados hasta el jue 3 dic (34 y 35); el mar 1 dic quedó libre entre los dos. Siguiente libre: vie 4 dic. `calendario.py fechas` aún usa la alternancia vieja (sin cara en días pares desde el 31 oct): no fiarse de su columna «sin cara / con Karen».
- **Días con Karen:** 31 oct a 8 nov cubiertos (36 a 40); siguientes libres: mar 10 nov en adelante, según la alternancia. Antes de empezar, listar la carpeta de Drive y buscar videos nuevos.

## v2 sin cara de todos los videos (pedido de Eduardo, 30 oct 2026)

| Original | v2 |
|---|---|
| 01 Organiza tus pendientes | 33 |
| 02 No todo olvido es TDAH | 25 |
| 03 Solo una tarea, no diez | 26 |
| 04 10 minutos que se vuelven una hora | 20 |
| 05 Planifica tu salida | 24 |
| 06 Cambia la pregunta que te haces | 27 |
| 07 Reducir todo a flojera no ayuda | 21 |
| 08 Otra vez sin encontrar tus llaves (09 = el 08 con gráficos) | 29 |
| 10 Un lugar fijo para cada objeto | 22 |
| 11 La hiperactividad en adultos se ve diferente | 23 |
| 12 Antes de pensar en TDAH, tres preguntas | 32 |
| 13 3 frases que parecen ciertas sobre el TDAH | 28 |
| 14 Esto explica toda mi vida | 30 |
| 15 Qué me pasa, cambia la pregunta | 34 |
| 16 Sientes que no avanzas, 3 preguntas | 35 |
| 17 Abandonas tu rutina, 3 ideas | 31 |
| 18 Y si no era ansiedad | 19 |

Plan completo: las 17 v2 están hechas.

## Abiertos
- Cada `copy.md` tiene un «Por confirmar con Karen» sin resolver.
- PR de la rama `ccr-e888ef99-4kw93u` hacia `main`: Eduardo no ha respondido (30 oct 2026). Confirmar si sigue.
- Sin aprobar: sonido de marca (borrador) y exportar a 1:1 y 16:9.


## Plan de contenido · 30 días · Karen Trujillo, Neuropsicóloga

> Formato: Reels / TikTok / Shorts (30–45 s). 20 publicaciones + 10 días de producción y análisis.
> Las plantillas de texto en pantalla se pueden generar con el proyecto `video/` (composición `TipReel`).

---

### Fase 1 · Análisis (resumen)

**Qué resuelve realmente:** No vende "una evaluación". Vende **certeza**: terminar con años de "¿será flojera?, ¿será mala crianza?, ¿será que soy así?" con un diagnóstico claro, un informe que la escuela entiende y un plan concreto.

**Prueba de autoridad (usar siempre):**
- Instrumentos estandarizados: ADOS-2, WISC-V, CONNERS-3, BRIEF-2, CPT-3, CAARS-2.
- Cédula profesional 11009616, Cancún.
- Proceso concreto: TDAH en 2–3 semanas (5 sesiones); TEA en 3–4 semanas (7 sesiones); informe clínico y sesión de devolución.
- Precios públicos: TDAH $8,300 · TEA $8,500 · TDAH + TEA $10,500 MXN; se aparta con $1,000 (TDAH) o $1,500 (TEA).

**Avatares:**
1. **Mamá de un niño de 5 a 12 años:** cansada de los recados de la escuela y culpable ("¿lo estoy haciendo mal?"). Habla así: "no se está quieto", "la maestra me manda llamar", "es muy listo pero no termina nada".
2. **Adulto de 25 a 45 años:** "siempre he sido así", procrastina, pierde cosas, se siente flojo o "menos". Miedo a que le digan que es excusa.
3. **Familia con sospecha de TEA:** "no me mira", "se enoja si cambia la rutina", "habla pero no conversa". Miedo a la etiqueta y a "haber esperado demasiado".

**Fricciones a desactivar:**
- Precio: es una inversión única, con precio público y anticipo bajo.
- Miedo a la etiqueta: el diagnóstico abre apoyos, no encasilla.
- "¿Y si no tiene nada?": la evaluación también puede descartar, y eso también es claridad.
- Desconfianza de diagnósticos rápidos: se usan instrumentos, no una plática de 20 minutos.
- Logística: dónde, cuánto tarda, qué lleva el informe.

**Reglas éticas (no negociables):**
- Nunca diagnosticar en video ("si haces esto, tienes TDAH"). Hablar siempre de "señales que vale la pena evaluar".
- Nada de "curar". Nada de casos reales identificables sin consentimiento escrito.
- No mostrar pacientes. Usar manos, materiales o recreaciones con actores o familiares que hayan dado permiso.

---

### Estructura del mes

| Día | Tipo | Día | Tipo |
|---|---|---|---|
| 1 (sáb) | Producción en lote | 16 (dom) | Descanso / análisis |
| 2 (dom) | Descanso / análisis | 17–21 (lun–vie) | 5 publicaciones |
| 3–7 (lun–vie) | 5 publicaciones | 22 (sáb) | Producción en lote |
| 8 (sáb) | Producción en lote | 23 (dom) | Descanso / análisis |
| 9 (dom) | Descanso / análisis | 24–28 (lun–vie) | 5 publicaciones |
| 10–14 (lun–vie) | 5 publicaciones | 29 (sáb) | Producción + plan mes 2 |
| 15 (sáb) | Producción en lote | 30 (dom) | Descanso / análisis del mes |

**Hora de publicación sugerida:** 8:30 PM (las mamás, ya con los niños dormidos) y 7:30 AM para los videos de adultos. Hay que validarla con las métricas de la semana 1.

**Palabras clave para comentar** (respuesta por DM con el link de WhatsApp): `SEÑALES`, `ADULTO`, `TEA`, `PROCESO`, `ESCUELA`.

---

### 📅 CALENDARIO MENSUAL DE CONTENIDO (MES 1)

#### SEMANA 0 · Arranque

###### 📌 DÍA 1: Grabación en lote #1
* **Tipo de contenido:** Producción
* **Ángulo psicológico:** —
* **Acción específica:** Grabar los videos de los días 3 a 7 y los días 10 a 12 (8 videos) en el consultorio, con luz de ventana y lavalier. Llevar 3 cambios de blusa. Grabar 10 minutos de B-roll: manos con los materiales del WISC-V, escritorio, informe impreso tapado, fachada y recepción.

###### 📌 DÍA 2: Descanso y preparación
* **Tipo de contenido:** Descanso / análisis
* **Ángulo psicológico:** —
* **Acción específica:** Optimizar la bio en IG y TikTok: "Neuropsicóloga · Diagnóstico de TDAH y autismo · Cancún · Céd. 11009616". Poner el link de WhatsApp en la bio. Preparar respuestas rápidas en WhatsApp Business para las 5 palabras clave.

---

#### SEMANA 1 · TDAH en niños: "No es flojera"

###### 📌 DÍA 3: "Tu hijo no es flojo"
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Miedo (culpa) → alivio
* **Acción específica:** Publicar a las 8:30 PM. Fijar un comentario con la palabra `SEÑALES`.

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03 (Hook)** | "Si a tu hijo le dicen flojo en la escuela, escucha esto." | Karen a cámara, plano cerrado. Texto: **"NO ES FLOJERA"** |
| **0:03–0:12 (Problema)** | "Es listo, pero no termina la tarea. Lo regañas, lo castigas, y al día siguiente pasa igual. Y tú terminas pensando que estás haciendo algo mal." | B-roll: cuaderno con la tarea a medias, lápiz mordido. Zoom-in lento |
| **0:12–0:22 (Solución)** | "Muchas veces es un cerebro que regula la atención distinto. Eso se puede medir con pruebas estandarizadas, como el CONNERS-3 o el CPT-3. No es una opinión: es evidencia." | Manos con los materiales de evaluación. Texto: "CONNERS-3 · CPT-3" |
| **0:22–0:30 (CTA)** | "Comenta SEÑALES y te mando las 5 señales que sí vale la pena evaluar." | Texto: **Comenta "SEÑALES"** + Céd. 11009616 |

* **Caption:** No es flojera, ni falta de disciplina, ni que lo estés haciendo mal. A veces es un cerebro que funciona distinto, y eso se puede evaluar con pruebas, no con suposiciones.
* **Hashtags:** #TDAH #TDAHinfantil #crianza #mamasdecancun #neuropsicologia #cancun #maternidadreal

###### 📌 DÍA 4: "3 señales de TDAH que no son 'portarse mal'"
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Seguridad (información clara)
* **Acción específica:** Publicar a las 8:30 PM. Formato de lista: texto en pantalla grande por cada señal.

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03** | "Tres señales de TDAH que casi todos confunden con mala conducta." | Karen levanta 3 dedos. Texto: **"3 SEÑALES"** |
| **0:03–0:12** | "Uno: empieza mil cosas y no termina ninguna. Dos: pierde todo, todos los días: suéter, lonchera, cuaderno. Tres: responde antes de que termines la pregunta." | Corte rápido por señal, con el número en pantalla (fondos lavanda, rosa y arena) |
| **0:12–0:22** | "Ninguna sola es un diagnóstico. Pero si las ves juntas, en casa y en la escuela, durante más de seis meses, vale la pena una evaluación formal." | Karen a cámara. Texto: "Casa + escuela + 6 meses" |
| **0:22–0:30** | "Guárdalo para compartirlo con la maestra. Y si quieres saber cómo se evalúa, escríbeme por WhatsApp." | Texto: **Guárdalo 📌** + WhatsApp |

* **Caption:** No todo niño inquieto tiene TDAH. Pero si estas tres señales aparecen juntas, en dos ambientes y por más de 6 meses, vale la pena evaluar.
* **Hashtags:** #TDAH #señalesTDAH #psicologiainfantil #crianzarespetuosa #cancun #neuropsicologa

###### 📌 DÍA 5: "Lo que la maestra no te dice"
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Orgullo (ser la mamá que actúa a tiempo)
* **Acción específica:** Publicar a las 8:30 PM. Responder los comentarios de los primeros 60 minutos.

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03** | "Otra vez te mandaron llamar de la escuela, ¿verdad?" | Celular vibrando con "Escuela 📚". Texto: **"OTRA JUNTA"** |
| **0:03–0:12** | "Te dicen que se distrae, que no copia, que molesta. Pero nadie te dice qué hacer. Y cada junta te deja peor que la anterior." | Mamá (actriz) sentada en el coche, frustrada. Corte a Karen |
| **0:12–0:22** | "Un informe neuropsicológico le dice a la escuela exactamente cómo aprende tu hijo y qué ajustes necesita. Con eso, la siguiente junta ya no es para regañarte: es para ayudarlo." | Informe impreso (tapado) sobre el escritorio. Texto: "Informe clínico = plan para la escuela" |
| **0:22–0:30** | "Comenta ESCUELA y te explico qué incluye el informe." | Texto: **Comenta "ESCUELA"** |

* **Caption:** La junta con la escuela no tiene que terminar en un regaño. Un informe neuropsicológico convierte "se distrae" en un plan concreto.
* **Hashtags:** #TDAH #escuela #juntaescolar #mamasdecancun #neuropsicologia #aprendizaje

###### 📌 DÍA 6: "¿TDAH o solo es inquieto?"
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Seguridad (no sobrediagnosticar)
* **Acción específica:** Publicar a las 8:30 PM. Formato de pantalla dividida: "Inquieto" vs. "Vale la pena evaluar".

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03** | "No todo niño inquieto tiene TDAH. Y lo digo yo, que lo diagnostico." | Karen a cámara, ceja levantada. Texto: **"NO TODO ES TDAH"** |
| **0:03–0:12** | "Hoy cualquiera te dice 'tu hijo tiene TDAH' después de verlo cinco minutos. Eso asusta, y muchas veces es falso." | Texto tachado: "Lo vi 5 minutos y tiene TDAH" ❌ |
| **0:12–0:22** | "Un diagnóstico serio usa varias pruebas, información de casa y de la escuela, y descarta otras causas: ansiedad, sueño, dificultades de aprendizaje. Por eso son cinco sesiones, no una plática." | Pantalla dividida con una lista. Texto: "5 sesiones · varias pruebas · casa + escuela" |
| **0:22–0:30** | "Si quieres salir de la duda con evidencia, escríbeme por WhatsApp." | Texto: WhatsApp + Céd. 11009616 |

* **Caption:** Un diagnóstico serio no se hace en 5 minutos. Varias pruebas, varios ambientes y descartar otras causas: así se llega a una respuesta en la que puedes confiar.
* **Hashtags:** #TDAH #diagnosticoTDAH #neuropsicologia #psicologiainfantil #cancun #mamasprimerizas

###### 📌 DÍA 7: "Un día en una evaluación" (detrás de cámaras)
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Comodidad (quitar el miedo a lo desconocido)
* **Acción específica:** Publicar a las 8:30 PM. Video en POV, recorriendo el consultorio.

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03** | "Así se ve por dentro una evaluación de TDAH." | POV entrando por la puerta del consultorio. Texto: **"POV: primera sesión"** |
| **0:03–0:12** | "Muchos papás no agendan porque no saben qué le van a hacer a su hijo. Se imaginan algo frío, de hospital." | Pasillo y recepción, con música suave |
| **0:12–0:22** | "Aquí son juegos, rompecabezas, preguntas y tareas en computadora. Tu hijo lo vive como un reto, no como un examen. Y tú sabes en todo momento qué estamos midiendo." | B-roll: cubos, láminas y laptop con el CPT-3 (pantalla genérica). Texto: "Para él es un juego" |
| **0:22–0:30** | "Comenta PROCESO y te mando el paso a paso completo." | Texto: **Comenta "PROCESO"** |

* **Caption:** Para tu hijo se siente como un juego. Para ti, es por fin una respuesta con datos. Así es por dentro una evaluación.
* **Hashtags:** #TDAH #evaluacionneuropsicologica #detrasdecamaras #cancun #psicologia #crianza

###### 📌 DÍA 8: Grabación en lote #2
* **Tipo de contenido:** Producción
* **Ángulo psicológico:** —
* **Acción específica:** Grabar los días 13 y 14 y la semana 3 completa (7 videos). Para la serie de adultos, grabar en un café o en el coche, en un ambiente más casual.

###### 📌 DÍA 9: Análisis de la semana 1
* **Tipo de contenido:** Descanso / análisis
* **Ángulo psicológico:** —
* **Acción específica:** Revisar la retención a los 3 s (meta: más de 60 %), los guardados y los compartidos. Anotar qué gancho funcionó mejor y reutilizar su estructura. Responder en video la mejor pregunta de los comentarios (se publica el día 14).

---

#### SEMANA 2 · TDAH en adultos: "Siempre has sido así… y tiene nombre"

###### 📌 DÍA 10: "No eres flojo, eres adulto con TDAH sin diagnosticar"
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Orgullo (identidad) → alivio
* **Acción específica:** Publicar a las 7:30 AM. Fijar un comentario con `ADULTO`.

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03** | "Si tienes 30 años y sigues sintiendo que eres flojo, esto es para ti." | Karen a cámara en el coche. Texto: **"¿FLOJO… O TDAH?"** |
| **0:03–0:12** | "Dejas todo para el último minuto, te pierdes en las juntas, empiezas proyectos con mucha emoción y los abandonas. Y llevas toda la vida pensando que es un defecto tuyo." | B-roll: escritorio con 12 pestañas abiertas y post-its por todos lados |
| **0:12–0:22** | "El TDAH no desaparece al crecer: se disfraza. En adultos lo evaluamos con pruebas específicas, como el CAARS-2. Ponerle nombre cambia cómo te tratas a ti mismo." | Texto: "CAARS-2 · evaluación para adultos" |
| **0:22–0:30** | "Comenta ADULTO y te paso las señales en adultos." | Texto: **Comenta "ADULTO"** |

* **Caption:** Muchos adultos llegan a consulta convencidos de que son flojos. Llevan años compensando un cerebro que nadie les explicó.
* **Hashtags:** #TDAHadultos #TDAH #procrastinacion #saludmental #cancun #neurodivergente

###### 📌 DÍA 11: "Las 4 señales de TDAH en adultos"
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Seguridad
* **Acción específica:** Publicar a las 7:30 AM. Puede hacerse solo con texto usando la plantilla `TipReel` del proyecto `video/`.

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03** | "Cuatro señales de TDAH en adultos que nadie relaciona." | Texto: **"4 SEÑALES EN ADULTOS"** |
| **0:03–0:12** | "Uno: la ceguera del tiempo; 'cinco minutos' son cuarenta. Dos: solo funcionas bajo presión. Tres: tu mente nunca se apaga, ni para dormir. Cuatro: emociones intensas que se van tan rápido como llegan." | Una pantalla por señal (plantilla TipReel) |
| **0:12–0:22** | "Si te viste en tres o más, no te autodiagnostiques en internet. Una evaluación formal te da certeza y un plan." | Karen a cámara. Texto: "Certeza > autodiagnóstico" |
| **0:22–0:30** | "Mándaselo a esa persona que siempre llega tarde, con cariño. 😉" | Texto: **Compártelo** |

* **Caption:** Ceguera del tiempo, funcionar solo bajo presión, mente que no se apaga. Si te identificas, no te quedes con el autodiagnóstico de TikTok.
* **Hashtags:** #TDAHadultos #TDAH #productividad #ansiedad #cancun #psicologia #neuropsicologia

###### 📌 DÍA 12: "¿Para qué me diagnostico a los 35?"
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Codicia (ganar tiempo y calidad de vida)
* **Acción específica:** Publicar a las 7:30 AM.

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03** | "'¿Para qué me diagnostico ya de grande?' Te doy tres razones." | Karen a cámara. Texto: **"¿YA PARA QUÉ?"** |
| **0:03–0:12** | "Porque sin nombre, sigues usando estrategias que no están hechas para tu cerebro: más agendas, más culpa, más fuerza de voluntad. Y no funciona." | B-roll: agendas nuevas sin usar, apiladas |
| **0:12–0:22** | "Con un diagnóstico entiendes cómo funcionas, accedes a un tratamiento adecuado y dejas de pelearte contigo. El informe también te sirve si decides consultar a un psiquiatra." | Texto: "Entender · tratar · dejar de pelear contigo" |
| **0:22–0:30** | "Si llevas años con esta duda, escríbeme por WhatsApp y te explico el proceso." | Texto: WhatsApp + "Evaluación TDAH adultos" |

* **Caption:** Nunca es tarde para entender cómo funciona tu cerebro. Lo que cambia no es tu pasado: es cómo vas a vivir de aquí en adelante.
* **Hashtags:** #TDAHadultos #diagnosticotardio #TDAH #saludmental #cancun #autoconocimiento

###### 📌 DÍA 13: "El TDAH en mujeres se ve diferente"
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Orgullo y validación
* **Acción específica:** Publicar a las 8:30 PM, pensando en el público de mamás.

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03** | "A muchas mujeres el TDAH se les diagnostica cuando diagnostican a su hijo." | Karen a cámara. Texto: **"MAMÁ… ¿Y TÚ?"** |
| **0:03–0:12** | "No eras la niña que se paraba del salón. Eras la que soñaba despierta, la desordenada, la que se esforzaba el doble para sacar lo mismo. Y nadie lo notó." | B-roll: libreta con dibujos en los márgenes, agenda desbordada |
| **0:12–0:22** | "En mujeres el TDAH suele ser más inatento y más silencioso. Por eso pasa desapercibido. Evaluarlo te da una explicación que tal vez llevas buscando 20 años." | Texto: "Inatento · silencioso · compensado" |
| **0:22–0:30** | "Si te viste aquí, comenta ADULTO y te escribo." | Texto: **Comenta "ADULTO"** |

* **Caption:** La niña distraída que "solo era soñadora" muchas veces era una niña con TDAH. Si te viste aquí, mereces una respuesta.
* **Hashtags:** #TDAHenmujeres #TDAH #mamasconTDAH #mujeres #cancun #neurodivergente #saludmental

###### 📌 DÍA 14: Respuesta en video a un comentario
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Seguridad (comunidad y cercanía)
* **Acción específica:** Publicar a las 8:30 PM usando "Responder con video" sobre el comentario elegido el día 9. Abajo va un guion de ejemplo.

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03** | "Me preguntaron: '¿y si lo evalúo y no tiene nada?'" | Burbuja del comentario original en pantalla |
| **0:03–0:12** | "Es de los miedos más comunes: gastar en una evaluación y que salga 'normal'. Como si fuera dinero tirado." | Karen a cámara, tono cercano |
| **0:12–0:22** | "Una evaluación también sirve para descartar. Si no es TDAH, te dice qué sí está pasando: ansiedad, sueño, una dificultad de aprendizaje. Sales con un perfil completo de cómo aprende tu hijo. Eso nunca es dinero tirado." | Texto: "Descartar también es una respuesta" |
| **0:22–0:30** | "Déjame tu pregunta abajo y la contesto en el próximo video." | Texto: **Déjame tu pregunta 👇** |

* **Caption:** "¿Y si sale que no tiene nada?" Entonces sales con algo igual de valioso: saber qué sí está pasando y cómo ayudarlo.
* **Hashtags:** #TDAH #preguntasyrespuestas #neuropsicologia #crianza #cancun #psicologiainfantil

###### 📌 DÍA 15: Grabación en lote #3
* **Tipo de contenido:** Producción
* **Ángulo psicológico:** —
* **Acción específica:** Grabar la semana 4 (5 videos) y 2 videos de reserva. Con autorización escrita, pedir a 2 o 3 familias un testimonio en audio sin mostrar la cara.

###### 📌 DÍA 16: Análisis de la quincena
* **Tipo de contenido:** Descanso / análisis
* **Ángulo psicológico:** —
* **Acción específica:** Comparar el contenido de niños con el de adultos (alcance, guardados y mensajes a WhatsApp). Ajustar a 3:2 a favor del tema que más conversaciones generó.

---

#### SEMANA 3 · Autismo (TEA): "Sin miedo a la etiqueta"

###### 📌 DÍA 17: "No me mira a los ojos… ¿es autismo?"
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Miedo → seguridad
* **Acción específica:** Publicar a las 8:30 PM. Fijar un comentario con `TEA`.

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03** | "'No me mira a los ojos.' Si eso te preocupa, escúchame un minuto." | Karen a cámara, tono suave. Texto: **"¿SERÁ AUTISMO?"** |
| **0:03–0:12** | "Buscas en internet, lees mil listas y terminas más asustada. Una sola señal no dice nada, y esperar 'a ver si se le quita' tampoco ayuda." | B-roll: celular con búsquedas, mamá de espaldas |
| **0:12–0:22** | "El autismo se evalúa observando cómo se comunica, juega y se relaciona tu hijo, con instrumentos como el ADOS-2, que es el estándar internacional. Es una observación cuidadosa, no un examen." | Juguetes del ADOS-2 (genéricos). Texto: "ADOS-2 · estándar internacional" |
| **0:22–0:30** | "Comenta TEA y te mando las señales por edad." | Texto: **Comenta "TEA"** |

* **Caption:** Una señal aislada no es un diagnóstico. Pero si tienes la duda, la respuesta no está en Google: está en una evaluación con un instrumento estandarizado.
* **Hashtags:** #autismo #TEA #autismoinfantil #ADOS2 #cancun #maternidad #neurodiversidad

###### 📌 DÍA 18: "El miedo a la etiqueta"
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Seguridad (reencuadre)
* **Acción específica:** Publicar a las 8:30 PM.

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03** | "'No quiero que le pongan una etiqueta.' Te entiendo. Pero piensa esto." | Karen a cámara. Texto: **"¿ETIQUETA?"** |
| **0:03–0:12** | "Sin diagnóstico, tu hijo ya tiene etiquetas: 'raro', 'grosero', 'berrinchudo'. Y esas no le abren ninguna puerta." | Texto: "raro", "grosero" y "berrinchudo" aparecen y se tachan |
| **0:12–0:22** | "Un diagnóstico no lo define: le da acceso a terapia, a ajustes en la escuela y a un entorno que lo entiende. No cambia quién es; cambia cómo lo apoyan." | Texto: "Terapia · ajustes escolares · comprensión" |
| **0:22–0:30** | "Guarda este video para cuando alguien te diga que no lo etiquetes." | Texto: **Guárdalo 📌** |

* **Caption:** Las etiquetas que ya le pusieron no le abren puertas. Un diagnóstico sí.
* **Hashtags:** #autismo #TEA #neurodiversidad #crianza #inclusion #cancun #mamasdeautistas

###### 📌 DÍA 19: "Señales de autismo que no son las de la tele"
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Seguridad
* **Acción específica:** Publicar a las 8:30 PM. Formato de lista con la plantilla TipReel.

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03** | "El autismo casi nunca se ve como en las películas." | Texto: **"NO ES COMO EN LA TELE"** |
| **0:03–0:12** | "Hay niños que hablan muchísimo, pero no conversan. Que tienen amigos, pero sufren con los cambios de rutina. Que son muy cariñosos, pero no soportan ciertos ruidos o texturas." | Una pantalla por señal, con fondos de marca |
| **0:12–0:22** | "Por eso muchos niños, sobre todo niñas, se diagnostican tarde. Una evaluación completa mira el perfil entero, no solo un estereotipo." | Karen a cámara. Texto: "Perfil completo, no estereotipo" |
| **0:22–0:30** | "Si alguna te sonó, comenta TEA y platicamos." | Texto: **Comenta "TEA"** |

* **Caption:** Hablar mucho, tener amigos o ser cariñoso no descarta el autismo. Mira el perfil completo, no el estereotipo.
* **Hashtags:** #autismo #TEA #autismoenniñas #señalesdeautismo #cancun #neurodivergente

###### 📌 DÍA 20: "¿TDAH, autismo o los dos?"
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Codicia (claridad completa y ahorro)
* **Acción específica:** Publicar a las 8:30 PM.

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03** | "¿Y si es TDAH… y también autismo?" | Karen a cámara. Texto: **"¿O LOS DOS?"** |
| **0:03–0:12** | "Pasa más de lo que crees. Muchas familias llevan años tratando una cosa, y la otra se queda sin atender. Por eso 'no funciona nada'." | B-roll: carpeta llena de estudios previos |
| **0:12–0:22** | "Cuando hay sospecha de ambos, se pueden evaluar juntos en un mismo proceso, con instrumentos para cada uno. Una sola evaluación, un solo informe, la foto completa." | Texto: "Evaluación combinada TDAH + TEA" |
| **0:22–0:30** | "Escríbeme por WhatsApp y te digo si tu caso lo amerita." | Texto: WhatsApp |

* **Caption:** TDAH y autismo pueden coexistir. Si solo atiendes uno, el otro sigue ahí. La evaluación combinada te da la foto completa.
* **Hashtags:** #TDAH #autismo #AuDHD #neurodivergente #cancun #neuropsicologia

###### 📌 DÍA 21: Testimonio en audio (con permiso)
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Seguridad (prueba social)
* **Acción específica:** Publicar a las 8:30 PM. Usar **solo** el audio grabado el día 15 con autorización escrita. Si no hay audio, citar textualmente una reseña pública de Google, con el nombre de pila como aparece.

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03** | (Audio real de la familia) "Llevábamos años sin saber qué le pasaba…" | Texto con subtítulos grandes. Manos de mamá con una taza, sin rostro |
| **0:03–0:12** | (Continúa el testimonio: el antes, la angustia) | B-roll: ventana, coche, escuela de lejos |
| **0:12–0:22** | (El después: qué cambió con el diagnóstico) + Karen: "Para esto existe la evaluación: para que dejen de adivinar." | Corte a Karen. Texto: "Por fin entendimos" |
| **0:22–0:30** | "Si tú también llevas años adivinando, escríbeme." | Texto: WhatsApp + "Reseñas reales en Google ⭐" |

* **Caption:** No hay mejor explicación del proceso que la de una familia que ya lo vivió. Gracias por confiar y por dejarnos compartirlo.
* **Hashtags:** #testimonio #autismo #TDAH #familias #cancun #neuropsicologia

###### 📌 DÍA 22: Grabación en lote #4
* **Tipo de contenido:** Producción
* **Ángulo psicológico:** —
* **Acción específica:** Terminar los pendientes de la semana 4. Grabar 3 ganchos alternativos del video con mejor rendimiento del mes para reutilizarlo en el mes 2.

###### 📌 DÍA 23: Análisis de la semana 3
* **Tipo de contenido:** Descanso / análisis
* **Ángulo psicológico:** —
* **Acción específica:** Contar los mensajes de WhatsApp por palabra clave. Identificar las 3 objeciones más repetidas en DMs; alimentan la semana 4.

---

#### SEMANA 4 · Confianza y decisión: "Cómo es, cuánto cuesta, qué te llevas"

###### 📌 DÍA 24: "Cuánto cuesta una evaluación (sin letras chiquitas)"
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Seguridad (transparencia)
* **Acción específica:** Publicar a las 8:30 PM. Verificar los precios vigentes en `/precios` antes de grabar.

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03** | "Nadie te dice cuánto cuesta una evaluación. Yo sí." | Karen a cámara. Texto: **"PRECIOS REALES"** |
| **0:03–0:12** | "Preguntas y te dicen 'depende', 'agenda una cita y lo vemos'. Y ya no sabes si te va a alcanzar." | Texto: "'depende…' 🙄" |
| **0:12–0:22** | "Evaluación de TDAH: 8,300 pesos. Autismo: 8,500. Las dos juntas: 10,500. Incluye todas las sesiones, las pruebas y el informe clínico. Y apartas tu lugar con mil pesos." | Tabla en pantalla con los 3 precios + "Incluye sesiones, pruebas e informe" |
| **0:22–0:30** | "Comenta PROCESO y te mando el detalle completo." | Texto: **Comenta "PROCESO"** |

* **Caption:** Precios claros, sin "depende". Incluye todas las sesiones, las pruebas estandarizadas y el informe clínico.
* **Hashtags:** #TDAH #autismo #evaluacionneuropsicologica #cancun #psicologacancun #precios

###### 📌 DÍA 25: "Qué te llevas al final: el informe"
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Codicia (valor tangible)
* **Acción específica:** Publicar a las 8:30 PM. Mostrar un informe con los datos tapados o una plantilla de ejemplo.

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03** | "Esto es lo que te llevas después de una evaluación." | Karen deja el informe sobre la mesa (golpe seco). Texto: **"EL INFORME"** |
| **0:03–0:12** | "Muchos pagan una consulta y salen con un 'parece que sí tiene'. Sin nada por escrito, sin nada que llevar a la escuela." | Texto: "'parece que sí…' ❌" |
| **0:12–0:22** | "Aquí sales con un informe clínico: qué se evaluó, con qué pruebas, los resultados, el diagnóstico y recomendaciones para casa y para la escuela. Y una sesión para explicártelo todo." | Hojeando un informe de ejemplo. Texto: "Pruebas · resultados · recomendaciones" |
| **0:22–0:30** | "Comenta ESCUELA y te digo cómo usarlo en el colegio." | Texto: **Comenta "ESCUELA"** |

* **Caption:** No sales con un "parece que sí". Sales con un informe clínico completo y una sesión para entenderlo.
* **Hashtags:** #informeclinico #TDAH #autismo #escuela #neuropsicologia #cancun

###### 📌 DÍA 26: "Las pruebas que uso y para qué sirve cada una"
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Orgullo (elegir a una experta)
* **Acción específica:** Publicar a las 8:30 PM. Corte rápido, un instrumento por plano.

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03** | "Si te evalúan sin ninguna de estas pruebas, pregunta por qué." | Karen a cámara. Texto: **"PREGUNTA ESTO"** |
| **0:03–0:12** | "Un diagnóstico no debería basarse solo en una plática. Esa es la diferencia entre una opinión y una evaluación." | Texto: "Opinión ≠ evaluación" |
| **0:12–0:22** | "WISC-V: cómo piensa y aprende. CONNERS-3 y BRIEF-2: atención y organización en casa y en la escuela. CPT-3: atención sostenida. ADOS-2: autismo. CAARS-2: TDAH en adultos." | Cada nombre aparece en pantalla con 3–4 palabras de explicación |
| **0:22–0:30** | "Guárdalo para cuando busques quién evalúe a tu hijo." | Texto: **Guárdalo 📌** + Céd. 11009616 |

* **Caption:** Antes de elegir quién evalúa a tu hijo, pregunta con qué pruebas. Estas son las que uso y para qué sirve cada una.
* **Hashtags:** #WISCV #ADOS2 #TDAH #autismo #neuropsicologia #cancun #evaluacion

###### 📌 DÍA 27: "Quién soy y por qué hago esto"
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Seguridad (humanizar a la especialista)
* **Acción específica:** Publicar a las 8:30 PM. Es el video más personal del mes: tono cálido, sin guion leído.

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03** | "Muchas mamás me han visto aquí, pero no saben quién soy." | Karen caminando hacia el consultorio. Texto: **"HOLA, SOY KAREN"** |
| **0:03–0:12** | "Soy Karen Trujillo, neuropsicóloga en Cancún, con cédula 11009616. Me especialicé en TDAH y autismo porque vi a demasiadas familias pasar años sin una respuesta clara." | Cédula o título en la pared. Karen en el escritorio |
| **0:12–0:22** | "Mi trabajo es darte claridad: qué pasa, por qué y qué hacer. Con pruebas, con un informe que entiendas y con el tiempo que tu familia necesita para preguntar todo." | B-roll: Karen preparando materiales, sonriendo |
| **0:22–0:30** | "Si tienes la duda, escríbeme por WhatsApp. Te respondo yo." | Texto: WhatsApp + @psicologakarentrujillo |

* **Caption:** Detrás de cada evaluación hay una familia que llevaba años con dudas. Mi trabajo es darles claridad.
* **Hashtags:** #neuropsicologa #cancun #TDAH #autismo #psicologacancun #conoceme

###### 📌 DÍA 28: "El paso a paso: de tu mensaje al diagnóstico"
* **Tipo de contenido:** Publicación
* **Ángulo psicológico:** Comodidad (bajo esfuerzo para empezar)
* **Acción específica:** Publicar a las 8:30 PM. Es el cierre del mes con el CTA más directo.

| Tiempo | Audio | Visual / texto en pantalla |
| :--- | :--- | :--- |
| **0:00–0:03** | "De tu primer mensaje a tener un diagnóstico, en 4 pasos." | Texto: **"4 PASOS"** |
| **0:03–0:12** | "Sé que agendar da miedo. Sientes que es un proceso largo, complicado y que no sabes por dónde empezar." | Karen a cámara, empática |
| **0:12–0:22** | "Uno: me escribes por WhatsApp. Dos: apartas con tu anticipo. Tres: en 2 a 4 semanas, según el caso, hacemos las sesiones de evaluación. Cuatro: sesión de devolución con tu informe. Así de claro." | Línea de tiempo animada 1→2→3→4 (plantilla TipReel) |
| **0:22–0:30** | "El primer paso es solo un mensaje. El link está en mi perfil." | Texto: **"Escríbeme · link en perfil"** |

* **Caption:** El paso más difícil es el primero, y es solo un mensaje. De ahí, en 2 a 4 semanas tienes tu respuesta.
* **Hashtags:** #TDAH #autismo #evaluacion #cancun #neuropsicologa #agendatucita

###### 📌 DÍA 29: Grabación en lote + plan del mes 2
* **Tipo de contenido:** Producción
* **Ángulo psicológico:** —
* **Acción específica:** Grabar los primeros 5 videos del mes 2. Rehacer los 3 videos con mejor retención usando un gancho nuevo. Temas candidatos: escuelas (`/para-escuelas`), mitos de la medicación (solo informativo y derivando a psiquiatría) y preguntas de los DMs.

###### 📌 DÍA 30: Análisis del mes
* **Tipo de contenido:** Descanso / análisis
* **Ángulo psicológico:** —
* **Acción específica:** Llenar la tabla de métricas de abajo. Decidir qué ganchos, temas y horarios se repiten en el mes 2.

---

### Métricas a medir (día 30)

| Métrica | Meta del mes 1 |
|---|---|
| Retención a los 3 s | > 60 % |
| Visualización promedio | > 50 % del video |
| Guardados + compartidos por video | > 2 % del alcance |
| Conversaciones de WhatsApp por palabra clave | Registrar la línea base |
| Citas agendadas atribuibles a redes | Registrar la línea base (preguntar "¿cómo me conociste?") |

### Notas de producción

- **Equipo mínimo:** celular en 4K a 30 fps, micrófono lavalier, luz de ventana o aro. Grabar en vertical.
- **Subtítulos siempre:** el 80 % ve los videos sin sonido. Fuentes de marca: Playfair (títulos) y Montserrat (cuerpo).
- **Colores:** fondo morado `#382f51` con texto blanco para los ganchos; lavanda, rosa y arena para las listas.
- **Videos solo de texto** (días 4, 11, 19 y 28): editar las props de `TipReel` en `video/` y renderizar con `npx remotion render TipReel`.
- **Privacidad:** nunca mostrar pacientes, informes reales ni pantallas con datos.

