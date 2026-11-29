# Memoria del repo

Datos medidos que conviene recordar entre sesiones. Una sección por tema; actualizar cuando cambien.

## Costo de ElevenLabs (medido el 29 nov 2026)

- Plan Starter: 39,781 créditos por ciclo; renueva el 12 de cada mes. La API muestra US$6, pero la banca de Eduardo cobra **US$7** al mes.
- Los hooks virales 001 a 030 (voces del 27 nov, 32 generaciones) gastaron 14,152 créditos: **~470 por video** (~440 por generación).
- Alcanza para **~84 videos por ciclo**. Los créditos no se acumulan al mes siguiente.
- Costo con US$7: ~US$0.083 por video. En MXN a $18: ~$1.50 por video y ~$126 al mes (a $17: $1.42; a $20: $1.67). Tipo de cambio exacto de su banco: desconocido.
- Para estimar un lote: videos × ~470 créditos. La velocidad 1.10x (`atempo`) no gasta créditos.
- Para volver a medir: `GET /v1/user/subscription` y `/v1/history` en `api.elevenlabs.io`.
