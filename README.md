# Videos de Karen Trujillo

Videos de marca personal de la neuropsicóloga clínica Karen Trujillo (Cancún) para Instagram, TikTok, YouTube Shorts y Facebook. Repo privado. Eduardo dirige y Karen aprueba.

## Cómo está ordenado

| En la raíz | Qué es |
|---|---|
| `10-26 Octubre/`, `11-26 Noviembre/`, `12-26 Diciembre/` | Los videos, cada uno en `NN - Nombre/` con `video.mp4`, `portada.png` y `copy.md`. `NN` es el orden de subida dentro del mes (desde 01). |
| `docs/` | Documentación (índice en `docs/README.md`), `historia.md` (incluye pendientes y plan de 30 días), `costos-elevenlabs.md` y `hooks-virales/` (fuentes de cada hook en `fuentes/NNN/`: guion, voz, tiempos y gráficos; referencias y plantilla). |
| `editor-ia/` | Flujo de referencias: `referencias/con-cara/` y `referencias/sin-cara/` (mp4 de estilo) y `brutos/` (grabaciones de Karen, fuera de Git). Ver `editor-ia/LEEME.md`. |
| `calendario.md` | Fecha y estado de cada video y el orden de publicación de los hooks. El `#` es el ID fijo de cada video (01 a 40; hooks 001 a 040). |
| `parte.md` | Lo decidido, lo que falta y lo que no se toca. |
| `index.html` y `data.json` | Página del calendario y sus datos. |
| `CLAUDE.md` | Instrucciones y preferencias de Eduardo y Karen. |
| `.claude/skills/` | Skills `guiones-karen`, `videos-karen` (con todos los scripts) y `parte`. |

## Calendario y estado

- **Hecho** no es **Publicado**; Publicado solo lo marcan Karen o Eduardo.
- Desde el 29 nov 2026 se publican como máximo 2 videos al día. Los hooks 001 a 030 salen del 29 nov al 14 dic en el orden de la sección «Orden de publicación de los hooks virales» de `calendario.md` (temas alternados, sin repetir tema seguido).
- `calendario.py ordenar` renumera las carpetas desde 01 en cada mes; `guardar.sh` lo corre solo.

## Copy

Un solo texto largo para Instagram, Facebook, TikTok y YouTube; solo cambia el título de YouTube (60 caracteres o menos). Cada `copy.md` incluye hashtags generales, SEO, GEO y AEO y el aviso «Este video orienta y no diagnostica.». Los hooks 001 a 030 ya tienen copy.

## Hooks virales

Videos sin Karen: voz clonada, gráficos a pantalla completa, textos de 40 px o más, leyenda fija y cierre con sus datos. Receta, elementos ya usados y scripts en `.claude/skills/videos-karen/references/hooks-virales.md`.

## Página de calendario

`index.html` es la agenda de videos (mes, video del día con su copy, reproductor y descarga). Lee `data.json`, que genera `python3 -I .claude/skills/videos-karen/scripts/exportar_web.py` desde `calendario.md` y cada `copy.md`; `guardar.sh` lo corre solo. Tiene `noindex`. En línea: `https://jeal1498.github.io/PWA-KT-Videos/` (Settings → Pages → Deploy from a branch → `main` / root).

## Reglas

- Clínico: orienta, no diagnostica; nunca decir que algo «cura».
- Ningún archivo de más de 95 MB.
- Drive: nunca usar `list_recent_files` (trae documentos de pacientes).
