#!/bin/bash
# Portadas de los videos de Karen (las portadas con foto siguen en portada.py).
#   portada.sh html <trabajo> [portada.html]            saca portada.png (1080x1920) del HTML con Playwright (v2 sin cara y hooks)
#   portada.sh primer-cuadro <video.mp4> <portada.png|jpg> <salida.mp4>
#       pone la portada como primer cuadro (0.2 s) para que TikTok, Instagram, YouTube Shorts y Facebook la tomen de portada;
#       toma los cuadros por segundo del video, así que sirve con el video ligero y con el master.
set -e
M="$1"; shift
case "$M" in
html)
  W="$(realpath "$1")"; H="$(realpath "${2:-$W/portada.html}")"
  node -e "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+process.argv[1]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:process.argv[2]});await b.close();})()" "$H" "$W/portada.png"
  echo "portada → $W/portada.png" ;;
primer-cuadro)
  V="$1"; P="$2"; O="$3"
  FPS=$(ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 "$V")
  ffmpeg -y -loglevel error -loop 1 -framerate "$FPS" -t 0.2 -i "$P" -f lavfi -t 0.2 -i anullsrc=r=48000:cl=stereo -i "$V" \
    -filter_complex "[0:v]scale=1080:1920,format=yuv420p,setsar=1[a];[2:v]format=yuv420p,setsar=1[b];[1:a]aresample=48000[s];[2:a]aresample=48000,aformat=channel_layouts=stereo[v2];[a][s][b][v2]concat=n=2:v=1:a=1[v][au]" \
    -map "[v]" -map "[au]" -r "$FPS" -c:v libx264 -preset medium -crf 18 -c:a aac -b:a 192k -movflags +faststart "$O" ;;
*) echo "uso: portada.sh html <trabajo> [html] | portada.sh primer-cuadro <video> <portada> <salida>"; exit 1 ;;
esac
