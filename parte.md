# PARTE · 29 nov 2026

El detalle por video y por hook (hasta el 29 nov) está en `docs/historia.md`, sección «Parte detallado».

## ✓ Decidido
- **Videos con cara (aprobado el 36, 12 nov):** subtítulos palabra por palabra con rebote, gráficos arriba y Karen abajo, animación por bloques (máx. 4 palabras, analogías literales), sin silencios, color grading natural. Herramientas: `recortar.py`, `color.sh` + `assets/karen.cube`, `grade.py`, `scopes.py`, ejemplo `plantillas/con-cara/video36-bloques.py`. Rótulo con cédula en y≈620 para no tapar los ojos.
- **Hechos y guardados:** video 42 «Sin anticipo no agendo» (sin cara, voz en off sin CTA, aprobado el 10 dic; se sube mié 16 dic; en la voz se escribe «ajendo» para que suene bien «agendo»), videos 36 a 39 (aprobados por Karen) y 41 «Cobran la terapia si no voy» (vie 4 dic; 100 % gráfico, sin voz, aprobado el 15 nov; **está en la rama `ccr-5d2398ee-dcl86a`, falta pasarlo a `main`**).
- **Copy único:** mismo texto largo para Instagram, Facebook, TikTok y descripción de YouTube; solo cambia el título de YouTube (≤60 caracteres). Cada `copy.md` lleva SEO, GEO y AEO. Los copys de los hooks 001 a 030 están escritos; falta que Karen los revise.
- **Hooks virales (voz en off, Karen sin cara):** guiones en tercera persona, 40 carpetas en `docs/hooks-virales/fuentes/` (001 a 040). Voces 001 a 030 aprobadas (voz clonada, Eleven v3, CTA hablado, 1.10x con `atempo`). Gráficos, portada y video en bucle hechos y guardados del 001 al 030 (001–007 ilustrados; 008 en adelante con el estilo de referencias, textos ≥40 px, leyenda fija y cierre con datos de Karen).
- **ElevenLabs:** plan Starter (39,781 créditos); costo y consumo medido en `docs/costos-elevenlabs.md`.
- **Estructura (28–29 nov):** carpetas por mes de subida, numeradas desde 01 en cada mes (`10-26 Octubre/`, `11-26 Noviembre/`, `12-26 Diciembre/`; el # del calendario es el ID fijo); `editor-ia/` con `referencias/con-cara/`, `referencias/sin-cara/` y `brutos/` (fuera de Git).
- **Calendario:** máx. 2 videos al día; hooks 001 a 030 del 29 nov al 14 dic en el orden de `calendario.md`; 031 a 040 entran con su video.
- Todo cambio a `parte.md` se guarda directo en `main` (Karen).

## … Falta
- Karen tiene que grabar el 40 (Cambios de rutina): no vino en Drive. Después: estilo del 36, fecha con `calendario.py` y `guardar.sh`.
- Karen confirma en el `copy.md` del 41: horas de aviso para cancelar, si deja «Netflix» y la cédula en el primer cuadro. Pasar el 41 a `main`.
- Hooks 031 a 040: generar la voz cuando haya créditos (Starter no alcanzó); comparar la duración de `voz.mp3` con el fin de `words.json` (en 023 y 025 había ≈1.4 s de desfase) y corregir con una transcripción nueva si pasa; después, los gráficos. Con 1.10x, 25 de las 30 voces pasan de 60 s: decidir si se recortan guiones.
- Referencias con cara: Eduardo pasa de 3 a 5 mp4 para `editor-ia/referencias/con-cara/` (hoy vacía).

- Siguiente ID de video: 43 (el 41 existe en su rama); hooks 031 a 040 ya tienen ID. Abiertos viejos: el «Por confirmar con Karen» de cada `copy.md`, sonido de marca sin aprobar y exportar a 1:1 y 16:9.

## ✗ No tocar
- Diagnosticar o decir que algo «cura»: el contenido orienta, no diagnostica.
- `list_recent_files` de Drive: trae documentos de pacientes.
- Marcar «Publicado»: solo Karen o Eduardo.
