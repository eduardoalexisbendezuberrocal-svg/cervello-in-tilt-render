#!/bin/bash
# Cervello in Tilt - reel "saluto" en GPU.  Uso:  bash render.sh  (EEVEE)   |   bash render.sh cycles
MODE=${1:-eevee}
HERE=$(cd "$(dirname "$0")" && pwd)
START=$(pwd)
SUDO=""; [ "$(id -u)" != 0 ] && SUDO="sudo -E"
export DEBIAN_FRONTEND=noninteractive
echo "== 1/5 Instalando programas (unos 5 min)"
$SUDO apt-get update -qq && $SUDO apt-get install -y -qq curl unzip ffmpeg libegl1 libgl1 libxkbcommon0 libsm6 libxi6 libxrender1 libxxf86vm1 libxfixes3 libgomp1 >/dev/null || { echo "ERROR instalando programas"; exit 1; }
command -v uv >/dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh >/dev/null
export PATH="$HOME/.local/bin:$PATH"
[ -x /tmp/bv/bin/python ] || { uv venv -q -p 3.11 /tmp/bv && uv pip install -q -p /tmp/bv/bin/python "bpy==5.0.1" numpy; } || { echo "ERROR instalando Blender"; exit 1; }
echo "== 2/5 Descargando personajes MPFB (unos 300 MB)"
EXT=$HOME/.config/blender/5.0/extensions/user_default/mpfb
DATA=$HOME/.config/blender/5.0/extensions/.user/user_default/mpfb/data
if [ ! -f "$EXT/blender_manifest.toml" ]; then
  mkdir -p "$EXT" && curl -sL -o /tmp/mpfb.zip "https://extensions.blender.org/download/sha256:c075b3e9b94b8e5556a5f03f4653602d02ea306de08126e8f55ed6dee28a2dad/add-on-mpfb-v2.0.18.zip" && unzip -qo /tmp/mpfb.zip -d "$EXT"
fi
if [ ! -d "$DATA/clothes" ]; then
  mkdir -p "$DATA" && curl -sL -o /tmp/sys.zip https://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip && unzip -qo /tmp/sys.zip -d "$DATA"
fi
cp "$HERE/files/female_casualsuit02_diffuse_sin_logo.png" "$DATA/clothes/female_casualsuit02/female_casualsuit02_diffuse.png"
mkdir -p /tmp/w5/frames /tmp/work && cp "$HERE/files/human.py" /tmp/work/ && cp "$HERE/files/"* /tmp/w5/
cd /tmp/w5
NF=$(/tmp/bv/bin/python -c "import json;print(int(json.load(open('timing.json'))['dur']*24))")
[ -n "$NF_MAX" ] && NF=$NF_MAX
nvidia-smi --query-gpu=name --format=csv,noheader 2>/dev/null || echo "ATENCION: no veo la tarjeta grafica"
build(){ echo "   preparando escena ($1)"; rm -f scene.blend; /tmp/bv/bin/python scene.py --hq $2 ${PCT:+--pct $PCT} --save /tmp/w5/scene.blend > build.log 2>&1; [ -f scene.blend ]; }
echo "== 3/5 Preparando la escena y probando 1 fotograma"
if [ ! -f scene.blend ]; then
  if [ "$MODE" = cycles ]; then build Cycles "--cycles" || { tail -30 build.log; exit 1; }
  else build EEVEE "" || { tail -30 build.log; exit 1; }; fi
fi
[ -f frames/f0001.png ] || /tmp/bv/bin/python rend_hq.py --frames 1-1 --out frames > render.log 2>&1
if [ ! -f frames/f0001.png ] && [ "$MODE" != cycles ]; then
  echo "EEVEE no arranca aqui, uso Cycles"; build Cycles "--cycles" || { tail -30 build.log; exit 1; }
  /tmp/bv/bin/python rend_hq.py --frames 1-1 --out frames >> render.log 2>&1
fi
[ -f frames/f0001.png ] || { echo "ERROR: manda una captura de esto:"; tail -30 render.log; exit 1; }
echo "== 4/5 Renderizando $NF fotogramas (si se corta, vuelve a lanzar el comando: sigue donde iba)"
for s in $(seq 1 12 $NF); do
  e=$((s+11)); [ $e -gt $NF ] && e=$NF
  for try in 1 2 3; do
    first=$s; while [ $first -le $e ] && [ -f frames/f$(printf %04d $first).png ]; do first=$((first+1)); done
    [ $first -gt $e ] && break
    /tmp/bv/bin/python rend_hq.py --frames $first-$e --out frames >> render.log 2>&1
  done
  echo "   $(ls frames | wc -l) / $NF"
done
echo "== 5/5 Montando el video con voz y subtitulos"
ffmpeg -y -loglevel error -framerate 24 -i frames/f%04d.png -i audio.m4a -vf "scale=1080:1920:flags=lanczos,ass=subs.ass" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 44100 -shortest -movflags +faststart "$START/reel-saluto-hq.mp4" || { echo "ERROR montando el video"; exit 1; }
echo ""
echo "LISTO: reel-saluto-hq.mp4 (en la lista de archivos de la izquierda). Descargalo y luego BORRA el servidor en Hostinger."
