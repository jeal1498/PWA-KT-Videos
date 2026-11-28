# Videos de Karen Trujillo

Videos de marca personal de la neuropsicóloga clínica Karen Trujillo (Cancún) para Instagram, TikTok, YouTube Shorts y Facebook. Repo privado. Eduardo dirige y Karen aprueba.

## Cómo está ordenado

Cada video vive en la carpeta de su mes de subida: `MM-AA Mes/NN - Nombre/`.

| Carpeta | Contenido |
|---|---|
| `10-26 Octubre/`, `11-26 Noviembre/`, `12-26 Diciembre/` | Todos los videos con fecha de subida, incluidos los hooks virales 001 a 030 (número de 3 cifras). |
| `hooks virales/` | Hooks 031 a 040 (aún sin video ni fecha), `_referencias/` y `PLANTILLA-DISTRIBUCION.md`. |
| `docs/` | Documentación (índice en `docs/README.md`), historia, lotes y `calendario-hooks.md`. |
| `web/` e `index.html` | Página del calendario y sus datos. |
| `scripts/` | `exportar_web.py`. |
| `.claude/skills/` | Skills `guiones-karen`, `videos-karen` y `parte`. |

Dentro de cada carpeta de video: `video.mp4` (con la portada como primer cuadro), `portada.png`, `copy.md` y `guion.md`. Los hooks traen además `voz.mp3`, `words.json` y `graficos/`. `NN` es el orden de subida dentro del mes (desde 01); el `#` de `calendario.md` es el ID fijo de cada video (los hooks, 001 a 040), que no cambia. `calendario.py ordenar` renumera las carpetas.

## Calendario y estado

- `calendario.md`: fecha de subida y estado de cada video. **Hecho** no es **Publicado**; Publicado solo lo marcan Karen o Eduardo.
- Desde el 29 nov 2026 se publican como máximo 2 videos al día. Los hooks 001 a 030 salen del 29 nov al 14 dic, en el orden de `docs/calendario-hooks.md` (temas alternados, sin repetir tema seguido).
- `tabla-publicacion.md`: enlace de descarga y copy listo para pegar.
- `parte.md`: lo decidido, lo que falta y lo que no se toca. `docs/pendientes.md`: qué falta.

## Copy

Un solo texto largo para Instagram, Facebook, TikTok y YouTube; solo cambia el título de YouTube (60 caracteres o menos). Cada `copy.md` incluye hashtags generales, SEO, GEO y AEO, y el aviso «Este video orienta y no diagnostica.». Los hooks 001 a 030 ya tienen copy.

## Hooks virales

Videos sin Karen: voz clonada, gráficos a pantalla completa, textos de 40 px o más, leyenda fija y cierre con sus datos. La receta, la lista de elementos ya usados y los scripts están en `.claude/skills/videos-karen/references/hooks-virales.md`.

## Skills

`.claude/skills/guiones-karen` (guiones), `.claude/skills/videos-karen` (producción y guardado con `guardar.sh`, que crea la carpeta del mes según la fecha) y `.claude/skills/parte` (`/parte` actualiza `parte.md`).

## Página de calendario

`index.html` es la agenda de videos (mes, video del día con su copy, reproductor y descarga). Lee `web/data.json`, que genera `python3 -I scripts/exportar_web.py` desde `calendario.md` y cada `copy.md`; `guardar.sh` lo corre solo. Tiene `noindex`. En línea: `https://jeal1498.github.io/PWA-KT-Videos/` (Settings → Pages → Deploy from a branch → `main` / root).

## Reglas

- Clínico: orienta, no diagnostica; nunca decir que algo «cura».
- Ningún archivo de más de 95 MB.
- Drive: nunca usar `list_recent_files` (trae documentos de pacientes).
