# -*- coding: utf-8 -*-
"""Genera las imágenes de vista previa (WhatsApp, Instagram, Google) 1200×630 en JPG."""
import os
from PIL import Image, ImageDraw, ImageFont
W, H = 1200, 630
RAIZ = os.path.join(os.path.dirname(__file__), '..')
def _f(sz, it=False):
    for f in ('georgiai.ttf' if it else 'georgia.ttf', 'times.ttf'):
        try: return ImageFont.truetype('C:/Windows/Fonts/' + f, sz)
        except Exception: pass
    return ImageFont.load_default()
def _cover(im):
    r = max(W / im.width, H / im.height); im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2; return im.crop((x, y, x + W, y + H))
def og(src, nombre, titulo, sub, centro=False):
    destino = os.path.join(RAIZ, 'assets', 'img', f'og-{nombre}.jpg')
    im = _cover(Image.open(os.path.join(RAIZ, 'assets', 'img', f'{src}.webp')).convert('RGB')).convert('RGBA')
    g = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(g)
    for y in range(H): d.line([(0, y), (W, y)], fill=(11, 9, 9, int(235 * max(0, (y - H * .45) / (H * .55)) ** 1.4)))
    im = Image.alpha_composite(im, g); d = ImageDraw.Draw(im)
    if centro:
        d.text((W // 2, H - 96), titulo, font=_f(46, True), fill=(239, 217, 154, 255), anchor='mm'); d.text((W // 2, H - 48), sub, font=_f(26), fill=(255, 255, 255, 230), anchor='mm')
    else:
        logo = Image.open(os.path.join(RAIZ, 'assets', 'img', 'logo.webp')).convert('RGBA').resize((150, 150), Image.LANCZOS)
        im.alpha_composite(logo, (48, H - 184)); d = ImageDraw.Draw(im)
        d.text((226, H - 150), titulo, font=_f(54, True), fill=(239, 217, 154, 255)); d.text((228, H - 82), sub, font=_f(27), fill=(255, 255, 255, 230))
    im.convert('RGB').save(destino, quality=82, optimize=True)
def generar(familias):
    og('v1-pared', 'inicio', 'The Brows Studio BabyDoll', 'Cejas · Uñas · Piel · Santa Cruz de Tenerife', True)
    for f in familias: og(f['hero'], f['slug'], f['nombre'], 'The Brows Studio BabyDoll · Reserva online')
