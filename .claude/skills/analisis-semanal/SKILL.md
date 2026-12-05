---
name: analisis-semanal
description: Flujo semanal de Karen Trujillo basado en métricas. Analiza sus cuentas (TikTok e Instagram) con Windsor, busca tendencias del sector, propone 12 ideas de video con su dato, elige 3 y deja los guiones listos para que Karen apruebe. Úsala cuando Eduardo diga «análisis semanal», «Lote AUTOPILOTO» o pida videos «basados en mis estadísticas/métricas» para Karen. Los guiones los escribe `guiones-karen` y la producción es de `videos-karen`.
---

# Análisis semanal (Karen Trujillo)
Basado en el flujo «Lote AUTOPILOTO» de Checa (guía de AI Colega, 4 dic 2026), adaptado a la cuenta de Karen. Respuestas cortas, en español, directas. Eduardo (masculino) dirige; **Karen (femenino) aprueba.** Hora: **Cancún (UTC−5)**.

## Reglas propias de Karen (mandan sobre la guía)
- **Clínico:** orienta, no diagnostica; nunca decir que algo «cura» ni diagnosticar por video.
- **Aprueba Karen:** el «dale» es de ella («Aprobado» o «Continúa» después de ver el material). Nada se programa ni publica antes.
- **Tamaño del lote:** **3 videos** para empezar a medir. Calendario: máx. 2 al día, sin dos del mismo tema en días seguidos, intercalado sin cara / con ella.
- **Drive:** nunca `list_recent_files` (trae documentos de pacientes).
- Producción, carpetas y guardado: skills `videos-karen` y `guiones-karen`, `guardar.sh`, `calendario.py`. Al terminar actualizar `calendario.md`, `data.json` y `parte.md`.

## Pasos
1. **Métricas** con Windsor (`get_connectors` → `get_fields` → `get_data`) en **TikTok (`tiktok_organic`) e Instagram (`instagram`)**: vistas, likes, comentarios, compartidos, guardados, retención y seguidores nuevos por video; qué temas, ganchos y formatos funcionan. El historial de prueba es de 30 días. Las horas de audiencia pueden venir en UTC: confirmar con Karen en TikTok Studio / Instagram.
   - **Estado al 5 dic 2026:** en Windsor solo está conectada la cuenta de Checa (TikTok). **Antes del paso 1, conectar las cuentas de Karen** (TikTok e Instagram) con `get_connector_connect_info`; si no se puede, pedir capturas de las estadísticas.
2. **Tendencias** (WebSearch): qué se habla esta semana de TDAH, autismo y crianza en México. Usar fuentes confiables y recientes.
3. **12 ideas** de 20–30 s: gancho (promesa o problema, nunca «contratar a Karen»), por qué funcionará (con el dato de sus métricas) y el dato. Público: madres y padres de niños de 5 a 17 años y adultos que sospechan TDAH (`PRODUCT.md` del portafolio). Tono: clínico, confiable, cálido.
4. **Elegir 3** y escribir los guiones con `guiones-karen` (gancho 0–2 s, 3 pasos o datos en frases cortas, cierre con pregunta). No repetir un video ya hecho.
5. **PARAR:** mostrar a Karen y Eduardo las 12 ideas, las 3 elegidas y los guiones, con el motivo de cada una. **No producir hasta su «Aprobado».**
6. Con la aprobación: producir con `videos-karen` (portada, `copy.md` con SEO, GEO y AEO), revisar y mandar el lote terminado para la segunda aprobación de Karen. Revisar siempre cifras, nombres y datos clínicos antes.
7. **Cada semana:** leer métricas, decir qué 2 videos funcionaron mejor y por qué, crear versiones con otros ángulos y comparar con la semana anterior. Con menos de 7 días de datos por video, decir que las conclusiones son orientativas.

## Publicar
Windsor `create_video_post` publica al instante, exige un `video_url` de dominio verificado y deja el post privado hasta que TikTok apruebe la app: **no sirve para programar.** Se sube a mano con el programador de TikTok Studio o Instagram. «Publicado» lo marcan Karen o Eduardo.

## No
- Claves (ElevenLabs, Windsor) en el repo.
- Publicar o programar sin la aprobación de Karen.
- Diagnosticar o prometer resultados clínicos.
