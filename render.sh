#!/bin/bash
# Cervello in Tilt - render en GPU de varios reels seguidos.
#   bash render.sh                 -> todos los reels (EEVEE)
#   ONLY="05 06" bash render.sh    -> solo esos reels
#   bash render.sh cycles          -> Cycles (más realista, más lento)
# Si se corta, vuelve a lanzar el mismo comando: sigue donde iba.
MODE=${1:-eevee}
HERE=$(cd "$(dirname "$0")" && pwd)
START=$(pwd)
SUDO=""; [ "$(id -u)" != 0 ] && SUDO="sudo -E"
export DEBIAN_FRONTEND=noninteractive
PY=/tmp/bv/bin/python
echo "== Instalando programas (unos 5-10 min)"
$SUDO apt-get update -qq && $SUDO apt-get install -y -qq curl unzip ffmpeg libegl1 libgl1 libxkbcommon0 libsm6 libxi6 libxrender1 libxxf86vm1 libxfixes3 libgomp1 >/dev/null || { echo "ERROR instalando programas"; exit 1; }
command -v uv >/dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh >/dev/null
export PATH="$HOME/.local/bin:$PATH"
[ -x $PY ] || { uv venv -q -p 3.11 /tmp/bv && uv pip install -q -p $PY "bpy==5.0.1" numpy; } || { echo "ERROR instalando Blender"; exit 1; }
EXT=$HOME/.config/blender/5.0/extensions/user_default/mpfb
DATA=$HOME/.config/blender/5.0/extensions/.user/user_default/mpfb/data
if [ ! -f "$EXT/blender_manifest.toml" ]; then
  mkdir -p "$EXT" && curl -sL -o /tmp/mpfb.zip "https://extensions.blender.org/download/sha256:c075b3e9b94b8e5556a5f03f4653602d02ea306de08126e8f55ed6dee28a2dad/add-on-mpfb-v2.0.18.zip" && unzip -qo /tmp/mpfb.zip -d "$EXT"
fi
if [ ! -d "$DATA/clothes" ]; then
  echo "== Descargando personajes MPFB (unos 300 MB)"
  mkdir -p "$DATA" && curl -sL -o /tmp/sys.zip https://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip && unzip -qo /tmp/sys.zip -d "$DATA"
fi
cp "$HERE/common/female_casualsuit02_diffuse_sin_logo.png" "$DATA/clothes/female_casualsuit02/female_casualsuit02_diffuse.png"
nvidia-smi --query-gpu=name --format=csv,noheader 2>/dev/null || echo "ATENCION: no veo la tarjeta grafica"
ENG="";  [ "$MODE" = cycles ] && ENG="--cycles"
[ -f /tmp/reels_engine ] && ENG=$(cat /tmp/reels_engine)
for R in "$HERE"/reels/*/; do
  N=$(basename "$R"); NUM=${N%%-*}
  if [ -n "$ONLY" ] && ! echo " $ONLY " | grep -q " $NUM "; then continue; fi
  OUT="$START/reel-$N-hq.mp4"; [ -f "$OUT" ] && { echo "== $N ya hecho"; continue; }
  if [ "$NUM" = 05 ]; then W=/tmp/w5; mkdir -p /tmp/work && cp "$R/human.py" /tmp/work/; else W=/tmp/reels/$N; fi
  mkdir -p "$W/frames"; cp -n "$R"* "$W/" 2>/dev/null; cp "$HERE/common/rend_hq.py" "$W/"; cd "$W"
  NF=$($PY -c "import json;print(int(json.load(open('timing.json'))['dur']*24))"); [ -n "$NF_MAX" ] && NF=$NF_MAX
  echo "== Reel $N: preparando escena"
  build(){ rm -f scene.blend; $PY scene.py --hq $1 ${PCT:+--pct $PCT} --save "$W/scene.blend" > build.log 2>&1; [ -f scene.blend ]; }
  if [ ! -f scene.blend ]; then build "$ENG" || { echo "ERROR preparando $N, manda captura:"; tail -25 build.log; continue; }; fi
  if [ ! -f frames/f0001.png ]; then
    $PY rend_hq.py --frames 1-1 > render.log 2>&1
    if [ ! -f frames/f0001.png ] && [ -z "$ENG" ]; then
      echo "   EEVEE no funciona en este servidor, cambio a Cycles"; ENG="--cycles"; echo "$ENG" > /tmp/reels_engine
      build "$ENG" && $PY rend_hq.py --frames 1-1 >> render.log 2>&1
    fi
    [ -f frames/f0001.png ] || { echo "ERROR renderizando $N, manda captura:"; tail -25 render.log; exit 1; }
  fi
  echo "   renderizando $NF fotogramas"
  tries=0
  while :; do
    first=1; while [ $first -le $NF ] && [ -f frames/f$(printf %04d $first).png ]; do first=$((first+1)); done
    [ $first -gt $NF ] && break
    tries=$((tries+1)); [ $tries -gt 200 ] && { echo "ERROR: demasiados fallos en $N"; break; }
    $PY rend_hq.py --frames $first-$NF >> render.log 2>&1 &
    P=$!; while kill -0 $P 2>/dev/null; do sleep 60; echo "   $N: $(ls frames | wc -l) / $NF"; done
  done
  echo "   montando video"
  ffmpeg -y -loglevel error -framerate 24 -i frames/f%04d.png -i audio.m4a -vf "scale=1080:1920:flags=lanczos,ass=subs.ass" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 44100 -shortest -movflags +faststart "$OUT" && echo "== LISTO: $(basename $OUT)"
  cd "$START"
done
echo ""
echo "TERMINADO. Descarga los videos reel-*-hq.mp4 (lista de la izquierda) y luego BORRA el servidor en Hostinger."
