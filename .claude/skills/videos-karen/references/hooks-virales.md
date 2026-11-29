# Hooks virales: referencia

Para todo hook viral (fuentes en `docs/hooks-virales/fuentes/NNN/`; el video final va en la carpeta de su mes). Karen **no sale**: voz en off clonada (ElevenLabs) y gráficos a **pantalla completa**.

## Receta vigente: estilo de referencias (aprobada con el 008 v2, 27 nov 2026)
Desde el 008 v2, todos los hooks siguientes usan este estilo. Las referencias están en `editor-ia/referencias/sin-cara/`, con un `README.md`. La plantilla es `plantillas/hooks/index.html` (= `hooks virales/008 - …/graficos/index.html`) y `nuevo-hook.sh` la copia. El estilo ilustrado anterior (001–007) quedó en `plantillas/hooks-v1/` y solo se usa si lo piden.
- **Fondo:** cuadrícula fina lavanda sobre `#F7F4FA`. Paleta de Karen: ciruela `#2E2545`, lavanda, rosa, arena; verde `#1E9E6A` solo para «hecho» y rojo `#C0392B` solo para pausa o alerta.
- **Línea de tiempo:** línea vertical a la izquierda (x 100) con avatar y chip de paso numerado (`01 La tarea` … `05 Qué hacer`), uno por bloque del guion. Las marcas de la línea suben en cada cambio de paso.
- **Subtítulo arriba** (y 300–460, Outfit 62): frases de ≤6 palabras. Las palabras dichas se ven nítidas y las que siguen aparecen borrosas; la palabra clave va en un recuadro de selección lavanda con esquinas. No hay subtítulo abajo.
- **Contenido** (x 160–960, y 640–1420): tarjetas tipo app (documento, notificación, registro, ajuste con interruptor, cita «Agendar → Agendada», lista con palomitas), diagramas sencillos (anillo con nodos y contador 1/3→3/3) y comparación A/B lado a lado con «≠». Íconos SVG simples con trazo ciruela.
- **Hilo continuo:** el objeto del gancho (en el 008, el documento en blanco y el cronómetro) persiste o vuelve al final transformado (se llena). Hay contadores que suben (cronómetro, palabras, habilidades).
- **Movimiento:** las tarjetas entran desde abajo con `back.out(1.35)` y salen hacia arriba. Lo secundario se atenúa con desenfoque. Nada vacío más de 1 s.
- **Cierre:** el CTA va en una pastilla con botón; luego el aviso «Este video orienta y no diagnostica.» y la web. La portada usa el mismo estilo: chip, gancho con la parte clave en recuadro de selección y la tarjeta del gancho.
- **Tamaño de texto (Eduardo, 28 nov 2026):** se ve en TikTok, Reels y Shorts y lo ven adultos que quizá usan lentes: **ningún texto menor a 40 px** (rótulos de tarjeta ≥34 px, nombres e ítems 40–54 px, chip de paso 40 px). Mejor pocas tarjetas grandes que muchas chicas; los dibujos (carritos, íconos) también grandes. Revisar un cuadro a tamaño real, no solo la hoja de contacto.
- **Leyenda y cierre con datos (Eduardo, 28 nov 2026):** durante todo el video, pastilla fija «Neuropsicóloga Karen Trujillo» (y 190, 40 px) sobre el subtítulo; se apaga cuando entra el cierre. El cierre es una tarjeta de texto, sin avatar ni foto: aviso «Este video orienta y no diagnostica.» + «Karen Trujillo», «Neuropsicóloga · Cancún», «Cédula 11009616» y la web. Teléfono y WhatsApp solo en la bio y el copy. La voz termina antes: la duración del video es el fin de la última palabra + 2.1 s (el audio se rellena con silencio, `-af apad` en `render.cjs`) para que el cierre se lea unos 3 s; el último subtítulo se apaga 0.4 s después de la última palabra.
- Siguen vigentes la instrucción obligatoria (abajo, puntos 1–10) y los elementos nuevos en cada video: el estilo se comparte, pero el contenido de las tarjetas y de los diagramas cambia según el tema.


## Instrucción obligatoria (Eduardo, 27 nov 2026) — aplicarla en cada video
1. Propón una acción visual por bloque y después arma la animación.
2. Usa como máximo cuatro palabras por escena, aparte de los subtítulos.
3. Convierte las ideas en acciones y dibuja las analogías del guion tal cual, de forma literal.
4. Muestra las magnitudes con escala, enfoca lo importante y conserva elementos entre escenas para que se vea cómo se van transformando.
5. Sincroniza cada acción clave con la palabra que le corresponde y deja una imagen final clara en cada escena.

Para gráficos (HyperFrames, Remotion o la plantilla GSAP):
6. Define primero la duración en cuadros/tiempo, el fps y el formato del lienzo antes de escribir el código.
7. Respeta márgenes y zonas seguras para que los gráficos y el micro-copy no choquen con subtítulos ni bordes del encuadre.
8. Usa curvas de movimiento suaves y naturales, evitando cortes bruscos o efectos innecesarios que distraigan del dato o la idea central.
9. Estructura cada escena de forma modular y limpia para que sea fácil retocar tiempos, tamaños o textos después.
10. **Elementos nuevos en cada video** (Eduardo, 27 nov 2026): dibuja elementos gráficos nuevos para que el video no se parezca a los anteriores. Revisa la lista corta «Elementos ya usados» (completa en `hooks-usados.md`) y no repitas sus dibujos ni metáforas principales; solo se comparten el estilo (fondo, colores, trazo, rótulos, subtítulos) y el aviso final. Al guardar, agrega a la lista los elementos del video nuevo.

## Elementos ya usados (no repetir)
Resumen: los dibujos y metáforas principales de cada hook. Lista completa en `hooks-usados.md` (leerla solo si hay duda de que algo ya se usó).

- **001:** hoja de respuestas con checks, reloj, cabeza con bombilla, barra de avance → camino con banderín, engranajes Comprender/Atención/Memoria/Organización, señal de alerta …
- **002:** burbujas de regaño que caen, tarjetas de instrucciones (juguetes, zapatos, mochila), pelota, estrellas en zigzag y nube de lluvia …
- **003:** estrellitas de travesura, cartas boca abajo numeradas sobre una mesa, fila de cartas chicas, dos niños con burbujas que se interrumpen, boleto de turno …
- **004:** pantalla dividida monitor/cuaderno con relojes de arena, control de videojuego, monedas «+10» y trofeo, niño con gorra y pupilas que se mueven, silla vacía, mariposa …
- **005:** hoja de «Tarea» que se arruga en bola y se alisa con carita feliz, reloj digital que corre (4:00→6:30, 0:20→1:45), lágrimas, estallido «!!», lápiz partido …
- **006:** contador de clics y palitos de conteo, mensajes «Guarda tus juguetes» que se apagan, cubos ABC/carrito/patito con círculos punteados, escritorio con cuadernos …
- **007:** tarjeta «2 + 3 =» con respuesta 5 y palomita, hoja de examen con borrador y «?», niño con globo de diálogo, pizarra de tiza (sol, nube, flecha) …
- **008:** documento «Tarea · Cuaderno» con cursor y contador de palabras, cronómetro 00:00→41:00, notificación «Ya, empieza la tarea», registro «Lo que pasa» con «↻ Se repite» …
- **009:** fichas «Niño A»/«Niño B» con avatar y etiqueta «∞ Autismo» (hilo de todo el video), llave «Mismo diagnóstico → Mismo espectro», rasgos en filas (habla mucho …
- **010:** ficha «Juego compartido» con tres niños y pelotas, ficha «Tu hijo» con cinco carritos de tamaños distintos (hilo: revueltos → fila → por tamaño → vuelven al final) …
- **011:** escenario con cortina que se abre y silueta de niño (hilo: vuelve abierta y a color), tres pistas con «?» (conversación, calendario, estrella) …
- **012:** mapa «La reunión» (cuatro niños unidos, el niño con una flecha que se detiene en «?», adulto «Cerca de ti»; hilo: vuelve con el camino verde ✓) …
- **013:** fila de cuatro siluetas iguales de la que sale tu hijo a color (línea punteada de igualdad), etiquetas Jugar/Hablar/Relacionarse …
- **014:** mapa de navegación (escuela → casa) con señal «!» y desvío rojo, estallido «!» y «¿Por qué?» (hilo: vuelve con el camino verde y «Tranquilidad») …
- **015:** ojos grandes con pupilas, sello «¿Descarta autismo?» que se parte, caras «Evita mirar»/«Mira directo» con «✕ Descartado», cuatro señales con foco …
- **016:** medallones (oídos tapados, torre de bloques con ↻, niño solo) con lupa y «?», mapa de líneas de colores hacia Autismo/Desarrollo/Experiencias/Necesidades …
- **017:** contador de edad 10→30 con regla, cuatro tarjetas de dificultades (agenda, reloj, lista, llave), comillas «Distraído/Desorganizado/Flojo» …
- **018:** lista «Hoy quiero» con casillas vacías, arco del sol a la luna con noche, «Culpa», tres perillas (Iniciar detenida, Organizar, Atención) con barra de motivación …
- **019:** barras «Lo que disfrutas» 5 h vs «Trabajo» 10 min con reloj que gira, documento con pestañas que distraen, mezclador de cuatro deslizadores con barra «Atención» …
- **020:** línea de 14 días con zona verde/roja, bandera «Entrega», «Empiezas» y «Mañana» que salta (hilo: vuelve con hitos verdes), medidor de presión con hojas apiladas …
- **021:** diploma «Inteligente» con rosetón y línea de atención que se dispersa, cuatro filas talento → «pero» → fallo, radar de seis ejes (capacidad alta, ejecutivas bajas) …
- **022:** silueta que corre con «?», cuatro ventanas con cursor y avisos, «Por fuera / Por dentro» con garabato, tres tubos de ensayo (Atención, Hiperactividad, Impulsividad) …
- **023:** agenda del día con barra «Día», nota «Otra cosa…», avisos que tapan, «¿Por dónde iba?», tres pelotas que se malabarean (una cae), barras Tarea/Esfuerzo …
- **024:** calendario de hojas «Mañana» que se arrancan, tabla de hábitos semanal que se rompe y vuelve a cero, cuatro mosaicos de funciones ejecutivas, barras Disciplina/Resultado …
- **025:** mosaico de 16 piezas (hilo: una pieza → cuatro cuartos Historia/Síntomas/Vida cotidiana/Otras condiciones que se unen), señales con «?» …
- **026:** teléfono con cuestionario de casillas, «Resultado alto» y «¿Diagnóstico?», tres controles (Distracción, Impulsividad, Organización) que se llenan …
- **027:** pila de hojas «Pruebas» y expediente «Evaluación», tendedero (Motivo, Antecedentes, Hoy) con Casa/Escuela/Trabajo, caja de herramientas de seis piezas …
- **028:** cuatro carpetas de colores, cinco filas con escalas distintas (casillas, onda, alto, escalones, secuencia), tarjetas CONNERS-3/BRIEF-2/CPT-3/WISC-V …
- **029:** licuadora con ondas y niño que se tapa los oídos, filas Fiesta/Prendas/Multitudes, globos «¿Exagerado?»/«Muy intenso», cuatro vasos que se desbordan …
- **030:** temporizador, «¡A cenar!», mosaico Jugar/Cenar con barrera, tres razones, tres perfiles, escalones Anticipar/Rutinas/Qué sigue con el niño que sube …

## Especificación (bloque `CFG` al inicio de la línea de tiempo)
- Lienzo 1080×1920 (9:16), 30 fps; duración = fin de la última palabra de `words.json` + 2.1 s (cierre con datos; desde el 008, el 001 usó +0.1 s). Audio: `voz.mp3` de la carpeta (receta de voz: guion con CTA hablado, Eleven v3, 1.10x).
- Zonas seguras: gráficos en x 60–1020 y en el escenario (`#stage`, página y 300–1250). Subtítulos en y 1290–1440, nada gráfico ahí.
- Curvas: entradas `back.out(1.35)`, movimientos `power3.inOut`, salidas `power2.in`; sin elásticos.
- Micro-copy: ≤4 palabras por momento visual. Excepción: el aviso final «Este video orienta y no diagnostica.» + web.

## Estilo
- Fondo degradado lavanda `#C6BCE2` → rosa `#F9DEE3`, dos círculos tenues en las esquinas.
- Subtítulos palabra por palabra con los tiempos reales de `words.json`: placas ciruela, Maven Pro 58, clave en lavanda; grupos de ≤3 palabras que cortan en signo o pausa >0.45 s.
- Dibujos a dos tintas (contorno ciruela 6 px, rellenos arena, rosa, blanco), filtro `#rough`; rótulos tipo calcomanía arena.
- Enfoque: lo secundario se desenfoca (`filter: blur`) y baja opacidad mientras lo importante actúa.

## Estructura del código
- Una función por escena (`escena1()`…`escenaN()`), cada una con un comentario arriba: **Acción**, **Persisten/se transforman** e **Imagen final**.
- `at('frase', desfase, n-ésima)` da el segundo exacto de la palabra en la voz; todos los picos de movimiento usan `at()`.
- Utilidades: `POP` (entrar), `OUT` (salir), `MV` (mover), `FROM` (desde-hasta), `SPIN` (girar).

## Ejemplo de transformaciones (001)
Hoja de respuestas → tarea · barra de avance → camino · bombilla → engranaje «Comprender» → viaja al niño · niño → hoja de evaluación · chips «Fortalezas/Dificultades» → piezas del rompecabezas · rompecabezas → burbuja de comentarios. Escala: «Memoria» y «Organización» son engranajes chicos; «TDAH» es un círculo chico dentro de «Distracción».

## Pasos (`SK=.claude/skills/videos-karen`, trabajo en el scratchpad)
1. Escribir la tabla de acciones por bloque (instrucción, punto 1) con elementos nuevos (punto 10) y mostrarla antes del código.
2. `bash $SK/scripts/nuevo-hook.sh <trabajo> "docs/hooks-virales/fuentes/NNN"` (plantilla + voz + `words.js`).
3. Reescribir objetos (`D`, `O(...)`), rótulos y las funciones de escena en `index.html`.
4. `bash $SK/scripts/previa-hook.sh <trabajo> --hoja` y revisar todas las `hoja_N.png` (un cuadro por segundo).
5. `previa-hook.sh <trabajo>` con `run_in_background` → `SendUserFile` de `previa-720.mp4`.
6. **Portada** (aprobada con el 001): editar `<trabajo>/portada.html` (viene de la plantilla) con el estilo de los gráficos: fondo lavanda→rosa, etiqueta ciruela arriba (y 250), gancho en Outfit 112 con la segunda parte en calcomanía arena girada, y abajo el dibujo clave del video (y 850–1600) con ≤2 rótulos. `bash $SK/scripts/portada.sh html <trabajo>` → revisar `portada.png` → `SendUserFile`.
7. Aprobados previa y portada: `bash $SK/scripts/final-hook.sh <trabajo> "docs/hooks-virales/fuentes/NNN" "<carpeta del mes>"`. Hace el **bucle** (el aviso final se funde 0.5 s en la portada) y pone la portada como **primer cuadro**; guarda `video.mp4`, `portada.png` y `graficos/` (index.html, words.js, portada.html; sin gsap ni fuentes). Revisar el cierre y mandar `loop-720.mp4`.

## Revisión
- **Nada vacío:** nunca >1 s con un solo objeto o un lado vacío.
- **Nada encimado:** rótulos, íconos y subtítulos no se tocan; la ✗ va aparte del texto; ≥20 px entre objetos.
- **Pivotes:** los grupos SVG giran y escalan desde su centro (`transformOrigin:'50% 50%'`); las barras desde la izquierda.
- **Corte limpio:** cada escena sale antes de que entre la siguiente.
- El aviso «Este video orienta y no diagnostica.» y la web cierran los últimos ≈1.5 s.
- **Bucle:** el último cuadro es la portada (igual que el primero); nada debe animarse en los últimos 0.5 s del HTML.
