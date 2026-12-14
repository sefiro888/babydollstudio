# Vídeos para BabyDoll: prompts y cómo usarlos

Sirve cualquier generador de imagen a vídeo (Veo, Kling, Runway, Luma, Hailuo…). Sube la foto como **primer fotograma** y pega el prompt. Pide siempre 16:9, 1080p y entre 5 y 8 segundos.

Importante: los generadores deforman el texto. Si el logo sale torcido, usa «movimiento bajo» o genera el clip sin tocar la pared y yo superpongo el logo real encima.

## 1. Portada principal: la pared con el logo (la que se usa ya)
Imagen de referencia: `referencia-pared-logo.jpg`

Prompt (español):
> Plano fijo cinematográfico de una pared de ladrillo gris oscuro con un letrero circular negro y dorado que dice "The Brows Studio BabyDoll", con luz cálida trasera. Cámara que avanza muy despacio hacia el letrero, con un ligero desenfoque de fondo. La luz del letrero respira suavemente, con pequeñas motas de polvo dorado flotando en el aire. Ambiente elegante, lujoso y sereno. El logo y las letras no cambian ni se deforman. Sin personas, sin texto añadido, sin cortes. Vídeo en bucle, 16:9, 8 segundos.

Prompt (inglés, suele funcionar mejor):
> Slow cinematic push-in on a dark grey brick wall with a round black-and-gold backlit sign reading "The Brows Studio BabyDoll". Warm halo light gently pulsing behind the sign, tiny golden dust particles drifting in the air, shallow depth of field, luxury beauty-studio mood. The sign and its lettering stay perfectly sharp and unchanged. No people, no added text, no cuts. Seamless loop, 16:9, 8 seconds, subtle motion only.

Prompt negativo (si el generador lo admite): texto deformado, letras nuevas, personas, cortes, parpadeos fuertes, cambio de color del logo.

## 2. Recepción con Adriana (más cercano y humano)
Imagen de referencia: `referencia-recepcion-adriana.jpg`

> Image to video: la mujer apoyada en el mostrador gira un poco la cabeza y sonríe con naturalidad, mientras la cámara se desplaza muy despacio hacia la derecha. Las varillas del difusor y el perrito dorado permanecen quietos. Luz suave y cálida, ambiente de estudio de belleza premium. Sin cambios en el rostro ni en el letrero. 16:9, 6 segundos.

## 3. Encendido del letrero (para la intro)
Imagen de referencia: `referencia-pared-logo.jpg`

> La pared de ladrillo empieza en penumbra y el letrero circular se enciende poco a poco con un halo cálido dorado, hasta quedar completamente iluminado. Cámara casi inmóvil, con un avance mínimo. 16:9, 5 segundos.

## Otras ideas
- **Manos y uñas:** primer plano de unas manos con Gel-X que giran bajo la luz (mejor con material real del estudio).
- **Hilo y cejas:** plano macro del hilo de algodón sobre la ceja. Mejor grabarlo de verdad con el móvil: un vídeo real de 10 segundos aporta más confianza que uno generado.
- **Recorrido del estudio:** 15–20 s con el móvil en vertical y horizontal: entrada, mostrador, camilla, detalles dorados.
- **Antes y después:** transición entre dos fotos reales de una clienta, con su permiso.

## Dónde poner el vídeo
Guárdalo como `portada.mp4` en `web-babydoll/assets/video/`. Ideal: H.264, 1920×1080, sin audio, menos de 8 MB. Cuando exista, la portada «Vídeo del estudio» aparece sola en el selector de portadas, con la foto de la pared como imagen mientras carga.
