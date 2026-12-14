# -*- coding: utf-8 -*-
"""Generador estático de la web de The Brows Studio BabyDoll.
Uso:  python -X utf8 tools/construir.py   -> escribe los .html en la carpeta del proyecto."""
import json, os, re, html, datetime, time
from urllib.parse import quote
from contenido import *

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
P = lambda *a: os.path.join(R, *a)
e = lambda s: html.escape(str(s), quote=True)
V = str(int(time.time()))

# ------------------------------------------------------------------ datos del negocio
BOOKSY = 'https://booksy.com/es-es/139839_the-brows-studio-babydoll_cejas-y-pestanas_70992_santa-cruz-de-tenerife'
WA = '34691760676'; TEL = '691 760 676'
DIR = 'Calle General Serrano, 43 · Local 3 · 38004 Santa Cruz de Tenerife'
IG = 'https://www.instagram.com/babydollstudio_/'; TK = 'https://www.tiktok.com/@babydollstudio_'
GOOGLE = 'https://share.google/SepKaThyfcqYltG2k'
GM = 'https://www.google.com/maps/search/?api=1&query=The+Brows+Studio+BabyDoll+Calle+General+Serrano+43+Santa+Cruz+de+Tenerife'
MAPA = 'https://maps.google.com/maps?q=Calle%20General%20Serrano%2043%2C%2038004%20Santa%20Cruz%20de%20Tenerife&z=17&output=embed'
HIGHLIGHT = 'https://www.instagram.com/stories/highlights/'
def wa(txt='¡Hola! Me gustaría información para reservar una cita en BabyDoll.'): return f'https://wa.me/{WA}?text={quote(txt)}'
HORARIO = [(1, 'Lunes', '10:00 – 13:00 · 13:30 – 17:00'), (2, 'Martes', '10:00 – 13:00 · 13:30 – 17:00'), (3, 'Miércoles', '10:00 – 13:00 · 13:30 – 17:00'),
           (4, 'Jueves', '10:00 – 13:00 · 13:30 – 17:00'), (5, 'Viernes', '10:00 – 13:00 · 13:30 – 17:00'), (6, 'Sábado', '10:00 – 14:00'), (0, 'Domingo', 'Cerrado')]

# ------------------------------------------------------------------ catálogo (Booksy)
variantes = json.load(open(P('data/variantes-booksy.json'), encoding='utf-8'))
GRUPOS, ITEMS = [], {}
for line in open(P('data/catalogo.txt'), encoding='utf-8-sig').read().splitlines():
    a, b, c, d, txt = line.split('|')
    if c.endswith('.webp'): GRUPOS.append(dict(id=a, titulo=b, items=[]))
    else:
        it = dict(id=a, titulo=b, precio=float(c), min=int(d) if d else 0, txt=txt, grupo=GRUPOS[-1]['id'], v=variantes[a])
        if a == 'valoracion-micro': it['precio'] = 0
        GRUPOS[-1]['items'].append(it); ITEMS[a] = it
GRUPO = {g['id']: g for g in GRUPOS}
def euros(n): return (f'{n:g}').replace('.', ',') + ' €'
def dur(m): return '' if not m else (f'{m // 60} h {m % 60} min'.replace(' 0 min', '') if m >= 60 else f'{m} min')
def img(n): return f'assets/img/{n}.webp'
def desde(fam):
    ps = [i['precio'] for g in fam['grupos'] for i in GRUPO[g]['items'] if i['precio'] > 0]
    return min(ps) if ps else 0
CARTA = [dict(k=i['id'], n=i['titulo'], p=i['precio'], d=i['min'], g=NOMBRE_GRUPO[i['grupo']], img=img(IMG_ITEM[i['id']]), v=i['v']) for g in GRUPOS for i in g['items']]
FAM = {f['slug']: f for f in FAMILIAS}
FAM_DE = {g: f for f in FAMILIAS for g in f['grupos']}
TOTAL = len(CARTA)

# ------------------------------------------------------------------ iconos
IC = {
 'cal': '<path d="M3 9h18M7 3v4M17 3v4M5 5h14a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z"/>', 'pin': '<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 'tel': '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>', 'cesta': '<path d="M5 8h14l-1.2 11a2 2 0 0 1-2 1.8H8.2a2 2 0 0 1-2-1.8L5 8zM9 8V6a3 3 0 0 1 6 0v2"/>',
 'flecha': '<path d="M5 12h14M13 6l6 6-6 6"/>', 'brillo': '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8zM19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z"/>',
 'hoja': '<path d="M5 19c0-9 6-14 15-14 0 9-5 15-14 15M5 19c3-4 6-6 10-8"/>', 'candado': '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 'metro': '<rect x="5" y="3" width="14" height="14" rx="4"/><path d="M8 21l2-4M16 21l-2-4M9 13h.01M15 13h.01M5 9h14"/>', 'tarjeta': '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/>',
 'ojo': '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>', 'corazon': '<path d="M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z"/>',
 'reloj': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>', 'escudo': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>', 'gota': '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/>',
 'play': '<path d="M7 4l13 8-13 8z" fill="currentColor"/>', 'camara': '<path d="M3 8h4l2-3h6l2 3h4v12H3z"/><circle cx="12" cy="13" r="4"/>',
}
def ico(n, cls=''): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="{cls}">{IC[n]}</svg>'
IG_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".9" fill="currentColor"/></svg>'
TK_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.6 5.8A4.3 4.3 0 0 1 15.5 3h-3.3v12.4a2.6 2.6 0 1 1-2.6-2.6c.3 0 .5 0 .8.1V9.5a6 6 0 1 0 5.1 5.9V9.1a7.6 7.6 0 0 0 4.5 1.4V7.2a4.4 4.4 0 0 1-3.4-1.4z"/></svg>'
WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5 0a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.5-.3z"/></svg>'
G_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.6 12.2c0-.7-.1-1.4-.2-2H12v3.8h5.4a4.6 4.6 0 0 1-2 3v2.5h3.2c1.9-1.7 3-4.3 3-7.3zM12 22c2.7 0 5-.9 6.6-2.4l-3.2-2.5c-.9.6-2 1-3.4 1-2.6 0-4.8-1.8-5.6-4.1H3.1v2.6A10 10 0 0 0 12 22zM6.4 14a6 6 0 0 1 0-3.9V7.5H3.1a10 10 0 0 0 0 9zM12 6c1.5 0 2.8.5 3.8 1.5l2.9-2.9A10 10 0 0 0 3.1 7.5L6.4 10C7.2 7.8 9.4 6 12 6z"/></svg>'
def redes_mini(cls='redes-mini'):
    its = [('ig', IG, IG_SVG, 'Instagram'), ('tk', TK, TK_SVG, 'TikTok'), ('wa', wa(), WA_SVG, 'WhatsApp'), ('gm', GOOGLE, G_SVG, 'Google')]
    return f'<div class="{cls}">' + ''.join(f'<a class="rc {k}" href="{u}" target="_blank" rel="noopener" aria-label="{n}" title="{n}">{s}</a>' for k, u, s, n in its) + '</div>'

# ------------------------------------------------------------------ destacados de Instagram (visor propio)
HIST = {
 'micro': dict(t='Micro', d='Diseño, mapeo y trabajos de micropigmentación de cejas y labios.', u=HIGHLIGHT + '17961737315953959/', im=['bk-15', 'bk-22', 'bk-18', 'bk-41', 'g-07', 'bk-24', 'bk-04']),
 'nails': dict(t='Nails', d='Manicura, semipermanente y extensiones Gel-X con diseños.', u=HIGHLIGHT + '18084371047676272/', im=['bk-12', 'bk-01', 'bk-38', 'bk-43', 'bk-48', 'bk-68', 'g-09']),
 'henna': dict(t='Henna Brows', d='Color temporal y sombreado para cejas con más definición.', u=HIGHLIGHT + '17999325749650217/', im=['bk-59', 'bk-37', 'bk-40', 'bk-21', 'bk-62']),
 'resenas': dict(t='Reseñas', d='Fotos y comentarios de clientas del estudio.', u=HIGHLIGHT + '18049055660247913/', im=['bk-07', 'bk-08', 'bk-03', 'bk-05']),
 'brows': dict(t='Brows', d='Diseño de cejas con hilo, de la primera visita al mantenimiento.', u=HIGHLIGHT + '18062379284458474/', im=['bk-36', 'bk-42', 'bk-34', 'bk-71', 'bk-22', 'bk-18']),
 'lift': dict(t='Lift Brows', d='Laminado de cejas: dirección, volumen y fijación.', u=HIGHLIGHT + '18073710337975578/', im=['bk-60', 'bk-28', 'bk-50', 'bk-46', 'bk-49']),
 'pedi': dict(t='Pedi', d='Pedicura tradicional, semipermanente y spa.', u=HIGHLIGHT + '18289808758271279/', im=['bk-53', 'bk-64', 'bk-16', 'bk-58', 'bk-57', 'bk-47']),
}
HISTORIAS_JS = {k: dict(t=h['t'], d=h['d'], u=h['u'], items=[img(i) for i in h['im']]) for k, h in HIST.items()}

# ------------------------------------------------------------------ plantilla
FUENTES = 'https://fonts.googleapis.com/css2?family=Pinyon+Script&display=swap'
BASE = ''
SITE = 'https://sefiro888.github.io/babydollstudio/'
def head(titulo, desc, og='assets/img/og-inicio.jpg', extra=''):
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0b0909">
<meta property="og:type" content="website"><meta property="og:locale" content="es_ES"><meta property="og:site_name" content="The Brows Studio BabyDoll">
<meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{SITE + og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="The Brows Studio BabyDoll · Santa Cruz de Tenerife"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE + og}">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="preload" href="assets/fonts/bodoni.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FUENTES}">
<link rel="stylesheet" href="assets/css/estilo.css?v={V}">
{extra}
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>'''

def nav(activo=''):
    mega = ''.join(f'<a href="{f["slug"]}.html"><img src="{img(f["hero"])}" alt="" loading="lazy" width="62" height="62"><span><b>{e(f["nombre"])}</b><small>{e(f["menu"])}</small></span></a>' for f in FAMILIAS)
    sub = ''.join(f'<a href="{f["slug"]}.html">{e(f["nombre"])}</a>' for f in FAMILIAS)
    A = lambda h, t: f'<a href="{h}" class="{"activo" if activo == h else ""}">{t}</a>'
    return f'''<header class="top">
 <div class="wrap barra">
  <a class="marca" href="index.html" aria-label="The Brows Studio BabyDoll, inicio"><img src="assets/img/logo.webp" alt="" width="68" height="68"><span><b>BABYDOLL</b><small>The Brows Studio</small></span></a>
  <nav class="menu" aria-label="Principal">
   <div class="desp"><button aria-haspopup="true">Tratamientos</button><div class="mega"><div class="mega-in">{mega}<a href="servicios.html" style="grid-column:1/-1;justify-content:center"><b style="font-size:.7rem;letter-spacing:.24em;text-transform:uppercase;font-family:var(--sans)">Ver los {TOTAL} servicios →</b></a></div></div></div>
   {A("antes-y-despues.html", "Resultados")}{A("sobre-adriana.html", "Adriana")}{A("galeria.html", "Galería")}{A("diario.html", "Redes")}{A("formacion.html", "Formación")}{A("contacto.html", "Contacto")}
  </nav>
  <div class="acciones">
   {redes_mini()}
   <a class="btn btn-oro" href="reservar.html">Reservar</a>
   <button class="cesta-btn" data-abrir-cesta aria-label="Ver tu cita">{ico("cesta")}<i>0</i></button>
   <button class="hamb" aria-label="Abrir menú"><span></span><span></span><span></span></button>
  </div>
 </div>
</header>
<div class="movil" aria-label="Menú móvil">
 <nav class="mv-links">
  <a href="index.html"><i>01</i>Inicio</a>
  <details><summary><i>02</i>Tratamientos</summary><div class="sub">{sub}<a href="servicios.html">Ver todos →</a></div></details>
  <a href="antes-y-despues.html"><i>03</i>Resultados</a><a href="sobre-adriana.html"><i>04</i>Adriana</a><a href="galeria.html"><i>05</i>Galería</a>
  <a href="diario.html"><i>06</i>Redes y vídeos</a><a href="formacion.html"><i>07</i>Formación</a><a href="contacto.html"><i>08</i>Contacto</a>
 </nav>
 <div class="mv-cta"><button class="btn btn-oro" data-abrir-cesta onclick="document.body.classList.remove('menu-abierto')">{ico("cal")} Reservar mi cita</button><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{WA_SVG} WhatsApp</a></div>
 <div class="mv-pie"><span class="estado"></span><span>{DIR}</span>{redes_mini("redes-mini mv-redes")}</div>
</div>
<main id="contenido">'''

def pie():
    srv = ''.join(f'<a href="{f["slug"]}.html">{e(f["nombre"])}</a>' for f in FAMILIAS)
    hor = ''.join(f'<tr data-d="{d}"><td>{n}</td><td>{h}</td></tr>' for d, n, h in HORARIO)
    cj = json.dumps(CARTA, ensure_ascii=False)
    return f'''</main>
<footer class="piew"><div class="wrap">
 <div class="cols">
  <div><img class="logo-pie" src="assets/img/logo.webp" alt="The Brows Studio BabyDoll" loading="lazy" width="150" height="150"><p style="max-width:34ch">Cejas, uñas, pedicura, faciales y micropigmentación en pleno centro de Santa Cruz de Tenerife. Donde el glamour se encuentra con la precisión.</p>{redes_mini()}</div>
  <div><h4>Tratamientos</h4>{srv}<a href="servicios.html">Carta completa</a></div>
  <div><h4>El estudio</h4><a href="reservar.html">Reservar cita</a><a href="sobre-adriana.html">Adriana</a><a href="antes-y-despues.html">Resultados</a><a href="galeria.html">Galería</a><a href="diario.html">Instagram y TikTok</a><a href="formacion.html">Formación Brows Masters</a><a href="cuidados.html">Cuidados</a><a href="contacto.html">Contacto</a></div>
  <div><h4>Visítanos</h4><p style="margin-bottom:.8rem;font-size:.9rem">{DIR}</p><a href="tel:+{WA}">{TEL}</a><a href="{GM}" target="_blank" rel="noopener">Cómo llegar ↗</a><table class="horario" style="margin-top:.6rem">{hor}</table></div>
 </div>
 <div class="gigante" aria-hidden="true">BabyDoll</div>
 <div class="legal"><span>© {datetime.date.today().year} The Brows Studio BabyDoll · Santa Cruz de Tenerife</span><span>Reservas gestionadas por Booksy · Precios orientativos: confirma el importe al reservar</span></div>
</div></footer>
{redes_mini("redes-mini carril")}
<div class="flotante"><a class="wa" href="{wa()}" target="_blank" rel="noopener" aria-label="Escribir por WhatsApp">{WA_SVG}</a><button class="btn btn-oro" data-abrir-cesta>{ico("cal")}<span>Reservar cita</span></button></div>
<nav class="barra-movil" aria-label="Accesos rápidos">
 <a href="servicios.html">{ico("brillo")}<span>Servicios</span></a>
 <a href="diario.html">{IG_SVG}<span>Redes</span></a>
 <button class="bm-reservar" data-abrir-cesta aria-label="Reservar cita"><span class="bm-aro">{ico("cal")}<i class="bm-num"></i></span><span>Reservar</span></button>
 <a href="{wa()}" target="_blank" rel="noopener">{WA_SVG}<span>WhatsApp</span></a>
 <button class="bm-info" aria-label="Información del estudio">{ico("pin")}<span>Info</span></button>
</nav>
<div class="hoja-info" role="dialog" aria-label="Información del estudio"><span class="tirador-hoja"></span>
 <div class="hi-cab"><img src="assets/img/logo.webp" alt=""><div><b>The Brows Studio BabyDoll</b><span class="hi-estado"></span></div><button class="hi-x" aria-label="Cerrar">×</button></div>
 <a class="hi-fila" href="{GM}" target="_blank" rel="noopener">{ico("pin")}<span><b>Calle General Serrano, 43 · Local 3</b><small>Santa Cruz de Tenerife · Cómo llegar</small></span></a>
 <a class="hi-fila" href="tel:+{WA}">{ico("tel")}<span><b>{TEL}</b><small>Llamar o escribir por WhatsApp</small></span></a>
 <a class="hi-fila" href="cuidados.html">{ico("hoja")}<span><b>Guía de cuidados</b><small>Antes y después de tu cita</small></span></a>
 <a class="hi-fila" href="antes-y-despues.html">{ico("brillo")}<span><b>Resultados</b><small>Trabajos reales del estudio</small></span></a>
 <div style="padding:1rem 0">{redes_mini("redes-mini mv-redes")}</div></div>
<div class="velo"></div>
<aside class="cajon" aria-label="Tu cita" role="dialog">
 <div class="c-cab"><div><small>Reserva online</small><h3>Tu cita en BabyDoll</h3></div><button class="x" aria-label="Cerrar">×</button></div>
 <div class="c-cuerpo">
  <div class="invitacion"><span class="script">Tu momento te espera</span><p>Elige tus tratamientos y pasa directamente al calendario con ellos ya seleccionados: solo te queda escoger día y hora.</p></div>
  <div class="pasos"><span>1 · Tratamientos</span><span>2 · Día y hora</span><span>3 · Confirmación</span></div>
  <div class="c-lista"></div>
  <div class="aviso-multi" hidden></div>
  <input class="buscador" type="search" placeholder="Añadir otro tratamiento… (p. ej. cejas, gel, facial)" aria-label="Buscar tratamiento">
  <div class="sugerencias"></div>
 </div>
 <div class="c-pie">
  <div class="c-fila"><div class="totales"><span class="t-dur">Total</span><b>0 €</b></div><button class="btn btn-oro ir-horas">{ico("cal")} Ver horas</button></div>
  <label class="primera"><input type="checkbox" id="primera-vez"> Es mi primera vez en BabyDoll</label><p class="primera-tip" hidden>¡Bienvenida! Llega 5 minutos antes, te explicamos todo paso a paso y resolvemos tus dudas antes de empezar.</p>
  <div class="c-extra"><a class="ir-wa" href="{wa()}" target="_blank" rel="noopener">{WA_SVG} o reserva por WhatsApp</a><span class="garantia">{ico("candado")} Agenda oficial en Booksy</span></div>
 </div>
</aside>
<div class="puente" aria-live="polite"><div><div class="aro-carga"><img src="assets/img/logo.webp" alt=""></div><p>Abriendo la agenda de BabyDoll…</p><small>Se abre en una pestaña nueva. Booksy carga primero su página y enseguida te abre el calendario de tu tratamiento: solo te queda elegir día y hora.</small><div class="puente-alt"><a class="btn btn-oro puente-link" target="_blank" rel="noopener">Abrir la agenda</a><button class="btn btn-linea puente-volver">Volver a la web</button></div><a class="puente-gracias" href="gracias.html">¿Ya has reservado? Mira qué hacer antes de tu cita →</a></div></div>
<div class="aviso-toast" role="status"></div>
<div class="lightbox" aria-modal="true" role="dialog"><img alt=""><button class="cerrar" aria-label="Cerrar">×</button><button class="ant" aria-label="Anterior">‹</button><button class="sig" aria-label="Siguiente">›</button></div>
<div class="visor" aria-modal="true" role="dialog"><div class="caja"><div class="barras"></div><div class="cab-h"><img src="assets/img/logo.webp" alt="" style="background:#000;object-fit:contain"><span>babydollstudio_ · <span class="t-h"></span></span></div><button class="cerrar" aria-label="Cerrar">×</button><div class="zona izq"></div><div class="zona der"></div><div class="pie-h"><p class="p-h"></p><a class="btn btn-oro l-h" href="#" target="_blank" rel="noopener" style="padding:.8em 1.4em">{IG_SVG} Ver el destacado en Instagram</a></div></div></div>
<script>window.BD={{booksy:{json.dumps(BOOKSY)},wa:"{WA}"}};window.CARTA={cj};window.HISTORIAS={json.dumps(HISTORIAS_JS, ensure_ascii=False)};</script>
<script src="assets/js/main.js?v={V}" defer></script>
</body>
</html>'''

# Marcas de agua: portadillas (dos dibujos dorados + divisor) que presentan una sección
PORTADILLAS = {
    'index.html': [(7, 'monograma', 'destellos'), (8, 'pluma', 'mano'), (11, 'marco', 'destellos'), (13, 'destellos', 'monograma')],
    'cejas.html': [(1, 'pluma', 'hilo'), (4, 'destellos', 'monograma')],
    'pestanas.html': [(1, 'ojo', 'destellos'), (4, 'hilo', 'rama')],
    'manos-y-unas.html': [(1, 'mano', 'destellos'), (4, 'rama', 'destellos')],
    'pedicura.html': [(1, 'pie', 'rama'), (4, 'destellos', 'pie')],
    'faciales.html': [(1, 'cara', 'rama'), (4, 'destellos', 'cara')],
    'micropigmentacion.html': [(1, 'labios', 'pluma'), (4, 'destellos', 'labios')],
    'servicios.html': [(2, 'calendario', 'destellos'), (3, 'monograma', 'destellos')],
    'reservar.html': [(2, 'calendario', 'destellos')],
    'antes-y-despues.html': [(1, 'marco', 'destellos'), (2, 'destellos', 'pluma')],
    'sobre-adriana.html': [(1, 'hilo', 'monograma'), (3, 'pluma', 'mano')],
    'galeria.html': [(1, 'marco', 'destellos'), (2, 'camara', 'destellos')],
    'diario.html': [(2, 'camara', 'destellos'), (3, 'destellos', 'camara')],
    'formacion.html': [(1, 'birrete', 'pluma'), (2, 'birrete', 'destellos')],
    'cuidados.html': [(1, 'rama', 'hilo')],
    'contacto.html': [(1, 'brujula', 'rama'), (2, 'destellos', 'monograma')],
}
import extras as X
def carpeta_html():
    hojas = [dict(image=img('bk-37'), title='Cejas', code='01', detail='Hilo · Henna · Lift', href='cejas.html', alt='Cejas diseñadas con hilo'),
             dict(image=img('bk-50'), title='Pestañas', code='02', detail='Lash Lift con tinte', href='pestanas.html', alt='Lash Lift'),
             dict(image=img('bk-12'), title='Manos y uñas', code='03', detail='Semipermanente · Gel-X', href='manos-y-unas.html', alt='Manicura'),
             dict(image=img('bk-54'), title='Faciales', code='04', detail='Limpieza · Peeling · Dermapen', href='faciales.html', alt='Tratamiento facial')]
    return f'''<section class="sec noir oscuro" id="portfolio"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">Portfolio</span><h2 class="titulo">Abre la <em>carpeta</em></h2><p class="lead">Cuatro mundos del estudio en un gesto. Pulsa la carpeta y elige el que te apetece.</p></div>
<div data-carpeta data-titulo="Portfolio" data-subtitulo="Trabajos reales del estudio" data-linea="Santa Cruz de Tenerife" data-pie="Adriana Navarrete" data-logo="{img('logo')}" data-abrir="Abrir carpeta" data-cerrar="Cerrar carpeta" data-hojas='{e(json.dumps(hojas, ensure_ascii=False))}'></div></div></section>
<script src="assets/js/carpeta.js?v={V}" defer></script>'''
INSERTAR = {
    'index.html': [('<section class="ladrillo sec oscuro" id="estudio">', lambda: X.quiz_html())],
    'servicios.html': [('<span class="eyebrow">De un vistazo', lambda: X.quiz_html()),
                       ('<section class="cta-final', lambda: X.glosario_html() + X.faq_general())],
    'cejas.html': [('<section class="sec" id="dudas">', lambda: X.tabla_cejas())],
    'antes-y-despues.html': [('<section class="sec crema" id="comparar">', lambda: carpeta_html())],
}
def con_marcas(nombre, html):
    import re as _re
    pares = {i: (a, b) for i, a, b in PORTADILLAS.get(nombre, [])}
    n = [-1]
    def sub(m):
        n[0] += 1; i = n[0]; tag = m.group(0)
        if 'cta-final' in tag:
            return tag + f'<img class="esq tl" src="{img("marca-esquina")}" alt="" aria-hidden="true" loading="lazy"><img class="esq br" src="{img("marca-esquina")}" alt="" aria-hidden="true" loading="lazy">'
        if i in pares:
            a, b = pares[i]
            return tag + f'<div class="portadilla rv" aria-hidden="true"><img src="{img("marca-" + a)}" alt="" loading="lazy"><img class="div" src="{img("marca-divisor")}" alt="" loading="lazy"><img src="{img("marca-" + b)}" alt="" loading="lazy"></div>'
        return tag
    return _re.sub(r'<section class="[^"]*"[^>]*>', sub, html)

def escribir(nombre, contenido):
    contenido = con_marcas(nombre, contenido)
    for marca, fn in INSERTAR.get(nombre, []):
        assert marca in contenido, (nombre, marca)
        i = contenido.index(marca)
        if not marca.startswith('<section'): i = contenido.rfind('<section', 0, i)
        contenido = contenido[:i] + fn() + contenido[i:]
    contenido = contenido.replace('</head>', f'<meta property="og:url" content="{SITE}{nombre}"><link rel="canonical" href="{SITE}{nombre}">\n</head>', 1)
    contenido = contenido.replace('</footer>', X.AJUSTE + '</footer>', 1).replace('</body>', X.SEGUIR + '</body>', 1)
    open(P(nombre), 'w', encoding='utf-8').write(contenido); print('✓', nombre, f'{len(contenido) // 1024} KB')

def marquesina(ps, cls=''):
    sp = ''.join(f'<span>{p}</span>' for p in ps); return f'<div class="marquesina {cls}" aria-hidden="true"><div class="pista">{sp}{sp}{sp}{sp}</div></div>'
def cinta(ims):
    t = ''.join(f'<img src="{img(i)}" alt="" loading="lazy">' for i in ims); return f'<div class="cinta-fotos" aria-hidden="true"><div class="pista">{t}{t}</div></div>'

def cta_final(titulo='¿Lista para <em>tu momento</em>?', texto='Elige tu tratamiento y escoge día y hora en un solo paso, o escríbenos por WhatsApp y te asesoramos sin compromiso.', fondo='v1-pared'):
    return f'''<section class="cta-final"><img src="{img(fondo)}" alt="" loading="lazy"><div class="wrap rv"><span class="eyebrow">The Brows Studio BabyDoll</span><h2 class="palabras">{titulo}</h2><p class="lead">{texto}</p>
<div class="botones"><button class="btn btn-oro" data-abrir-cesta>{ico("cal")} Reservar mi cita</button><a class="btn btn-linea" href="{wa()}" target="_blank" rel="noopener">{WA_SVG} WhatsApp</a></div></div></section>'''

def hero_pagina(f_img, mini, ruta, h1a, h1b, sub, botones, chips=''):
    mn = f'<div class="minifoto"><img src="{img(mini)}" alt="" loading="lazy"></div>' if mini else ''
    return f'''<section class="hero hero-pag"><canvas class="polvo" aria-hidden="true"></canvas><div class="wrap"><div><div class="ruta"><a href="index.html">Inicio</a> / <span>{ruta}</span></div>
<span class="eyebrow rv">The Brows Studio BabyDoll</span><h1 class="palabras"><span class="script oro-txt" style="font-size:1.1em">{h1a}</span> {h1b}</h1><p class="lead rv d1">{sub}</p><div class="botones rv d2">{botones}</div>{chips}</div>
<div class="marco-hero rv-img"><img src="{img(f_img)}" alt="" fetchpriority="high">{mn}</div></div></section>'''

def item_carta(i):
    k = i['id']; m = dur(i['min']); extra = EXTRA.get(k, '')
    precio = f'{euros(i["precio"])}<small>precio base</small>' if i['precio'] else 'Valoración<small>importe en Booksy</small>'
    return f'''<div class="item-carta"><img src="{img(IMG_ITEM[k])}" alt="" loading="lazy"><div><h4>{e(i["titulo"])}</h4><p>{e(i["txt"])} {e(extra)}</p>{f'<div class="meta">◷ {m}</div>' if m else ''}</div>
<div class="precio">{precio}</div><button class="btn-res" data-reservar="{k}">Reservar</button></div>'''

def resenas_html():
    return f'''<section class="sec rosa" id="resenas"><div class="wrap centro"><span class="eyebrow">Opiniones reales</span><h2 class="titulo rv">Lo que se <em>vive</em> en BabyDoll</h2>
<p class="lead rv">La valoración máxima de nuestras clientas en la agenda oficial del estudio, y un trato del que habla cada una de ellas.</p>
<div class="valoracion rv"><div class="val"><b data-n="5.0">5,0</b><span>Valoración en Booksy</span></div><div class="val"><b data-n="145">145</b><span>Opiniones verificadas</span></div><div class="val"><b data-n="{TOTAL}">{TOTAL}</b><span>Servicios en carta</span></div><div class="val"><b data-n="6">6</b><span>Familias de tratamientos</span></div></div>
<div class="fotos-clientas rv"><img src="{img("bk-07")}" alt="Foto enviada por una clienta tras su pedicura" loading="lazy"><img src="{img("bk-08")}" alt="Foto enviada por una clienta tras su pedicura" loading="lazy"><img src="{img("bk-09")}" alt="Foto enviada por una clienta" loading="lazy"></div>
<div class="rese-recientes rv"><h3>Valoraciones recientes en Booksy</h3><div>{''.join(f'<article><span class=estrellas>★★★★★</span><b>{n}</b><small>{d} · Cliente verificada</small></article>' for n, d in [('Alicia O.', '14 dic 2026'), ('Cecilia S.', '14 dic 2026'), ('Fátima R.', '13 dic 2026')])}</div></div>
<p class="nota">Fotos compartidas por clientas en sus reseñas de Booksy. Las opiniones completas pueden leerse en la ficha del estudio.</p>
<div class="botones rv" style="justify-content:center;margin-top:1.6rem"><a class="btn btn-oro" href="{BOOKSY}" target="_blank" rel="noopener">Leer las 145 opiniones en Booksy ↗</a><a class="btn btn-linea" style="color:var(--oro-osc)" href="{GOOGLE}" target="_blank" rel="noopener">{G_SVG} Ver en Google</a></div></div></section>'''

def ad_html(c, titulo, sub, slug):
    return f'''<div><div class="ad"><img class="despues" src="{img(f"ad-{c}-despues")}" alt="{e(titulo)}: después" loading="lazy"><img class="antes" src="{img(f"ad-{c}-antes")}" alt="{e(titulo)}: antes" loading="lazy">
<span class="linea"></span><span class="tirador">⟷</span><span class="et a">Antes</span><span class="et d">Después</span></div><p class="ad-pie">{e(titulo)}<small>{e(sub)} · <a class="link-oro" style="font-size:.6rem" href="{slug}.html">Ver tratamiento</a></small></p></div>'''

def tt_card(key, i=0):
    tid, tit = TT[key]
    return f'''<div class="tt rv d{i % 3}" data-embed="https://www.tiktok.com/embed/v2/{tid}" data-titulo="{e(tit)}"><img src="{img(f"ig-{(i * 5 + 3) % 38:02d}")}" alt="" loading="lazy"><a class="abrir" href="{TK}/video/{tid}" target="_blank" rel="noopener">TikTok ↗</a><span class="play">{ico("play")}</span><div class="rot"><small>TikTok</small>{e(tit)}</div></div>'''

def reel_card(code, i=0):
    return f'''<div class="tt rv d{i % 3}" data-embed="https://www.instagram.com/reel/{code}/embed" data-titulo="Reel de BabyDoll"><img src="{img(f"ig-{(i * 3 + 1) % 38:02d}")}" alt="" loading="lazy"><a class="abrir" href="https://www.instagram.com/babydollstudio_/reel/{code}/" target="_blank" rel="noopener">Instagram ↗</a><span class="play">{ico("play")}</span><div class="rot"><small>Reel</small>Reel del estudio</div></div>'''

def historias_html():
    return '<div class="historias">' + ''.join(f'<button class="historia" data-historia="{k}"><div class="aro"><img src="{img(h["im"][0])}" alt="" loading="lazy"></div><span>{e(h["t"])}</span></button>' for k, h in HIST.items()) + '</div>'

def instagram_html(n=12, titulo=True):
    grid = ''.join(f'<a href="{IG}" target="_blank" rel="noopener" aria-label="Ver en Instagram"><img src="{img(f"ig-{i:02d}")}" alt="Publicación de BabyDoll en Instagram" loading="lazy"></a>' for i in range(n))
    cab = '<div class="centro cab"><span class="eyebrow">@babydollstudio_</span><h2 class="titulo rv">Síguenos y <em>enamórate</em></h2><p class="lead rv">Trabajos recién hechos, procesos y el día a día del estudio. Toca un destacado para verlo aquí mismo o abre los vídeos sin salir de la web.</p></div>' if titulo else ''
    return f'''{cab}<div class="red-cab"><div class="ig-perfil"><div class="avatar"><img src="assets/img/logo.webp" alt="" style="object-fit:contain"></div><div><b>babydollstudio_</b><small>The Brows Studio BabyDoll · Santa Cruz de Tenerife</small></div></div>
<div class="botones"><a class="btn btn-ig" href="{IG}" target="_blank" rel="noopener">{IG_SVG} Instagram</a><a class="btn btn-tk" href="{TK}" target="_blank" rel="noopener">{TK_SVG} TikTok</a><a class="btn btn-gm" href="{GOOGLE}" target="_blank" rel="noopener">{G_SVG} Google</a></div></div>
{historias_html()}<div class="ig-grid">{grid}</div>{X.muro_html() if n >= 12 else ''}'''

def ubicacion_html():
    hor = ''.join(f'<tr data-d="{d}"><td>{n}</td><td>{h}</td></tr>' for d, n, h in HORARIO)
    return f'''<section class="sec noir" id="ubicacion"><div class="wrap grid-2"><div class="rv"><span class="eyebrow">Visítanos</span><h2 class="titulo">En el corazón de <em>Santa Cruz</em></h2>
<p class="lead">Un local luminoso con ladrillo oscuro, detalles dorados y el rótulo iluminado de BabyDoll. Busca el número 43 de la calle General Serrano: nos encontrarás en el local 3.</p>
<div class="dato">{ico("pin")}<div><b>{DIR}</b><span>Entrada por la calle, con escaparate y rótulo dorado.</span></div></div>
<div class="dato">{ico("tel")}<div><b><a href="tel:+{WA}">{TEL}</a></b><span>Llamadas y WhatsApp</span></div></div>
<div class="dato">{ico("tarjeta")}<div><b>Pago en efectivo</b><span>Consulta con el estudio otras formas de pago.</span></div></div>
<div class="dato">{ico("reloj")}<div><b class="estado"></b><span>Horario de la agenda online (hora de Canarias)</span></div></div>
<table class="horario">{hor}</table>
<div class="botones"><a class="btn btn-oro" href="{GM}" target="_blank" rel="noopener">{ico("pin")} Cómo llegar</a><button class="btn btn-linea" data-abrir-cesta>Reservar cita</button></div></div>
<div class="mapa rv d1"><iframe title="Mapa de The Brows Studio BabyDoll" src="{MAPA}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div></section>'''

def tarjeta_fam(f, i, ancha=False):
    return f'''<article class="fam {"ancha" if ancha else ""} rv d{i % 3}"><img src="{img(f["hero"])}" alt="{e(f["nombre"])}" loading="lazy"><span class="num">{i + 1:02d}</span>
<div class="txt"><h3>{e(f["nombre"])}</h3><p>{e(f["card"])}</p><div class="pie"><span>{('Desde<b>' + euros(desde(f)) + '</b>') if desde(f) else 'Valoración'}</span><span class="ir">{ico("flecha")}</span></div></div><a class="cubre" href="{f["slug"]}.html" aria-label="Descubrir {e(f["nombre"])}"></a></article>'''
def familias_grid():
    return '<div class="familias">' + ''.join(tarjeta_fam(f, i, ancha=i in (0, 1)) for i, f in enumerate(FAMILIAS)) + '</div>'

RAPIDOS = ['diseno-de-cejas', 'henna-brows', 'lift-brows-con-color', 'lash-lift', 'manicura-semipermanente', 'primera-puesta-gel-x', 'pedicura-semipermanente', 'limpieza-facial', 'valoracion-micro']
def rapidos_html():
    return '<div class="rapidos">' + ''.join(f'<button class="rapido" data-reservar="{k}"><img src="{img(IMG_ITEM[k])}" alt=""><span>{e(ITEMS[k]["titulo"])}<small>{dur(ITEMS[k]["min"]) or "Valoración"}</small></span>' + (f'<em>{euros(ITEMS[k]["precio"])}</em>' if ITEMS[k]['precio'] else '') + '</button>' for k in RAPIDOS) + '</div>'

# ================================================================ INICIO
def portadas_html(cols1, cols2, cols3):
    botones = f'''<div class="botones rv d2"><button class="btn btn-oro" data-abrir-cesta>{ico("cal")} Reservar mi cita</button><a class="btn btn-linea" href="#tratamientos">Ver tratamientos</a></div>'''
    chips = '<div class="chips rv d3"><span class="chip"><span class="estrellas">★★★★★</span><b>5,0</b> en Booksy · 145 opiniones</span><span class="chip estado"></span><span class="chip">' + str(TOTAL) + ' servicios en carta</span></div>'
    eyebrow = '<span class="eyebrow rv">Santa Cruz de Tenerife · General Serrano 43</span>'
    out = []
    # 1 · fotos en movimiento
    out.append(f'''<section class="hero hero-home portada p-columnas" id="inicio" data-portada="1" data-nombre="Fotos en movimiento"><canvas class="polvo" aria-hidden="true"></canvas>
 <div class="hero-txt">{eyebrow}
  <h1 class="palabras"><span class="script">BabyDoll</span> Tu mirada, tus manos, tu piel en el mejor momento</h1>
  <p class="lead rv d1">Estudio de belleza de estilo glam e industrial especializado en cejas con hilo, con uñas Gel-X, pedicura, faciales y micropigmentación. Elige tu tratamiento y ve directa al calendario.</p>
  {botones}{chips}</div>
 <div class="hero-cols" aria-hidden="true">{cols1}{cols2}{cols3}</div><span class="scroll-ind"></span></section>''')
    # 2 · la pared
    out.append(f'''<section class="hero portada p-pared" data-portada="2" data-nombre="La pared del estudio" hidden>
 <div class="fondo"><img src="{img("ladrillo")}" alt=""></div><canvas class="polvo" aria-hidden="true"></canvas>
 <div class="contenido centro"><img class="logo-portada rv" src="{img("logo")}" alt="The Brows Studio BabyDoll" width="190" height="190">{eyebrow}
  <h1 class="palabras">Donde el glamour se encuentra con la <em>precisión</em></h1>
  <p class="lead rv d1">Cejas con hilo, uñas, pedicura, faciales y micropigmentación en un estudio con carácter, en pleno centro de Santa Cruz.</p>
  {botones}{chips}</div><span class="scroll-ind"></span></section>''')
    # 3 · editorial con Adriana
    out.append(f'''<section class="hero portada p-editorial" data-portada="3" data-nombre="Con Adriana" hidden>
 <canvas class="polvo" aria-hidden="true"></canvas>
 <div class="wrap ed-grid"><div class="ed-txt">{eyebrow}
  <h1 class="palabras">Una mirada <em>diseñada</em> a mano, hilo a hilo</h1>
  <p class="lead rv d1">Soy Adriana. Estudio tus rasgos antes de tocar una sola ceja y trabajo con hilo de algodón orgánico, para un resultado natural, limpio y que te favorezca de verdad.</p>
  {botones}<a class="link-oro rv d3" href="sobre-adriana.html" style="display:inline-block;margin-top:1.6rem">Conoce a Adriana</a></div>
  <div class="ed-fotos"><div class="arco rv-img"><img src="{img("v1-adriana")}" alt="Adriana, especialista en cejas con hilo" loading="eager"></div>
   <div class="ed-peq p1"><img src="{img("bk-37")}" alt="" loading="eager"></div><div class="ed-peq p2"><img src="{img("bk-22")}" alt="" loading="eager"></div>
   <div class="sello"><svg viewBox="0 0 200 200"><defs><path id="circ2" d="M100 100m-80 0a80 80 0 1 1 160 0a80 80 0 1 1-160 0"/></defs><text font-size="15" letter-spacing="5" fill="#efd99a" font-family="Manrope"><textPath href="#circ2">THE BROWS STUDIO · BABYDOLL · TENERIFE · </textPath></text></svg><img src="{img("logo")}" alt=""></div></div></div></section>''')
    # 4 · galería en movimiento
    sl = [("bk-37", "Cejas", "cejas"), ("bk-50", "Pestañas", "pestanas"), ("bk-12", "Manicura y Gel-X", "manos-y-unas"), ("bk-53", "Pedicura", "pedicura"), ("bk-54", "Faciales", "faciales"), ("bk-22", "Micropigmentación", "micropigmentacion")]
    imgs = ''.join(f'<div class="slide{" on" if i == 0 else ""}"><img src="{img(k)}" alt="{n}" loading="eager"></div>' for i, (k, n, _) in enumerate(sl))
    caps = ''.join(f'<a class="sl-cap{" on" if i == 0 else ""}" href="{sg}.html"><span>{i + 1:02d}</span><b>{n}</b><i>Descubrir →</i></a>' for i, (k, n, sg) in enumerate(sl))
    dots = ''.join(f'<button class="sl-dot{" on" if i == 0 else ""}" aria-label="Ver {n}"><i></i></button>' for i, (k, n, sg) in enumerate(sl))
    out.append(f'''<section class="hero portada p-slides" data-portada="4" data-nombre="Galería en movimiento" hidden>
 <div class="sl-img">{imgs}</div><canvas class="polvo" aria-hidden="true"></canvas>
 <div class="sl-txt">{eyebrow}<h1 class="palabras">Seis formas de <em>sentirte</em> tú</h1>
  <p class="lead rv d1">Cejas, pestañas, uñas, pedicura, faciales y micropigmentación. Elige tu tratamiento y reserva directa al calendario.</p>{botones}
  <div class="sl-caps rv d3">{caps}</div><div class="sl-dots">{dots}</div></div></section>''')
    # 5 · mosaico
    mos = ''.join(f'<img src="{img(k)}" alt="" loading="eager">' for k in ["bk-37", "bk-12", "bk-54", "bk-50", "bk-59", "bk-22", "bk-13", "bk-53"])
    out.append(f'''<section class="hero portada p-mosaico" data-portada="5" data-nombre="Mosaico de trabajos" hidden>
 <div class="mos-fondo" aria-hidden="true">{mos}</div><canvas class="polvo" aria-hidden="true"></canvas>
 <div class="mos-card"><img class="logo-portada rv" src="{img("logo")}" alt="" width="110" height="110">{eyebrow}
  <h1 class="palabras">Tu cita, <em>lista</em> en un minuto</h1>
  <p class="lead rv d1">Elige el tratamiento, mira las horas libres y reserva. Sin llamadas ni esperas, y con todo explicado antes de venir.</p>
  {botones}{chips}</div></section>''')
    out.append(f'''<section class="hero portada p-video v-pared" data-portada="6" data-nombre="Vídeo: la pared" data-video="assets/video/portada.mp4" data-video-movil="assets/video/portada-movil.mp4" data-poster-movil="{img("vid-pared-movil")}" hidden>
 <video muted loop playsinline preload="none" poster="{img("vid-pared")}"></video>
 <div class="vid-txt">{eyebrow}<h1 class="palabras">Bienvenida a <em>BabyDoll</em></h1><p class="lead rv d1">Cejas, uñas, pedicura, faciales y micropigmentación en el centro de Santa Cruz.</p>{botones}</div></section>''')
    out.append(f'''<section class="hero portada p-video v-adriana" data-portada="7" data-nombre="Vídeo: Adriana" data-video="assets/video/recepcion.mp4" hidden>
 <video muted loop playsinline preload="none" poster="{img("vid-recepcion")}"></video>
 <div class="vid-txt">{eyebrow}<h1 class="palabras">Te recibe <em>Adriana</em></h1><p class="lead rv d1">Un estudio con carácter, donde cada cita empieza escuchándote. Reserva y elige tu día y tu hora.</p>{botones}{chips}</div></section>''')
    sel = '<div class="selector-portada" aria-label="Elegir portada"><button class="sp-ant" aria-label="Portada anterior">‹</button><span class="sp-txt"><small>Portada</small><b>1/7 · Fotos en movimiento</b></span><button class="sp-sig" aria-label="Portada siguiente">›</button></div>'
    r = ''.join(out); h = '<h1 class="palabras">'; k = r.find(h) + len(h)
    r = r[:k] + r[k:].replace(h, '<h1 class="palabras" role="heading" aria-level="2">')
    return r + sel

def pagina_inicio():
    c1, c2, c3 = ['bk-37', 'bk-12', 'bk-54', 'bk-50', 'bk-53', 'g-01'], ['bk-59', 'bk-26', 'bk-13', 'bk-22', 'bk-11', 'bk-64'], ['bk-60', 'bk-43', 'bk-65', 'bk-28', 'bk-39', 'g-07']
    col = lambda L: '<div class="col">' + ''.join(f'<img src="{img(i)}" alt="" loading="eager">' for i in L + L) + '</div>'
    intro = f'''<div id="intro" aria-hidden="true"><div class="i-foto"><picture><source media="(max-width:760px)" srcset="{img('intro-movil')}"><img src="{img('v1-pared')}" alt="" fetchpriority="high"></picture></div><svg class="i-aro" viewBox="0 0 200 200"><circle cx="100" cy="100" r="98" pathLength="1"/></svg><canvas class="polvo"></canvas><div class="centro-in"><span class="filete"></span><p class="lema-in">Cejas · Uñas · Piel · Micropigmentación</p></div><span class="progreso"></span><button class="saltar">Entrar ›</button></div>'''
    ld = {"@context": "https://schema.org", "@type": "BeautySalon", "name": "The Brows Studio BabyDoll", "telephone": "+34691760676", "url": BOOKSY, "image": "assets/img/v1-pared.webp",
          "address": {"@type": "PostalAddress", "streetAddress": "Calle General Serrano, 43, Local 3", "postalCode": "38004", "addressLocality": "Santa Cruz de Tenerife", "addressCountry": "ES"},
          "aggregateRating": {"@type": "AggregateRating", "ratingValue": "5", "reviewCount": "145"}, "sameAs": [IG, TK, GOOGLE]}
    h = head('The Brows Studio BabyDoll · Cejas, uñas y faciales en Santa Cruz de Tenerife', 'Estudio de cejas con hilo, Henna Brows, Lift Brows, uñas Gel-X, pedicura, faciales y micropigmentación en Santa Cruz de Tenerife. 5,0 ★ en Booksy. Reserva online.', extra=f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
    cuerpo = f'''{intro}
{portadas_html(col(c1), col(c2), col(c3))}
{marquesina(["Diseño de cejas con hilo", "Henna Brows", "Lift Brows", "Lash Lift", "Gel-X", "Semipermanente", "Pedicura spa", "Limpieza facial", "Dermapen", "Micropigmentación"], "oro")}

<section class="sec crema manifiesto" id="esencia"><div class="wrap grid-2">
 <div class="foto rv-img"><img src="{img("g-00")}" alt="Adriana, al frente de BabyDoll" loading="lazy" style="object-position:50% 20%"><div class="sello"><svg viewBox="0 0 200 200"><defs><path id="circ" d="M100 100m-80 0a80 80 0 1 1 160 0a80 80 0 1 1-160 0"/></defs><text font-size="15" letter-spacing="5" fill="#efd99a" font-family="Manrope"><textPath href="#circ">THE BROWS STUDIO · BABYDOLL · TENERIFE · </textPath></text></svg><img src="{img("logo")}" alt=""></div><div class="foto2"><img src="{img("v1-rincon-estudio")}" alt="Rincón del estudio" loading="lazy"></div></div>
 <div class="rv"><span class="eyebrow">Un estudio con carácter</span><h2 class="titulo">Donde el glamour se encuentra con la <em>precisión</em></h2>
  <p class="lead">En BabyDoll cada detalle importa: desde la forma perfecta de tus cejas hasta la experiencia personalizada que te hará sentir única. Un ambiente acogedor y profesional con un toque de lujo, pensado para realzar tu belleza natural.</p>
  <p style="margin-top:1rem;color:var(--tinta-2)">Al frente está Adriana, especialista en diseño y depilación de cejas con hilo de algodón orgánico, que también te atiende en uñas, pedicura, faciales y valoración de micropigmentación. Todo en un mismo lugar y con una reserva online que te lleva directa a tu cita.</p>
  <div class="firma">Adriana</div>
  <div class="pilares"><div><b>Precisión</b><span>Diseño basado en tus rasgos, no en modas</span></div><div><b>Cuidado</b><span>Material limpio, hilo orgánico e hipoalergénico</span></div><div><b>Experiencia</b><span>Un espacio acogedor donde desconectar</span></div></div>
  <a class="link-oro" style="display:inline-block;margin-top:2rem" href="sobre-adriana.html">Conoce a Adriana</a></div></div></section>

<section class="sec noir" id="tratamientos"><div class="wrap"><div class="cab grid-2" style="align-items:end"><div><span class="eyebrow">Tratamientos</span><h2 class="titulo palabras">Seis mundos, <em>un estudio</em></h2></div>
<p class="lead rv d1">Cada familia de servicios tiene su propia página con explicación detallada, guía para elegir, proceso paso a paso, cuidados y preguntas frecuentes. Y en cada tratamiento, un botón para reservar justo ese servicio.</p></div>{familias_grid()}
<div class="centro" style="margin-top:3rem"><a class="btn btn-linea" href="servicios.html">Ver los {TOTAL} servicios y sus precios</a></div></div></section>

<section class="sec rosa" id="reserva-rapida"><div class="wrap centro"><span class="eyebrow">Reserva directa</span><h2 class="titulo palabras">Toca, elige y <em>ya casi estás</em></h2>
<p class="lead rv">Añade uno de los tratamientos más reservados y el calendario de Booksy se abrirá con él seleccionado: solo tendrás que escoger día y hora.</p>{rapidos_html()}
<ol class="pasos-r oscuro" style="text-align:left;color:#efe5d8"><li><h4>Elige</h4><p>Pulsa «Reservar» en cualquier servicio de la web.</p></li><li><h4>Revisa</h4><p>Tu cita guarda el total, la duración y te deja añadir más.</p></li><li><h4>Día y hora</h4><p>Se abre la agenda con tu tratamiento ya seleccionado.</p></li><li><h4>Confirma</h4><p>Recibes la reserva al instante en Booksy. ¡Te esperamos!</p></li></ol></div></section>
{cinta(["bk-37", "bk-12", "bk-54", "bk-59", "bk-53", "bk-26", "bk-50", "bk-13", "bk-11", "bk-22", "bk-64", "bk-60", "bk-43", "bk-28"])}

<section class="ladrillo sec oscuro" id="estudio"><div class="wrap"><div class="cab grid-2" style="align-items:end"><div><span class="eyebrow">El local</span><h2 class="titulo palabras">Entra en <em>BabyDoll</em></h2></div><p class="lead rv d1">Ladrillo oscuro, luz cálida, mobiliario negro y detalles dorados. Un rótulo iluminado que ya es seña de identidad en General Serrano y una cabina pensada para que desconectes.</p></div>
<div class="estudio"><figure class="g rv-img"><img src="{img("g-16")}" alt="Rótulo iluminado de BabyDoll" loading="lazy"><figcaption>El rótulo</figcaption></figure><figure class="rv-img"><img src="{img("g-13")}" alt="Interior del estudio" loading="lazy" style="aspect-ratio:16/10"><figcaption>El interior</figcaption></figure><figure class="rv-img"><img src="{img("g-19")}" alt="Fachada de BabyDoll en General Serrano" loading="lazy" style="aspect-ratio:16/10"><figcaption>La entrada</figcaption></figure></div>
<div class="centro" style="margin-top:2.6rem"><a class="btn btn-oro" href="{GM}" target="_blank" rel="noopener">{ico("pin")} Cómo llegar</a></div></div></section>

<section class="sec crema" id="resultados"><div class="wrap"><div class="grid-2 cab" style="align-items:end"><div><span class="eyebrow">Resultados reales</span><h2 class="titulo palabras">Antes <em>&amp;</em> después</h2></div><p class="lead rv d1">Desliza la línea dorada para ver la diferencia. Resultados publicados por el estudio en sus tratamientos faciales.</p></div>
<div class="ad-grid rv">{ad_html("a", "Limpieza e higiene facial", "Piel descongestionada y luminosa", "faciales")}{ad_html("c", "Cuidado de la piel", "Textura y luminosidad", "faciales")}{ad_html("e", "Limpieza profunda", "Antes y después de la sesión", "faciales")}</div>
<p class="nota centro">Los resultados pueden variar según cada piel. Imágenes publicadas por el estudio.</p><div class="centro" style="margin-top:2rem"><a class="btn btn-linea" style="color:var(--oro-osc)" href="antes-y-despues.html">Ver todos los resultados</a></div></div></section>

<section class="sec noir" id="brows-masters"><div class="wrap grid-2"><div class="rv-img" style="max-width:440px;margin-inline:auto;width:100%"><img src="{img("editorial-adriana")}" alt="Adriana apoyada en el mostrador de BabyDoll, bajo el letrero del estudio" loading="lazy" style="aspect-ratio:4/5;object-fit:cover;object-position:68% 50%;box-shadow:var(--sombra)"></div>
<div class="rv"><span class="eyebrow">Formación</span><h2 class="titulo">Brows <em>Masters</em></h2><p class="lead">Dos días de formación en diseño de cejas con el método de trabajo del estudio: visagismo aplicado, depilación con hilo, Henna Brows y Lift Brows. Para profesionales que quieren perfeccionar su técnica.</p>
<div class="botones" style="margin-top:2rem"><a class="btn btn-oro" href="formacion.html">Ver la formación</a><a class="btn btn-linea" href="{wa("Hola, me gustaría información sobre Brows Masters.")}" target="_blank" rel="noopener">{WA_SVG} Consultar plazas</a></div></div></div></section>

{resenas_html()}

<section class="sec noir oscuro" id="instagram"><div class="wrap">{instagram_html(12)}
<div class="cab centro" style="margin:4rem 0 1.6rem"><span class="eyebrow">En movimiento</span><h2 class="titulo palabras">Vídeos del <em>estudio</em></h2><p class="lead rv">Pulsa cualquier vídeo y se reproduce aquí mismo con el reproductor oficial de TikTok.</p></div>
<div class="tt-grid">{''.join(tt_card(k, i) for i, k in enumerate(["laminado", "henna", "lift", "gelx1"]))}</div>
<div class="centro" style="margin-top:2.4rem"><a class="btn btn-linea" href="diario.html">Ver todos los vídeos</a></div></div></section>
{marquesina(["Tu mirada", "Tus manos", "Tu piel", "Tu momento", "BabyDoll"], "rosa-m")}
{ubicacion_html()}
{cta_final()}'''
    escribir('index.html', h + nav() + cuerpo + pie())

# ================================================================ FAMILIAS
def pagina_familia(f):
    slug = f['slug']; items = [i for g in f['grupos'] for i in GRUPO[g]['items']]; k0 = items[0]['id']
    botones = f'<a class="btn btn-oro" href="#precios">{ico("cal")} Elegir y reservar</a><a class="btn btn-linea" href="{wa("¡Hola! Me interesa " + f["corto"] + ". ¿Me podéis asesorar?")}" target="_blank" rel="noopener">{WA_SVG} Consultar</a>'
    ds = desde(f)
    chips = '<div class="chips rv d3"><span class="chip"><span class="estrellas">★★★★★</span><b>5,0</b> Booksy</span>' + (f'<span class="chip">Desde <b>{euros(ds)}</b></span>' if ds else '<span class="chip">Cita de <b>valoración</b></span>') + f'<span class="chip">{len(items)} opcion{"es" if len(items) != 1 else ""} en carta</span></div>'
    hero = hero_pagina(f['hero'], f['mini'], e(f['nombre']), f['h1'][0], f['h1'][1], e(f['sub']), botones, chips)
    sec_video = f'<a href="#video">Vídeo</a>' if f.get('video') else ''
    indice = f'<nav class="indice" aria-label="En esta página"><div class="wrap"><a href="#descubre">Descubre</a><a href="#elige">Elige</a><a href="#precios">Precios</a><a href="#proceso">Proceso</a><a href="#resultados">Resultados</a>{sec_video}<a href="#cuidados">Cuidados</a><a href="#dudas">Dudas</a><button class="btn btn-oro" data-reservar="{k0}">Reservar</button></div></nav>'
    intro = ''.join(f'<p>{e(p)}</p>' for p in f['intro'])
    ficha = ''.join(f'<dt>{e(a)}</dt><dd>{e(b)}</dd>' for a, b in f['ficha'])
    guia = ''.join(f'<a class="rv d{i % 3}" href="{('#' if k in {i['id'] for i in items} else FAM_DE[ITEMS[k]['grupo']]['slug'] + '.html#')}it-{k}"><small>{e(a)}</small><h4>{e(b)}</h4><p>{e(c)}</p><span class="ver">Ver opción →</span></a>' for i, (a, b, c, k) in enumerate(f['guia']))
    ideal = ''.join(f'<div class="rv d{i % 3}">{ico(ic)}<h4>{e(t)}</h4><p>{e(d)}</p></div>' for i, (ic, t, d) in enumerate(f['ideal']))
    proceso = ''.join(f'<li class="rv d{i % 3}"><h4>{e(t)}</h4><p>{e(d)}</p></li>' for i, (t, d) in enumerate(f['proceso']))
    grupos = ''
    for g in f['grupos']:
        cards = ''.join(item_carta(i).replace('<div class="item-carta">', f'<div class="item-carta" id="it-{i["id"]}">', 1) for i in GRUPO[g]['items'])
        grupos += f'''<div class="grupo-carta rv"><div class="grupo-cab"><div><h3>{e(NOMBRE_GRUPO[g])}</h3><p>{e(GRUPOS_TXT[g])}</p></div><img src="{img(IMG_GRUPO[g])}" alt="" loading="lazy"></div><div class="carta">{cards}</div></div>'''
    gal = ''.join(f'<a href="{img(i)}"><img src="{img(i)}" alt="{e(f["nombre"])} en BabyDoll" loading="lazy"></a>' for i in f['galeria'])
    ad = ''
    if f.get('antes_despues'):
        ad = '<div class="ad-grid" style="margin-top:3rem">' + ad_html('a', 'Limpieza e higiene facial', 'Piel descongestionada y luminosa', slug) + ad_html('c', 'Cuidado de la piel', 'Textura y luminosidad', slug) + ad_html('e', 'Limpieza profunda', 'Antes y después de la sesión', slug) + '</div>'
    video = ''
    if f.get('video'):
        key, t, d = f['video']; tid = TT[key][0]; tit2 = TT[f['video2']] if f.get('video2') else None
        extra = f'<div class="marco-v rv-img"><div class="tt" style="aspect-ratio:9/16;border:0" data-embed="https://www.tiktok.com/embed/v2/{TT[f["video2"]][0]}"><img src="{img("tt-1")}" alt=""><span class="play">{ico("play")}</span><div class="rot"><small>TikTok</small>{e(TT[f["video2"]][1])}</div></div></div>' if f.get('video2') else ''
        video = f'''<section class="sec noir" id="video"><div class="wrap video-srv"><div style="display:grid;grid-template-columns:1fr 1fr;gap:1rem"><div class="marco-v rv-img"><div class="tt" style="aspect-ratio:9/16;border:0" data-embed="https://www.tiktok.com/embed/v2/{tid}"><img src="{img("tt-0")}" alt=""><span class="play">{ico("play")}</span><div class="rot"><small>TikTok</small>{e(TT[key][1])}</div></div></div>{extra}</div>
<div class="rv"><span class="eyebrow">En vídeo</span><h2 class="titulo">{e(t)}</h2><p class="lead">{e(d)} Pulsa el vídeo para reproducirlo aquí mismo, con el reproductor oficial.</p><div class="botones" style="margin-top:1.6rem"><button class="btn btn-oro" data-reservar="{k0}">{ico("cal")} Reservar {e(f["corto"])}</button><a class="btn btn-linea" href="{TK}" target="_blank" rel="noopener">{TK_SVG} Más en TikTok</a></div></div></div></section>'''
    cuidados = f'''<div class="cuidados"><div class="rv"><h4><span>ANTES</span> Prepara tu cita</h4><ul class="lista-oro">{''.join(f"<li>{e(x)}</li>" for x in f["antes"])}</ul></div><div class="rv d1"><h4><span>DESPUÉS</span> Para que dure más</h4><ul class="lista-oro">{''.join(f"<li>{e(x)}</li>" for x in f["despues"])}</ul></div></div>'''
    faq = ''.join(f'<details class="rv"><summary>{e(q)}</summary><div class="r"><p>{e(r)}</p></div></details>' for q, r in f['faq'])
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in f['faq']]}
    rel = ''.join(f'<a class="rel rv d{i}" href="{r}.html"><img src="{img(FAM[r]["hero"])}" alt="" loading="lazy"><div><small>{("Desde " + euros(desde(FAM[r]))) if desde(FAM[r]) else "Valoración"}</small><h3>{e(FAM[r]["nombre"])}</h3></div></a>' for i, r in enumerate(f['rel']))
    cuerpo = f'''{hero}{indice}
<section class="sec crema" id="descubre"><div class="wrap intro-srv"><div class="texto rv"><span class="eyebrow">{e(f["nombre"])}</span><h2 class="titulo">Todo lo que necesitas <em>saber</em></h2>{intro}</div>
<aside class="ficha rv d1"><h3>En resumen</h3><dl>{ficha}</dl><button class="btn btn-oro" data-reservar="{k0}">{ico("cal")} Reservar ahora</button><a class="btn btn-linea" href="#precios" style="margin-top:.6rem">Ver todas las opciones</a></aside></div></section>
<section class="sec-s" id="elige"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">¿Qué me conviene?</span><h2 class="titulo">Elige según <em>tu caso</em></h2></div><div class="guia">{guia}</div></div></section>
<section class="sec rosa" id="precios"><div class="wrap-s" style="width:min(1000px,92vw)"><div class="centro cab rv"><span class="eyebrow">Precios y reserva</span><h2 class="titulo">Elige tu <em>tratamiento</em></h2><p class="lead">Pulsa «Reservar» y el servicio se añade a tu cita. Después, un clic y el calendario se abre con él seleccionado.</p></div>{grupos}
<p class="nota">Precios y duraciones de la carta pública en Booksy. Pueden variar; el importe final lo confirma la agenda al reservar.</p></div></section>
<section class="sec noir oscuro" id="proceso"><div class="wrap"><div class="grid-2 cab" style="align-items:end"><div><span class="eyebrow">Paso a paso</span><h2 class="titulo">Así es tu <em>sesión</em></h2></div><p class="lead rv d1">Sin prisas y sin sorpresas: te explicamos cada paso para que te relajes y disfrutes de tu momento.</p></div><ol class="proceso">{proceso}</ol></div></section>
<section class="sec-s crema" id="para-ti"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">Para ti si buscas</span><h2 class="titulo">¿Por qué te <em>encantará</em>?</h2></div><div class="ideal">{ideal}</div></div></section>
<section class="sec" id="resultados"><div class="wrap"><div class="grid-2 cab" style="align-items:end"><div><span class="eyebrow">Trabajos reales</span><h2 class="titulo">Resultados de <em>BabyDoll</em></h2></div><p class="lead rv d1">Imágenes reales del estudio publicadas en Booksy, Instagram y Google. Toca cualquier foto para ampliarla.</p></div><div class="galeria-srv" data-lb>{gal}</div>{ad}</div></section>
{video}
<section class="sec rosa" id="cuidados"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">Antes y después de tu cita</span><h2 class="titulo">Consejos de <em>cuidado</em></h2></div>{cuidados}<p class="nota centro">Consejos generales. Adriana te dará las indicaciones concretas para tu caso al terminar. <a class="link-oro" href="cuidados.html">Guía completa de cuidados</a></p></div></section>
<section class="sec" id="dudas"><div class="wrap-s"><div class="centro cab rv"><span class="eyebrow">Preguntas frecuentes</span><h2 class="titulo">Resolvemos tus <em>dudas</em></h2></div><div class="faq">{faq}</div>
<div class="centro" style="margin-top:2.6rem"><p style="margin-bottom:1rem;color:var(--tinta-2)">¿Tienes otra pregunta? Escríbenos y te respondemos.</p><a class="btn btn-wa" href="{wa("¡Hola! Tengo una duda sobre " + f["corto"] + ":")}" target="_blank" rel="noopener">{WA_SVG} Preguntar por WhatsApp</a></div></div></section>
<section class="sec-s crema"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">Combínalo con</span><h2 class="titulo">También te puede <em>gustar</em></h2></div><div class="relacionados">{rel}</div></div></section>
{cta_final(f"Reserva tu <em>{e(f['corto'])}</em>", "Elige tu tratamiento, añade lo que quieras y escoge día y hora en un solo paso.", "v1-pared")}'''
    h = head(f'{f["nombre"]} en Santa Cruz de Tenerife · BabyDoll', f['sub'], og=f'assets/img/og-{slug}.jpg', extra=f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
    escribir(f'{slug}.html', h + nav() + cuerpo + pie())

# ================================================================ PÁGINAS EXTRA
def pagina_servicios():
    filas = ''.join(f'<tr><td><a href="{f["slug"]}.html">{e(f["nombre"])}</a></td><td>{e(f["menu"])}</td><td>{(euros(desde(f))) if desde(f) else "Valoración"}</td><td>{len([i for g in f["grupos"] for i in GRUPO[g]["items"]])}</td></tr>' for f in FAMILIAS)
    cuerpo = hero_pagina('bk-37', 'bk-13', 'Tratamientos', 'Todos los', 'tratamientos', f'Cejas, pestañas, uñas, pedicura, faciales y micropigmentación. {TOTAL} servicios con explicación detallada, precios y reserva directa.', f'<a class="btn btn-oro" href="#lista">Explorar</a><a class="btn btn-linea" href="reservar.html">Ver la carta completa</a>')
    cuerpo += f'''<section class="sec noir" id="lista"><div class="wrap">{familias_grid()}</div></section>{marquesina(["Cejas con hilo", "Gel-X", "Pedicura spa", "Dermapen", "Lash Lift", "Henna Brows"], "oro")}
<section class="sec crema"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">De un vistazo</span><h2 class="titulo">Compara y <em>decide</em></h2></div><div class="scroll-x rv"><table class="tabla"><thead><tr><th>Tratamiento</th><th>Incluye</th><th>Precio desde</th><th>Opciones</th></tr></thead><tbody>{filas}</tbody></table></div></div></section>
{resenas_html()}{cta_final()}'''
    escribir('servicios.html', head('Tratamientos · The Brows Studio BabyDoll', f'Todos los tratamientos de BabyDoll en Santa Cruz de Tenerife: cejas, pestañas, uñas Gel-X, pedicura, faciales y micropigmentación. {TOTAL} servicios con reserva directa.') + nav() + cuerpo + pie())

def pagina_reservar():
    filtros = '<button class="on" data-f="todo">Todo</button>' + ''.join(f'<button data-f="{f["slug"]}">{e(f["nombre"])}</button>' for f in FAMILIAS)
    bloques = ''
    for f in FAMILIAS:
        for g in f['grupos']:
            items = ''.join(item_carta(i) for i in GRUPO[g]['items'])
            bloques += f'<div data-cat="{f["slug"]}" class="grupo-carta"><div class="grupo-cab"><div><h3>{e(NOMBRE_GRUPO[g])}</h3><p>{e(GRUPOS_TXT[g])}</p></div><img src="{img(IMG_GRUPO[g])}" alt="" loading="lazy"></div><div class="carta">{items}</div><p style="margin-top:.8rem"><a class="link-oro" href="{f["slug"]}.html">Saber más</a></p></div>'
    pasos = ''.join(f'<li class="rv d{i}"><h4>{t}</h4><p>{d}</p></li>' for i, (t, d) in enumerate([('Elige', 'Pulsa «Reservar» en uno o varios tratamientos. Se guardan en tu cita.'), ('Revisa', 'Abre tu cita para ver el total, la duración y añadir más servicios.'), ('Día y hora', 'Pulsa «Ver horas»: se abre la agenda con tu tratamiento ya seleccionado.'), ('¡Listo!', 'Confirma en Booksy y recibe tu reserva al instante.')]))
    cuerpo = hero_pagina('bk-26', 'bk-12', 'Reservar', 'Reserva', 'tu momento', f'Elige uno o varios de los {TOTAL} tratamientos y ve directa al calendario con ellos ya seleccionados. Sin llamadas, sin esperas y con confirmación inmediata.', f'<a class="btn btn-oro" href="#carta">Ver la carta</a><a class="btn btn-linea" href="{wa()}" target="_blank" rel="noopener">{WA_SVG} Reservar por WhatsApp</a>')
    cuerpo += f'''<section class="sec-s noir oscuro"><div class="wrap"><ol class="proceso">{pasos}</ol></div></section>
<section class="sec crema" id="carta"><div class="wrap-s" style="width:min(1000px,92vw)"><div class="centro cab rv"><span class="eyebrow">Carta completa · {TOTAL} servicios</span><h2 class="titulo">¿Qué te <em>apetece</em> hoy?</h2></div>
<div class="filtros" data-objetivo="#bloques">{filtros}</div><div id="bloques">{bloques}</div>
<p class="nota">Precios y duraciones de la carta pública. Si dudas qué elegir, el asesoramiento por WhatsApp es gratuito.</p></div></section>
{cta_final("¿No sabes qué <em>elegir</em>?", "Escríbenos y te recomendamos el tratamiento ideal para ti, sin compromiso.")}'''
    escribir('reservar.html', head('Reservar cita · The Brows Studio BabyDoll', 'Reserva online tu cita en BabyDoll (Santa Cruz de Tenerife): cejas, pestañas, uñas, pedicura, faciales y micropigmentación. Carta completa con precios.') + nav('reservar.html') + cuerpo + pie())

def pagina_antes():
    ad = ''.join(ad_html(c, t, s, 'faciales') for c, t, s in [('a', 'Limpieza e higiene facial', 'Piel descongestionada y luminosa'), ('c', 'Cuidado de la piel', 'Textura y luminosidad'), ('d', 'Cuidado de la piel', 'Cuello y escote'), ('e', 'Limpieza profunda', 'Antes y después de la sesión')])
    cats = [('cejas', 'Cejas', ['bk-37', 'bk-21', 'bk-36', 'bk-40', 'bk-42', 'bk-34', 'bk-71', 'bk-62', 'bk-59', 'bk-60', 'bk-22', 'bk-18', 'bk-41', 'bk-05', 'bk-03']), ('pestanas', 'Pestañas', ['bk-50', 'bk-46', 'bk-28', 'bk-49']),
            ('unas', 'Uñas', ['bk-12', 'bk-01', 'bk-11', 'bk-26', 'bk-27', 'bk-38', 'bk-39', 'bk-43', 'bk-48', 'bk-55', 'bk-63', 'bk-68', 'bk-70', 'g-02', 'g-09', 'g-10', 'g-11', 'g-15']), ('pies', 'Pies', ['bk-53', 'bk-64', 'bk-16', 'bk-31', 'bk-47', 'bk-52', 'bk-57', 'bk-67', 'g-04', 'g-06']),
            ('piel', 'Piel', ['bk-13', 'bk-10', 'bk-17', 'bk-19', 'bk-20', 'bk-30', 'bk-35', 'bk-54', 'bk-69', 'bk-14', 'bk-65'])]
    gal = ''.join(f'<a href="{img(i)}" data-cat="{c}"><img src="{img(i)}" alt="Trabajo de BabyDoll: {n.lower()}" loading="lazy"></a>' for c, n, L in cats for i in L)
    filt = '<button class="on" data-f="todo">Todo</button>' + ''.join(f'<button data-f="{c}">{n}</button>' for c, n, _ in cats)
    cuerpo = hero_pagina('bk-13', 'bk-54', 'Resultados', 'Resultados', 'de cerca', 'Antes y después y trabajos reales de BabyDoll: cejas, uñas, pedicura y piel. Mira los detalles y decide con confianza.', f'<a class="btn btn-oro" href="#comparar">Ver comparativas</a><a class="btn btn-linea" href="#trabajos">Ver trabajos</a>')
    cuerpo += f'''<section class="sec crema" id="comparar"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">Desliza</span><h2 class="titulo">La magia de los <em>detalles</em></h2><p class="lead">Arrastra la línea dorada o usa las flechas del teclado.</p></div><div class="ad-grid">{ad}</div>
<p class="nota centro">Imágenes publicadas por el estudio. Los resultados pueden variar según cada piel. ¿Quieres ver ejemplos del tratamiento que te interesa? Pídelos por WhatsApp.</p></div></section>
<section class="sec noir oscuro" id="trabajos"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">Portafolio</span><h2 class="titulo">Trabajos <em>recientes</em></h2></div><div class="filtros" data-objetivo="#gal">{filt}</div><div class="galeria" id="gal" data-lb>{gal}</div></div></section>
{resenas_html()}{cta_final("Tu <em>transformación</em> empieza aquí")}'''
    escribir('antes-y-despues.html', head('Resultados y antes y después · BabyDoll', 'Trabajos reales de BabyDoll en Santa Cruz de Tenerife: cejas, pestañas, uñas Gel-X, pedicura y faciales, con comparativas antes y después.') + nav('antes-y-despues.html') + cuerpo + pie())

def pagina_adriana():
    tiempo = ''.join(f'<li class="rv"><small>{a}</small><b>{b}</b><p>{c}</p></li>' for a, b, c in [
        ('Primer paso', 'Escuchar antes de actuar', 'Cada cita empieza con una conversación: qué buscas, qué te gusta, qué rutina tienes.'),
        ('Diseño', 'Visagismo aplicado', 'Se miden y se estudian tus rasgos para proponer una forma de ceja que armonice con tu rostro.'),
        ('Técnica', 'Hilo de algodón orgánico', 'Precisión milimétrica, vello retirado de raíz y piel cuidada, sin cera ni cuchillas.'),
        ('Ampliación', 'Cejas, uñas, piel y micro', 'El estudio creció para cuidar la mirada, las manos y la piel en un mismo espacio.'),
        ('Compartir', 'Brows Masters', 'Adriana forma a otras profesionales en diseño de cejas con el método del estudio.')])
    cuerpo = hero_pagina('g-00', 'editorial-adriana', 'Adriana', 'Hola, soy', 'Adriana', 'Al frente de The Brows Studio BabyDoll. Especialista en diseño de cejas con hilo y encargada de que cada visita sea una experiencia cuidada de principio a fin.', f'<button class="btn btn-oro" data-abrir-cesta>{ico("cal")} Reserva conmigo</button><a class="btn btn-linea" href="{IG}" target="_blank" rel="noopener">{IG_SVG} Sígueme</a>')
    cuerpo += f'''<section class="sec crema"><div class="wrap grid-2"><div class="rv"><span class="eyebrow">Mi forma de trabajar</span><h2 class="titulo">Diseñar antes de <em>perfilar</em></h2>
<p class="lead">En una primera sesión me fijo en los rasgos de tu rostro y en la forma de tu mirada. Con esas medidas propongo un contorno y lo perfilo con hilo de algodón, pelo a pelo, hasta que la ceja se siente como tuya.</p>
<p style="margin-top:1rem;color:var(--tinta-2)">Si vienes por micropigmentación, empezamos siempre con una valoración para hablar del efecto que buscas, probar el diseño y resolver dudas sobre el color y los cuidados. Si vienes por uñas, pedicura o piel, escucho lo que necesitas y te aconsejo con sinceridad, aunque eso signifique recomendarte algo más sencillo.</p>
<div class="firma">Con cariño, Adriana</div></div>
<div class="rv-img" style="max-width:430px;margin-inline:auto;width:100%"><img src="{img("editorial-adriana")}" alt="Adriana apoyada en el mostrador de BabyDoll, bajo el letrero del estudio" loading="lazy" style="aspect-ratio:4/5;object-fit:cover;object-position:68% 50%;box-shadow:var(--sombra)"></div></div></section>
<section class="banda-foto"><img src="{img("editorial-adriana")}" alt="Recepción de The Brows Studio BabyDoll" loading="lazy"><div class="pie-banda rv"><span class="eyebrow">Te espero en</span><b>General Serrano 43 · Santa Cruz de Tenerife</b></div></section>
<section class="sec noir oscuro"><div class="wrap grid-2" style="align-items:start"><div class="rv"><span class="eyebrow">Método</span><h2 class="titulo">Un camino de <em>detalle</em></h2><p class="lead">Lo que ves en el estudio no es casualidad: protocolos claros, productos cuidados y una atención personalizada que se nota en cada cita.</p>
<div class="cifras"><div class="cifra"><b data-n="5.0">5,0</b><span>Valoración Booksy</span></div><div class="cifra"><b data-n="145">145</b><span>Opiniones</span></div><div class="cifra"><b data-n="{TOTAL}">{TOTAL}</b><span>Servicios</span></div></div></div><ol class="tiempo">{tiempo}</ol></div></section>
<section class="sec-s rosa"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">Qué te ofrezco</span><h2 class="titulo">Todo lo que <em>puedo hacer por ti</em></h2></div>{familias_grid()}</div></section>
<section class="ladrillo sec oscuro"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">El espacio</span><h2 class="titulo">Tu rincón de <em>desconexión</em></h2></div><div class="estudio"><figure class="g rv-img"><img src="{img("g-17")}" alt="Rincón del estudio" loading="lazy"></figure><figure class="rv-img"><img src="{img("g-13")}" alt="Interior" loading="lazy" style="aspect-ratio:16/10"></figure><figure class="rv-img"><img src="{img("g-16")}" alt="Rótulo" loading="lazy" style="aspect-ratio:16/10"></figure></div></div></section>
{resenas_html()}{cta_final("¿Nos <em>conocemos</em>?", "Reserva tu cita o escríbeme para un asesoramiento sin compromiso.")}'''
    escribir('sobre-adriana.html', head('Sobre Adriana · The Brows Studio BabyDoll', 'Conoce a Adriana, especialista en diseño de cejas con hilo y al frente de The Brows Studio BabyDoll en Santa Cruz de Tenerife.') + nav('sobre-adriana.html') + cuerpo + pie())

def pagina_galeria():
    nombres = [f'bk-{i:02d}' for i in range(1, 72) if i not in (6, 7, 8, 9)] + [f'g-{i:02d}' for i in range(20)] + [f'ig-{i:02d}' for i in range(0, 38, 2)]
    mapa = {}
    for c, L in [('cejas', ['bk-03', 'bk-04', 'bk-05', 'bk-15', 'bk-18', 'bk-21', 'bk-22', 'bk-34', 'bk-36', 'bk-37', 'bk-40', 'bk-41', 'bk-42', 'bk-59', 'bk-60', 'bk-62', 'bk-71', 'g-01', 'g-03', 'g-08', 'g-14']), ('pestanas', ['bk-28', 'bk-46', 'bk-49', 'bk-50']),
                 ('unas', ['bk-01', 'bk-02', 'bk-11', 'bk-12', 'bk-26', 'bk-27', 'bk-32', 'bk-38', 'bk-39', 'bk-43', 'bk-48', 'bk-55', 'bk-63', 'bk-68', 'bk-70', 'g-02', 'g-09', 'g-10', 'g-11', 'g-12', 'g-15']), ('pies', ['bk-16', 'bk-31', 'bk-47', 'bk-52', 'bk-53', 'bk-57', 'bk-58', 'bk-64', 'bk-67', 'g-04', 'g-06']),
                 ('piel', ['bk-10', 'bk-13', 'bk-14', 'bk-17', 'bk-19', 'bk-20', 'bk-23', 'bk-24', 'bk-25', 'bk-29', 'bk-30', 'bk-35', 'bk-51', 'bk-54', 'bk-56', 'bk-65', 'bk-69', 'g-07', 'g-18']), ('estudio', ['bk-00', 'g-00', 'g-05', 'g-13', 'g-16', 'g-17', 'g-19'])]:
        for i in L: mapa[i] = c
    items = [(n, mapa.get(n, 'redes')) for n in nombres if n in mapa or n.startswith('ig-')]
    gal = ''.join(f'<a href="{img(n)}" data-cat="{c}"><img src="{img(n)}" alt="Trabajo de BabyDoll" loading="lazy"></a>' for n, c in items)
    filt = ''.join(f'<button data-f="{a}" class="{"on" if a == "todo" else ""}">{b}</button>' for a, b in [('todo', 'Todo'), ('cejas', 'Cejas'), ('pestanas', 'Pestañas'), ('unas', 'Uñas'), ('pies', 'Pies'), ('piel', 'Piel'), ('estudio', 'El estudio'), ('redes', 'Instagram')])
    cuerpo = hero_pagina('g-16', 'bk-37', 'Galería', 'Nuestra', 'galería', f'{len(items)} fotos reales del estudio y sus trabajos. Filtra por tratamiento y toca cualquier imagen para verla en grande.', '<a class="btn btn-oro" href="#fotos">Ver fotos</a><a class="btn btn-linea" href="diario.html">Ver vídeos y redes</a>')
    cuerpo += f'''<section class="sec crema" id="fotos"><div class="wrap"><div class="filtros" data-objetivo="#gal">{filt}</div><div class="galeria" id="gal" data-lb>{gal}</div></div></section>
<section class="sec noir oscuro"><div class="wrap">{instagram_html(12)}</div></section>{cta_final()}'''
    escribir('galeria.html', head('Galería · The Brows Studio BabyDoll', 'Fotos reales de cejas, uñas Gel-X, pedicura, faciales y del estudio The Brows Studio BabyDoll en Santa Cruz de Tenerife.') + nav('galeria.html') + cuerpo + pie())

def pagina_diario():
    tts = list(TT.keys()); tt = ''.join(tt_card(k, i) for i, k in enumerate(tts))
    rl = ''.join(reel_card(c, i) for i, c in enumerate(IG_REELS[:8]))
    cuerpo = hero_pagina('g-19', 'bk-12', 'Redes', 'Instagram', 'y TikTok', 'Procesos, resultados y el día a día de BabyDoll. Reproduce los vídeos aquí mismo, abre los destacados y síguenos donde prefieras.', f'<a class="btn btn-ig" href="{IG}" target="_blank" rel="noopener">{IG_SVG} Instagram</a><a class="btn btn-tk" href="{TK}" target="_blank" rel="noopener">{TK_SVG} TikTok</a>')
    cuerpo += f'''<section class="sec noir oscuro"><div class="wrap">{instagram_html(18, False)}</div></section>
<section class="sec noir oscuro" style="padding-top:0"><div class="wrap"><div class="cab"><span class="eyebrow">TikTok</span><h2 class="titulo palabras">Vídeos de <em>TikTok</em></h2><p class="lead">{len(tts)} publicaciones del estudio. Pulsa para reproducir con el reproductor oficial.</p></div><div class="tt-grid">{tt}</div></div></section>
<section class="sec noir oscuro" style="padding-top:0"><div class="wrap"><div class="cab"><span class="eyebrow">Instagram</span><h2 class="titulo palabras">Reels del <em>estudio</em></h2><p class="lead">Pulsa un reel para verlo sin salir de la web. Si Instagram pide iniciar sesión, usa el botón «Instagram ↗».</p></div><div class="tt-grid">{rl}</div>
<div class="centro" style="margin-top:2.4rem"><a class="btn btn-ig" href="https://www.instagram.com/babydollstudio_/reels/" target="_blank" rel="noopener">{IG_SVG} Ver todos los reels</a></div></div></section>{cta_final()}'''
    escribir('diario.html', head('Redes y vídeos · The Brows Studio BabyDoll', 'Vídeos de TikTok, reels y destacados de Instagram de The Brows Studio BabyDoll: cejas, uñas, faciales y el día a día del estudio.') + nav('diario.html') + cuerpo + pie())

def pagina_formacion():
    temas = [('ojo', 'Visagismo aplicado a cejas', 'Cómo estudiar el rostro y decidir arco, longitud y grosor.'), ('hoja', 'Depilación con hilo', 'Técnica de hilo de algodón, tensión de la piel y precisión.'), ('gota', 'Henna Brows', 'Colorimetría, mezcla y aplicación del sombreado temporal.'), ('brillo', 'Lift Brows', 'Laminado de cejas: dirección del pelo, tiempos y fijación.')]
    t = ''.join(f'<div class="rv d{i % 3}">{ico(ic)}<h4>{a}</h4><p>{b}</p></div>' for i, (ic, a, b) in enumerate(temas))
    cuerpo = hero_pagina('g-05', 'bk-59', 'Formación', 'Brows', 'Masters', 'Dos días de formación en diseño de cejas con el método de trabajo del estudio. Para profesionales que quieren afinar su técnica.', f'<a class="btn btn-oro" href="{wa("Hola, me gustaría información sobre Brows Masters.")}" target="_blank" rel="noopener">{WA_SVG} Consultar fechas</a><a class="btn btn-linea" href="https://www.instagram.com/babydollstudio_/p/DVs6BpQjDM2/" target="_blank" rel="noopener">{IG_SVG} Ver el anuncio</a>')
    cuerpo += f'''<section class="sec crema"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">Programa</span><h2 class="titulo">Qué se <em>trabaja</em></h2></div><div class="ideal">{t}</div></div></section>
<section class="sec noir oscuro"><div class="wrap grid-2"><div class="rv"><span class="eyebrow">Cómo funciona</span><h2 class="titulo">Organiza tu <em>formación</em></h2><p class="lead">Las fechas, plazas y condiciones dependen de la convocatoria abierta. Escribe a Adriana por WhatsApp o por Instagram y te cuenta cuándo es la próxima edición y qué incluye.</p>
<div class="botones" style="margin-top:1.6rem"><a class="btn btn-wa" href="{wa("Hola, me gustaría información sobre Brows Masters.")}" target="_blank" rel="noopener">{WA_SVG} Escribir por WhatsApp</a></div></div>
<div class="faq rv d1"><details open><summary>¿Dónde consulto el programa completo?</summary><div class="r"><p>Adriana comparte el programa y las condiciones por WhatsApp o desde su cuenta de Instagram.</p></div></details><details><summary>¿Dónde veo las plazas disponibles?</summary><div class="r"><p>Consulta con el estudio la convocatoria abierta y sus fechas: las plazas son limitadas.</p></div></details><details><summary>¿Es solo para profesionales?</summary><div class="r"><p>Está pensada para quien quiere trabajar el diseño de cejas con hilo. Pregunta por tu caso y te orientamos.</p></div></details></div></div></section>
{cta_final("Aprende el <em>método</em>", "Escríbenos para conocer la próxima edición de Brows Masters.")}'''
    escribir('formacion.html', head('Formación Brows Masters · BabyDoll', 'Brows Masters: formación de diseño de cejas con hilo, Henna Brows y Lift Brows en The Brows Studio BabyDoll, Santa Cruz de Tenerife.') + nav('formacion.html') + cuerpo + pie())

def pagina_cuidados():
    bloques = ''
    for i, f in enumerate(FAMILIAS):
        bloques += f'''<details class="rv" {"open" if i == 0 else ""}><summary>{e(f["nombre"])}</summary><div class="r"><div class="cuidados" style="margin-top:.5rem"><div><h4><span>ANTES</span></h4><ul class="lista-oro">{''.join(f"<li>{e(x)}</li>" for x in f["antes"])}</ul></div><div><h4><span>DESPUÉS</span></h4><ul class="lista-oro">{''.join(f"<li>{e(x)}</li>" for x in f["despues"])}</ul></div></div><p style="margin-top:1rem"><a class="link-oro" href="{f["slug"]}.html">Ver tratamiento</a></p></div></details>'''
    cuerpo = hero_pagina('bk-14', 'bk-21', 'Cuidados', 'Guía de', 'cuidados', 'Cómo preparar tu cita y cómo cuidar tu resultado en casa. Consejos generales: Adriana te dará las indicaciones concretas para tu caso.', f'<a class="btn btn-oro" href="#guia">Ver la guía</a><a class="btn btn-linea" href="{wa("¡Hola! Tengo una duda sobre los cuidados de mi tratamiento:")}" target="_blank" rel="noopener">{WA_SVG} Tengo una duda</a>')
    cuerpo += f'''<section class="sec crema" id="guia"><div class="wrap-s" style="width:min(900px,92vw)"><div class="centro cab rv"><span class="eyebrow">Con cuidado y cariño</span><h2 class="titulo">Tu resultado, <em>en tus manos</em></h2><p class="lead">Un buen cuidado es la mitad del resultado. Aquí tienes, tratamiento a tratamiento, lo que conviene hacer antes y después.</p></div><div class="faq">{bloques}</div></div></section>{cta_final()}'''
    escribir('cuidados.html', head('Cuidados antes y después · BabyDoll', 'Guía de cuidados para cejas, pestañas, uñas, pedicura, faciales y micropigmentación en BabyDoll.') + nav('cuidados.html') + cuerpo + pie())

def pagina_gracias():
    botones = f'<a class="btn btn-oro" href="servicios.html">{ico("cal")} Ver tratamientos</a>'
    cuerpo = hero_pagina('v1-pared', None, 'Gracias', 'Gracias', 'por reservar', 'Tu cita está en marcha. Esto es lo que conviene saber antes de venir.', botones) + X.gracias_cuerpo(hero_pagina, ico, wa('¡Hola! Acabo de reservar y tengo una duda.'), DIR, WA_SVG) + cta_final()
    escribir('gracias.html', head('Gracias por reservar · BabyDoll', 'Qué hacer antes de tu cita en The Brows Studio BabyDoll.') + nav('gracias.html') + cuerpo + pie())

def pagina_contacto():
    faq = [('¿Dónde está exactamente el estudio?', f'En {DIR}. Busca el número 43 de General Serrano: BabyDoll ocupa el local 3, con el rótulo negro y dorado.'),
           ('¿Cómo puedo reservar?', 'Online desde esta web (eliges tus tratamientos y se abre la agenda de Booksy) o por WhatsApp al 691 760 676.'),
           ('¿Qué elijo si es mi primera vez con hilo?', 'La cita «Diseño + depilación»: Adriana estudia tu rostro, diseña la ceja y la perfila con hilo de algodón.'),
           ('¿Dónde consulto o gestiono mis citas?', 'Booksy muestra tu reserva y las opciones de gestión disponibles desde tu confirmación.'),
           ('¿Puedo consultar antes de reservar micropigmentación?', 'Sí. La carta incluye una cita de valoración para hablar del diseño y el color antes de decidir.'),
           ('¿Cómo se paga?', 'En efectivo en el local. Si prefieres otra forma de pago, consúltalo con el estudio antes de tu cita.')]
    faq_h = ''.join(f'<details class="rv"><summary>{e(q)}</summary><div class="r"><p>{e(r)}</p></div></details>' for q, r in faq)
    cuerpo = hero_pagina('g-19', 'g-16', 'Contacto', 'Hablemos,', 'te esperamos', 'En el centro de Santa Cruz de Tenerife. Escríbenos por WhatsApp, llámanos o reserva online cuando quieras.', f'<a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{WA_SVG} WhatsApp</a><button class="btn btn-oro" data-abrir-cesta>Reservar online</button><a class="btn btn-linea" href="tel:+{WA}">{ico("tel")} Llamar</a>')
    cuerpo += ubicacion_html() + f'''<section class="sec crema"><div class="wrap-s"><div class="centro cab rv"><span class="eyebrow">Antes de venir</span><h2 class="titulo">Preguntas <em>frecuentes</em></h2></div><div class="faq">{faq_h}</div></div></section>
<section class="sec noir oscuro"><div class="wrap">{instagram_html(6)}</div></section>{cta_final()}'''
    escribir('contacto.html', head('Contacto y ubicación · The Brows Studio BabyDoll', f'The Brows Studio BabyDoll: {DIR}. Tel. y WhatsApp {TEL}. Horario, mapa y cómo llegar.') + nav('contacto.html') + cuerpo + pie())

if __name__ == '__main__':
    import og as _og; _og.generar(FAMILIAS)
    pagina_inicio()
    for f in FAMILIAS: pagina_familia(f)
    pagina_gracias(); pagina_servicios(); pagina_reservar(); pagina_antes(); pagina_adriana(); pagina_galeria(); pagina_diario(); pagina_formacion(); pagina_cuidados(); pagina_contacto()
