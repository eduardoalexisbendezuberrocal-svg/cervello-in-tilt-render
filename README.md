# Cervello in Tilt · render en GPU

Renderiza el reel de la escalera mecánica en alta calidad (1080×1920) en un servidor con GPU
y monta el video final con voz y subtítulos.

En la terminal del servidor:

```bash
git clone https://github.com/eduardoalexisbendezuberrocal-svg/cervello-in-tilt-render && bash cervello-in-tilt-render/render.sh
```

Para Cycles (más realista, unas 3-5 veces más lento): `bash cervello-in-tilt-render/render.sh cycles`

Si se corta, vuelve a lanzar `bash cervello-in-tilt-render/render.sh`: sigue desde el último fotograma.
Al terminar aparece `reel-hq.mp4`. Descárgalo y borra el servidor.
