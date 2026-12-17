#!/bin/bash
# Cervello in Tilt - render en GPU. Uso:  bash render.sh            (EEVEE, rápido)
#                                         bash render.sh cycles     (Cycles, más realista)
set -e
MODE=${1:-eevee}
HERE=$(cd "$(dirname "$0")" && pwd)
echo "== 1/5 Instalando programas (unos 5 min)"
export DEBIAN_FRONTEND=noninteractive
SUDO=""; [ "$(id -u)" != 0 ] && SUDO="sudo -E"
START=$(pwd)
$SUDO apt-get update -qq && $SUDO apt-get install -y -qq curl unzip ffmpeg fonts-inter libegl1 libgl1 libxkbcommon0 libsm6 libxi6 libxrender1 libxxf86vm1 libxfixes3 libgomp1 >/dev/null
command -v uv >/dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh >/dev/null
export PATH="$HOME/.local/bin:$PATH"
[ -x /tmp/bv/bin/python ] || { uv venv -q -p 3.11 /tmp/bv && uv pip install -q -p /tmp/bv/bin/python "bpy==5.0.1" numpy; }
echo "== 2/5 Descargando personajes MPFB (unos 300 MB)"
EXT=$HOME/.config/blender/5.0/extensions/user_default/mpfb
DATA=$HOME/.config/blender/5.0/extensions/.user/user_default/mpfb/data
if [ ! -d "$EXT" ]; then
  mkdir -p "$EXT" && curl -sL -o /tmp/mpfb.zip "https://extensions.blender.org/download/sha256:c075b3e9b94b8e5556a5f03f4653602d02ea306de08126e8f55ed6dee28a2dad/add-on-mpfb-v2.0.18.zip" && unzip -qo /tmp/mpfb.zip -d "$EXT"
fi
if [ ! -d "$DATA/clothes" ]; then
  mkdir -p "$DATA" && curl -sL -o /tmp/sys.zip https://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip && unzip -qo /tmp/sys.zip -d "$DATA"
fi
mkdir -p /tmp/s /tmp/work && cp "$HERE/files/human.py" /tmp/work/ && cp "$HERE/files/"* /tmp/s/
cd /tmp/s && mkdir -p frames
NF=$(/tmp/bv/bin/python -c "import json;print(int(json.load(open('timing.json'))['dur']*24))")
[ -n "$NF_MAX" ] && NF=$NF_MAX
EXTRA="--hq --samples 64 ${PCT:+--pct $PCT}"; [ "$MODE" = cycles ] && EXTRA="--hq --cycles --samples 128"
nvidia-smi --query-gpu=name --format=csv,noheader || echo "ATENCION: no veo la tarjeta grafica"
echo "== 3/5 Prueba con 1 fotograma"
/tmp/bv/bin/python scene.py $EXTRA --frames 1 --out frames > render.log 2>&1 || true
if [ ! -f frames/f0001.png ] && [ "$MODE" != cycles ]; then echo "EEVEE no arranca aqui, uso Cycles"; EXTRA="--hq --cycles --samples 128"; /tmp/bv/bin/python scene.py $EXTRA --frames 1 --out frames >> render.log 2>&1 || true; fi
[ -f frames/f0001.png ] || { echo "ERROR: mira /tmp/s/render.log"; tail -30 render.log; exit 1; }
echo "== 4/5 Renderizando $NF fotogramas (se puede cortar y volver a lanzar: sigue donde iba)"
for s in $(seq 1 60 $NF); do
  e=$((s+59)); [ $e -gt $NF ] && e=$NF
  first=$s; while [ $first -le $e ] && [ -f frames/f$(printf %04d $first).png ]; do first=$((first+1)); done
  [ $first -gt $e ] && continue
  /tmp/bv/bin/python scene.py $EXTRA --frames $first-$e --out frames >> render.log 2>&1 || true
  echo "   $(ls frames | wc -l) / $NF"
done
echo "== 5/5 Montando el video con voz y subtitulos"
ffmpeg -y -loglevel error -framerate 24 -i frames/f%04d.png -i audio.m4a -vf "subtitles=subs.ass" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $HOME/reel-hq.mp4
echo "LISTO: $HOME/reel-hq.mp4"
cp $HOME/reel-hq.mp4 "$START/" 2>/dev/null || true
echo ""
echo "Video listo: reel-hq.mp4 (en la lista de archivos de la izquierda). Descargalo y luego BORRA el servidor en Hostinger."
