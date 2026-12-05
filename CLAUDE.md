# Videos de Karen Trujillo (marca personal)

Repo privado con los videos de Karen Trujillo, neuropsicóloga clínica en Cancún (TDAH y autismo). La web y la marca (`DESIGN.md`, `PRODUCT.md`, `docs/marca/`) viven en `jeal1498/Portfolio-Karen-Trujillo`.

- **Trato:** respuestas cortas, en español. Eduardo (masculino) dirige; Karen (femenino) aprueba. Sus preferencias están en la sección «Preferencias» de este archivo: agregar en una línea lo nuevo que pidan.
- **Análisis semanal (5 dic 2026):** frase «Análisis semanal» → skill `analisis-semanal` (métricas con Windsor en TikTok e Instagram, 12 ideas, 3 guiones; para y espera el «Aprobado» de Karen). Lote de 3 videos para empezar.
- **Skills:** `guiones-karen` escribe los guiones y `videos-karen` los produce y guarda. El flujo es por lote con dos aprobaciones de Karen: guiones juntos y lote terminado.
- **Estado:** `parte.md` (decidido, falta, pendiente y siguiente ID: leerlo al empezar y actualizarlo al terminar cada conversación; todo cambio a `parte.md` se guarda directo en `main`; skill `parte`: «/parte» lo actualiza desde la conversación y «lee el parte» solo lo lee), y `calendario.md` (fechas). «Hecho» no es «Publicado»; «Publicado» solo lo marcan Karen o Eduardo.
- **Carpetas:** por mes de subida, `MM-AA Mes/NN - Nombre/` (ej. `10-26 Octubre/01 - …`; `NN` = orden de subida dentro del mes, desde 01; el # del `calendario.md` es el ID fijo del video; los hooks virales con fecha van igual, con número de 3 cifras; las fuentes de los hooks (guion, voz, tiempos y gráficos) van en `docs/hooks-virales/fuentes/NNN/`; `guardar.sh` coloca y renumera solo con `calendario.py destino` y `ordenar`) con `video.mp4` (portada como primer cuadro), `portada.png`, `copy.md` y `guion.md`. Las pruebas se mandan con `SendUserFile` desde el scratchpad y no se commitean.
- **Git:** `git pull` antes de trabajar. Lo aprobado se guarda con `guardar.sh` en un solo commit y push a `main` (o a la rama de la sesión, si se asignó una). Ningún archivo de más de 95 MB.
- **Clínico:** orienta, no diagnostica. Nunca decir que algo «cura» ni diagnosticar por video.
- **Drive:** nunca usar `list_recent_files` (trae documentos de pacientes).
- **Datos medidos** (costo de ElevenLabs, etc.): `docs/costos-elevenlabs.md`; agregar ahí lo nuevo que convenga recordar.
- **Referencias:** `editor-ia/` (leer `LEEME.md`): antes de producir, leer `referencias/con-cara/` o `referencias/sin-cara/` según el tipo y decir en una línea qué se toma; las nuevas las pasa Eduardo como mp4. Los brutos de Karen no van a Git.
- **Historia:** decisiones y lecciones anteriores en `docs/historia.md`; índice en `docs/README.md`.

## Preferencias de Eduardo y Karen

Solo lo vigente, una línea por preferencia. La historia completa está en `docs/historia.md`.

### Trato
- Directo y sin introducciones; tablas cuando se compara algo. Eduardo en masculino y Karen en femenino.
- «Aprobado» o «Continúa» = aprobación. Si una opción es ambigua, tomar la lectura literal y decirlo. «Opción 2» = la segunda que se listó. Un «Aprobado» escrito antes de mostrar algo no cuenta.
- Si rechaza algo («dame algo nuevo»), rehacerlo con otra idea, no con retoques; ante la duda, preguntar con `AskUserQuestion`.
- No volver a preguntar por el repo de Checa (descartado el 30 oct 2026).

### Flujo
- Por lote: Karen aprueba los guiones juntos y después el lote terminado (desde el 30 oct 2026).
- Al guardar, actualizar sin que lo pidan: calendario, página (`data.json`) y `parte.md`.
- Si avisan «se sube hoy», poner esa fecha en `calendario.md`.
- Calendario intercalado (Karen): un día video sin cara, al siguiente uno con ella. Nunca dos del mismo tema en días seguidos.
- Primer lote (26 a 28): Karen aprobó guiones y lote con un «aprobado» general; las pruebas van en 720p y se revisan en la página privada con «aprobado / cambios» por video.
- Domingos: se sube video como cualquier día (30 oct 2026).
- Pruebas de video en 720p (el visor no abre los de 70 a 90 MB).

### Gusto
- Receta v2 aprobada por Karen: guion nuevo, su voz clonada en Eleven v3 con pocos tags y silencios recortados, animación a dos tintas y personaje solo donde suma. No volver a proponer estilos ni voces.
- Retención: gancho fuerte, algo nuevo en pantalla cada 3 a 5 s, pasos numerados, cierre que repite los pasos y pregunta a la audiencia.
- Portadas: ganchos de ≤25 caracteres que llamen la atención. Con foto, sonrisa con boca cerrada o mirada serena a cámara, nunca hablando. Si rechaza, 3 opciones nuevas en una hoja.
- Videos con Karen: que se la vea; escenas ≤30 % y ≥3 s de ella entre escenas.
- Videos con cara (aprobado el 36, 12 nov 2026): subtítulos palabra por palabra con rebote, gráficos arriba y Karen abajo, animación por bloques (máx. 4 palabras, analogías literales), sin silencios y con color grading natural (sin viñeta ni saturación). Revisar cuadro por cuadro antes de entregar.
- Copy único (12 nov, Karen): el mismo texto largo para Instagram, Facebook, TikTok y descripción de YouTube; solo cambia el título de YouTube (≤60 caracteres, SEO). Incluir SEO, GEO y AEO.
- Hooks virales (sin Karen; receta y reglas completas en `videos-karen/references/hooks-virales.md`): distribución de `PLANTILLA-DISTRIBUCION.md`, fondo lavanda-rosa y subtítulos del 36; gráficos a pantalla completa con la instrucción de Eduardo (acciones por bloque, ≤4 palabras, analogías literales, escala, persistencia, sincronía, zonas seguras, escenas modulares); elementos gráficos nuevos en cada video; desde el 008 v2, estilo de `editor-ia/referencias/sin-cara/` (cuadrícula, línea de tiempo, tarjetas tipo app, hilo continuo; plantilla en `plantillas/hooks/`); ningún texto menor a 40 px (rótulos ≥34); leyenda fija «Neuropsicóloga Karen Trujillo» y cierre con nombre, especialidad, cédula 11009616 y web, sin avatar.
