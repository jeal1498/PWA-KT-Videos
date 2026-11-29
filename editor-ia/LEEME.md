# Editor IA (Karen)

Flujo de referencias, adaptado del método de un video de referencia de otro creador. Karen tiene dos tipos de video y cada uno tiene sus referencias.

| Carpeta | Qué va |
|---|---|
| `referencias/con-cara/` | De 3 a 5 mp4 de videos donde sale la persona y hay gráficos de apoyo, más el README con qué tomamos. |
| `referencias/sin-cara/` | Hooks virales: voz en off y gráficos a pantalla completa (ref-1 y ref-2). |
| `brutos/` | Grabaciones de Karen sin editar. **No van a Git**; se pasan por el chat o Drive. |

No hay `Exportados/`: el video final va en `MM-AA Mes/NN - Nombre/`. La marca vive en `jeal1498/Portfolio-Karen-Trujillo`.

## Flujo
1. Antes de producir, Claude lee `referencias/<tipo>/` y dice en una línea qué toma del video. **Inspírate, no copies**: no se copian personajes, marcas ni textos.
2. **Con cara:** bruto de Karen → FFmpeg corta silencios → Whisper da subtítulos palabra por palabra → gráficos arriba y Karen abajo. Reglas en `.claude/skills/videos-karen/references/con-cara.md`.
3. **Sin cara:** guion aprobado → voz ElevenLabs → `plantilla-hooks/`. Reglas en `.claude/skills/videos-karen/references/hooks-virales.md`.
4. Cada video guardado cita su referencia en la fila del README.
5. Las referencias nuevas las pasa Eduardo como mp4 (yt-dlp no llega desde el entorno).

## Agregar una referencia
1. Copiar el mp4 a `referencias/<tipo>/` con nombre corto (`tema-autor.mp4`).
2. Agregar su fila al README de esa carpeta: qué es, qué tomamos y videos hechos con ella.
3. El mp4 se commitea una sola vez (máx. 95 MB).
