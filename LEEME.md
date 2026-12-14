# The Brows Studio BabyDoll · web v2

Web estática (HTML/CSS/JS, sin dependencias). Abrir `index.html` o servir la carpeta:

```
python -m http.server 8123 --bind 127.0.0.1
```

## Qué incluye
- **Intro**: la pared de ladrillo con el rótulo iluminado, travelling hacia el logo, polvo dorado y destello de salida (una vez por sesión; botón «Entrar»).
- **Portada en movimiento**: columnas de fotos que suben y bajan, marquesinas doradas y cinta de fotos.
- **Cajón de reserva** (estilo Bustamante): cada botón «Reservar» añade ese servicio exacto; «Ver horas» abre el calendario de Booksy con el tratamiento principal ya seleccionado (`?do=open-widget&variantId=…`). Con varios servicios avisa de cuáles marcar en la misma pantalla y ofrece el mismo pedido por WhatsApp. `?reservar=<id>` en cualquier URL lo abre con ese servicio.
- **16 páginas**: inicio, 6 familias (cejas, pestañas, manos-y-unas, pedicura, faciales, micropigmentacion), servicios, reservar, antes-y-despues, sobre-adriana, galeria, diario (redes), formacion, cuidados, contacto.
- Cada familia: intro ampliada, ficha, guía «elige según tu caso», 41 tratamientos con descripción detallada, proceso, para quién es, galería, vídeo, cuidados antes/después y FAQ (con JSON-LD).
- **Redes integradas**: destacados con visor propio (7 círculos), rejilla de Instagram, 15 TikToks y 8 reels que se reproducen bajo demanda con el reproductor oficial, enlaces a Instagram, TikTok, Google y WhatsApp en menú, carril lateral y barra móvil.
- Horario real de Booksy con estado «abierto ahora» (hora de Canarias).

## Regenerar
```
python -X utf8 tools/preparar.py     # imágenes (necesita Pillow y numpy)
python -X utf8 tools/construir.py    # genera los .html
```
Contenido editable en `tools/contenido.py` y `tools/construir.py`; catálogo y variantes de Booksy en `data/`.

## Fuentes
Booksy (carta, horarios, 145 opiniones, fotos del perfil público), Google (20 fotos), Instagram (38 imágenes), TikTok (15 enlaces) y la demo anterior (`../demo-babydoll`, intacta).

## Pendiente / a confirmar
- Vídeos propios (MP4) de Instagram/TikTok y el contenido completo de los destacados: requieren sesión o exportación del perfil. Mientras tanto se usan los reproductores oficiales y un visor con fotos del tema.
- Antes/después: los comparadores usan las imágenes partidas publicadas en Booksy (piel). Falta material de pares verificados de cejas, uñas y labios.
- Texto de reseñas: Booksy no lo expone públicamente; se muestran la valoración (5,0 · 145) y enlaces.
- Precios y duraciones: carta pública de Booksy; algunos servicios no publican duración.
