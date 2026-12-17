# Cervello in Tilt · render en GPU

Renderiza en alta calidad (1080×1920) los reels 05 a 12 en un servidor con GPU
y monta cada video con voz y subtítulos.

En la terminal del servidor:

```bash
git clone https://github.com/eduardoalexisbendezuberrocal-svg/cervello-in-tilt-render && bash cervello-in-tilt-render/render.sh
```

- Solo algunos reels: `ONLY="05 06" bash cervello-in-tilt-render/render.sh`
- Cycles (más realista, más lento): `bash cervello-in-tilt-render/render.sh cycles`
- Si se corta, vuelve a lanzar `bash cervello-in-tilt-render/render.sh`: sigue donde iba.

Al terminar aparecen los archivos `reel-NN-...-hq.mp4`. Descárgalos y borra el servidor.
