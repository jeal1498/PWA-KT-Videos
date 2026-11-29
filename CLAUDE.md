# Videos de Karen Trujillo (marca personal)

Repo privado con los videos de Karen Trujillo, neuropsicóloga clínica en Cancún (TDAH y autismo). La web y la marca (`DESIGN.md`, `PRODUCT.md`, `docs/marca/`) viven en `jeal1498/Portfolio-Karen-Trujillo`.

- **Trato:** respuestas cortas, en español. Eduardo (masculino) dirige; Karen (femenino) aprueba. Sus preferencias están en la sección «Preferencias» de este archivo: agregar en una línea lo nuevo que pidan.
- **Skills:** `guiones-karen` escribe los guiones y `videos-karen` los produce y guarda. El flujo es por lote con dos aprobaciones de Karen: guiones juntos y lote terminado.
- **Estado:** `parte.md` (decidido, falta y pendiente: leerlo al empezar y actualizarlo al terminar cada conversación; todo cambio a `parte.md` se guarda directo en `main`; skill `parte`: «/parte» lo actualiza desde la conversación y «lee el parte» solo lo lee), `docs/pendientes.md` (qué falta) y `calendario.md` (fechas). «Hecho» no es «Publicado»; «Publicado» solo lo marcan Karen o Eduardo.
- **Carpetas:** por mes de subida, `MM-AA Mes/NN - Nombre/` (ej. `10-26 Octubre/01 - …`; `NN` = orden de subida dentro del mes, desde 01; el # del `calendario.md` es el ID fijo del video; los hooks virales con fecha van igual, con número de 3 cifras; las fuentes de los hooks (guion, voz, tiempos y gráficos) van en `docs/hooks-virales/fuentes/NNN/`) con `video.mp4` (portada como primer cuadro), `portada.png`, `copy.md` y `guion.md`. Las pruebas se mandan con `SendUserFile` desde el scratchpad y no se commitean.
- **Git:** `git pull` antes de trabajar. Lo aprobado se guarda con `guardar.sh` en un solo commit y push a `main` (o a la rama de la sesión, si se asignó una). Ningún archivo de más de 95 MB.
- **Clínico:** orienta, no diagnostica. Nunca decir que algo «cura» ni diagnosticar por video.
- **Drive:** nunca usar `list_recent_files` (trae documentos de pacientes).
- **Memoria:** datos medidos (costo de ElevenLabs, etc.) en `memory.md`; agregar ahí lo nuevo que convenga recordar; todo cambio a `memory.md` se guarda directo en `main`.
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
- Al guardar, actualizar sin que lo pidan: calendario, página (`data.json`) y `docs/pendientes.md`.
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
- Cada cambio a `parte.md` se commitea y sube directo a `main`, aunque la sesión tenga otra rama (Karen, 12 nov 2026).
- Copy único (12 nov, Karen): el mismo texto largo para Instagram, Facebook, TikTok y descripción de YouTube; solo cambia el título de YouTube (≤60 caracteres, SEO). Incluir SEO, GEO y AEO.
- Hooks virales (14 nov 2026): distribución de `PLANTILLA-DISTRIBUCION.md`, fondo degradado lavanda-rosa, subtítulos del 36 y nada vacío ni encimado; receta en `videos-karen/references/hooks-virales.md`. Sin video de Karen, solo previa.
- Hooks virales (27 nov 2026, 001 v4 aprobado): sin Karen, gráficos a pantalla completa y la instrucción de Eduardo para cada video (acciones por bloque, ≤4 palabras, analogías literales, escala, persistencia, sincronía, zonas seguras, escenas modulares); en `references/hooks-virales.md`.
- Hooks virales (27 nov 2026): cada video lleva elementos gráficos nuevos; no repetir dibujos ni metáforas de los anteriores (lista en `references/hooks-virales.md`).
- Hooks virales (27 nov 2026, Eduardo): desde el 008 v2, todos los hooks usan el estilo de los videos de referencia (`editor-ia/referencias/sin-cara/`): cuadrícula, línea de tiempo con pasos numerados, subtítulo arriba con palabra clave resaltada, tarjetas tipo app e hilo continuo. Receta en `references/hooks-virales.md` y plantilla en `plantilla-hooks/`.
- Hooks virales (28 nov 2026, Eduardo): textos grandes, ninguno menor a 40 px (rótulos ≥34): se ven en TikTok/Reels/Shorts por adultos que pueden usar lentes. Regla en `references/hooks-virales.md`.
- Hooks virales (28 nov 2026, Eduardo): leyenda fija «Neuropsicóloga Karen Trujillo» durante el video y cierre de texto con nombre, especialidad, cédula 11009616 y web, sin avatar; aplicado del 008 al 011 y a los siguientes (receta en `references/hooks-virales.md`).
- Carpetas (28 nov 2026, Eduardo): cada video va dentro de su mes de subida, `MM-AA Mes/NN - Nombre/` (hooks virales incluidos); `guardar.sh` lo hace solo con `calendario.py destino`.
- Carpetas (28 nov 2026, Eduardo): el número de cada carpeta empieza en 01 en cada mes (orden de subida); el # del calendario es el ID fijo. `calendario.py ordenar` lo renumera y `guardar.sh` lo corre solo.
