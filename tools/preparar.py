"""Prepara imágenes: Booksy (perfil público), Google, Instagram y la demo anterior -> assets/img (webp)."""
import os, glob, shutil
from PIL import Image, ImageOps
import numpy as np
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
P = lambda *a: os.path.join(R, *a)
SCR = 'C:/Users/sefir/AppData/Local/Temp/claude/s/398165012017/scratchpad/'
ARCH = os.path.join(R, '..', 'archivo-babydoll')
OLD = os.path.join(R, '..', 'demo-babydoll', 'assets', 'img')
out = P('assets', 'img'); os.makedirs(out, exist_ok=True)
def save(im, name, w=1300, q=78):
    im = ImageOps.exif_transpose(im).convert('RGB')
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(os.path.join(out, name + '.webp'), 'WEBP', quality=q, method=6)
bk = open(SCR + 'bk_order.txt').read().split('\n')
for i, f in enumerate(bk):
    if i == 6: continue
    save(Image.open(SCR + f), f'bk-{i:02d}', 1200 if i else 1400)
for i, f in enumerate(sorted(glob.glob(ARCH + '/google/*.webp')), 0): save(Image.open(f), f'g-{i:02d}', 1200)
igs = open(SCR + 'ig_order.txt').read().split('\n')
for i, f in enumerate(igs): save(Image.open(f), f'ig-{i:02d}', 900)
# TikTok portadas (avif) si se pueden leer
for i, f in enumerate(sorted(glob.glob(ARCH + '/tiktok/*'))):
    try: save(Image.open(f), f'tt-{i}', 700)
    except Exception as e: print('tt', e)
# imágenes de la demo anterior que sirven (pared, rótulo, etc.)
for n in ['pared', 'pared-vertical', 'rotulo', 'fachada', 'recepcion', 'adriana', 'adriana-trabajo', 'estudio-amplio', 'rincon-estudio', 'mirada', 'brows-resultado', 'proceso-cejas', 'gelx-noir', 'manos-dorado', 'pies-acabado']:
    p = os.path.join(OLD, n + '.webp')
    if os.path.exists(p): shutil.copy(p, os.path.join(out, 'v1-' + n + '.webp'))
# logo con transparencia (quita el fondo negro por luminancia)
lg = Image.open(os.path.join(OLD, 'logo.webp')).convert('RGB'); a = np.asarray(lg).astype(float) / 255
al = np.clip(a.max(axis=2) * 1.25 - .06, 0, 1)
rgb = np.where(al[..., None] > 0.02, a / np.maximum(al[..., None], .02), 0).clip(0, 1)
rgba = np.dstack([rgb, al]); Image.fromarray((rgba * 255).astype('uint8'), 'RGBA').save(os.path.join(out, 'logo.png'))
Image.fromarray((rgba * 255).astype('uint8'), 'RGBA').save(os.path.join(out, 'logo.webp'), 'WEBP', quality=90, lossless=False)
Image.fromarray((rgba * 255).astype('uint8'), 'RGBA').resize((64, 64), Image.LANCZOS).save(os.path.join(out, 'favicon.png'))
# antes / después: separa los compuestos por la costura central
def parte(i, name):
    im = ImageOps.exif_transpose(Image.open(SCR + bk[i])).convert('RGB')
    g = np.asarray(im.convert('L')).astype(float); W = g.shape[1]
    lo, hi = int(W * .4), int(W * .6)
    d = np.abs(np.diff(g[:, lo:hi], axis=1)).mean(axis=0); x = lo + int(d.argmax()) + 1
    for n, box in (('antes', (0, 0, x, im.height)), ('despues', (x, 0, W, im.height))):
        save(im.crop(box), f'ad-{name}-{n}', 900)
    print('ad', name, 'costura', x, 'de', W)
for i, n in [(33, 'a'), (66, 'b'), (44, 'c'), (45, 'd'), (56, 'e')]: parte(i, n)
# ladrillo oscuro para fondos (recorte de la pared)
w = Image.open(os.path.join(OLD, 'pared.webp')).convert('RGB'); w.crop((1040, 0, 1450, 816)).save(os.path.join(out, 'ladrillo.webp'), 'WEBP', quality=72)  # (versión final espejada: ver nota en LEEME)
print(len(os.listdir(out)), 'archivos', sum(os.path.getsize(os.path.join(out, f)) for f in os.listdir(out)) // 1024, 'KB')
