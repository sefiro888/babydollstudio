# -*- coding: utf-8 -*-
"""Piezas extra: test de tratamiento, tabla de cejas, glosario, FAQ general, muro de Instagram,
página de gracias, botón de seguir y ajuste de animaciones."""
import json, html, os

def e(t): return html.escape(str(t), quote=True)

IG = 'https://www.instagram.com/babydollstudio_/'

# --- test "¿Qué me conviene?" -------------------------------------------------
# zona -> (rápido, duradero, completo)
TEST = {
    'cejas': ('diseno-de-cejas', 'henna-brows', 'lift-brows-con-color'),
    'pestanas': ('lash-lift', 'lash-lift', 'lash-lift'),
    'manos': ('manicura-express', 'manicura-semipermanente', 'primera-puesta-gel-x'),
    'pies': ('pies-cortar-limar', 'pedicura-semipermanente', 'pedicura-spa'),
    'piel': ('limpieza-facial', 'peeling-facial', 'dermapen-facial'),
    'micro': ('valoracion-micro', 'valoracion-micro', 'valoracion-micro'),
}
ZONAS = [('cejas', 'Cejas'), ('pestanas', 'Pestañas'), ('manos', 'Manos y uñas'), ('pies', 'Pies'), ('piel', 'Piel del rostro'), ('micro', 'Cejas o labios permanentes')]
ESTILOS = [(0, 'Algo rápido y natural', 'Salgo con la mejor versión de hoy'), (1, 'Que me dure bastante', 'Quiero olvidarme unas semanas'), (2, 'La experiencia completa', 'Me apetece mimarme y ver el máximo resultado')]
PRIMERA = [('si', 'Es mi primera vez'), ('no', 'Ya vengo de vez en cuando')]

def quiz_html():
    zs = ''.join(f'<button type="button" data-v="{k}">{e(n)}</button>' for k, n in ZONAS)
    es = ''.join(f'<button type="button" data-v="{k}"><b>{e(n)}</b><small>{e(d)}</small></button>' for k, n, d in ESTILOS)
    ps = ''.join(f'<button type="button" data-v="{k}">{e(n)}</button>' for k, n in PRIMERA)
    return f'''<section class="sec rosa quiz-sec" id="test"><div class="wrap-s"><div class="centro cab rv"><span class="eyebrow">Tres preguntas</span><h2 class="titulo">¿Qué te <em>conviene</em>?</h2><p class="lead">Respóndelas y te sugerimos el tratamiento ideal. Después lo reservas en un toque.</p></div>
<div class="quiz rv d1" data-test='{e(json.dumps(TEST))}'>
 <div class="q-prog"><i></i></div>
 <div class="q-paso on" data-p="0"><h3>¿Qué quieres cuidar hoy?</h3><div class="q-ops">{zs}</div></div>
 <div class="q-paso" data-p="1"><h3>¿Qué buscas?</h3><div class="q-ops q-ops-col">{es}</div></div>
 <div class="q-paso" data-p="2"><h3>¿Has estado antes en BabyDoll?</h3><div class="q-ops">{ps}</div></div>
 <div class="q-res" aria-live="polite"></div>
 <button type="button" class="q-reiniciar" hidden>↺ Empezar de nuevo</button>
</div></div></section>'''

# --- cejas: hilo vs cera vs pinzas -------------------------------------------
def tabla_cejas():
    filas = [
        ('Precisión', 'Muy alta: se retira vello fino y se define el borde', 'Media: depende del pulso y del tipo de cera', 'Alta pelo a pelo, pero lenta'),
        ('Piel sensible', 'Sin productos sobre la piel, suele sentarle bien', 'Puede irritar o enrojecer más', 'Tirón repetido, molesta si se hace mucho'),
        ('Duración', 'Unas 3–4 semanas, según el crecimiento', 'Similar, 3–4 semanas', 'Rápida recaída del vello fino'),
        ('Vello fino y bozo', 'Lo retira muy bien', 'Lo retira, con riesgo de enrojecimiento', 'Casi imposible de abarcar'),
        ('Resultado', 'Forma limpia y duradera con diseño personalizado', 'Correcto, algo menos definido', 'Para retoques puntuales'),
    ]
    tr = ''.join(f'<tr><th scope="row">{e(a)}</th><td class="gana">{e(b)}</td><td>{e(c)}</td><td>{e(d)}</td></tr>' for a, b, c, d in filas)
    return f'''<section class="sec crema" id="comparativa"><div class="wrap-s"><div class="centro cab rv"><span class="eyebrow">Para elegir bien</span><h2 class="titulo">Hilo, cera o <em>pinzas</em></h2><p class="lead">Es una guía general: en tu cita Adriana ve tu piel y tu vello y te recomienda lo mejor para ti.</p></div>
<div class="scroll-x rv d1"><table class="tabla tabla-comp"><thead><tr><th></th><th>Hilo (nuestro método)</th><th>Cera</th><th>Pinzas</th></tr></thead><tbody>{tr}</tbody></table></div></div></section>'''

# --- glosario ------------------------------------------------------------------
TERMINOS = [
    ('Diseño de cejas', 'Estudio de tu rostro para decidir la forma, el grosor y el arco que mejor te favorecen antes de retirar el vello.'),
    ('Hilo', 'Técnica de depilación con un hilo de algodón que arrastra el vello desde la raíz con mucha precisión y sin productos sobre la piel.'),
    ('Henna Brows', 'Tinte vegetal que colorea el vello y deja un efecto de sombra en la piel. Es temporal y se difumina con el tiempo.'),
    ('Lift Brows', 'Laminado que peina el vello hacia arriba para dar volumen y un efecto de ceja más densa y ordenada.'),
    ('Lash Lift', 'Tratamiento que riza y eleva la pestaña natural, a veces con tinte, para una mirada más abierta sin extensiones.'),
    ('Semipermanente', 'Esmalte en gel que se seca con luz LED y mantiene el brillo y el color durante semanas.'),
    ('Gel-X', 'Sistema de extensiones de uña con tips de gel, ligeras y flexibles, que aportan longitud y forma.'),
    ('Nivelación', 'Capa fina de base que iguala la superficie de la uña natural antes del color para un acabado más liso y resistente.'),
    ('Pedicura spa', 'Pedicura con una fase de mimo extra: exfoliación e hidratación además del cuidado habitual de las uñas.'),
    ('Peeling facial', 'Exfoliación controlada que renueva la capa superficial de la piel y mejora la textura y la luminosidad.'),
    ('Dermapen', 'Dispositivo con microagujas que estimula la renovación de la piel y ayuda a mejorar su aspecto con una serie de sesiones.'),
    ('Micropigmentación', 'Técnica que deposita pigmento en la piel para definir cejas o labios con efecto duradero. Se valora siempre en una cita previa.'),
]
def glosario_html():
    d = ''.join(f'<div class="termino rv d{i % 3}"><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for i, (a, b) in enumerate(TERMINOS))
    return f'''<section class="sec noir" id="glosario"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">Glosario</span><h2 class="titulo">Palabras que <em>oirás</em> en el estudio</h2></div><dl class="glosario">{d}</dl></div></section>'''

# --- preguntas frecuentes generales ---------------------------------------------
FAQ_G = [
    ('¿Cómo reservo?', 'Elige tu tratamiento, pulsa Reservar y escoge día y hora en la agenda oficial de Booksy. También puedes escribirnos por WhatsApp.'),
    ('¿Puedo cambiar o cancelar mi cita?', 'Sí. Avísanos cuanto antes por WhatsApp o desde el enlace de tu confirmación de Booksy para poder ofrecer ese hueco a otra persona.'),
    ('¿Qué pasa si llego tarde?', 'Escríbenos para avisar. Según la agenda del día intentaremos mantener tu cita o ajustar el tratamiento.'),
    ('¿Dónde estáis?', 'En Calle General Serrano 43, local 3, en Santa Cruz de Tenerife.'),
    ('¿Los precios son definitivos?', 'Son los precios base de la carta pública. El importe final lo confirma la agenda al reservar.'),
    ('¿Puedo reservar varios tratamientos en la misma visita?', 'Sí. Puedes añadir varios a la cesta y verás el total y la duración antes de elegir hora.'),
]
def faq_general():
    d = ''.join(f'<details class="rv"><summary>{e(q)}</summary><div class="r"><p>{e(r)}</p></div></details>' for q, r in FAQ_G)
    return f'''<section class="sec crema" id="faq-general"><div class="wrap-s"><div class="centro cab rv"><span class="eyebrow">Dudas frecuentes</span><h2 class="titulo">Lo que más nos <em>preguntan</em></h2></div><div class="faq rv d1">{d}</div></div></section>'''

# --- muro de Instagram + contador ---------------------------------------------
def redes_datos():
    p = os.path.join(os.path.dirname(__file__), '..', 'data', 'redes.json')
    try: return json.load(open(p, encoding='utf-8'))
    except Exception: return {}

def contador_html():
    d = redes_datos(); partes = []
    for k, n in (('instagram', 'seguidores en Instagram'), ('tiktok', 'seguidores en TikTok'), ('google', 'opiniones en Google')):
        v = d.get(k)
        if isinstance(v, int) and v > 0: partes.append(f'<div><b data-cuenta="{v}">{v}</b><span>{n}</span></div>')
    if not partes: return ''
    return f'<div class="stats-redes rv">{"".join(partes)}</div>' + (f'<p class="nota-stats">Datos a {e(d.get("fecha", ""))}</p>' if d.get('fecha') else '')

def muro_html():
    return f'''{contador_html()}<div class="muro-ig rv" data-muro="{IG}embed/"><div class="muro-cab"><span class="punto-vivo"></span><b>En directo desde Instagram</b></div>
<p>Se carga desde Instagram cuando lo pides, para respetar tu privacidad.</p><button type="button" class="btn btn-oro muro-btn">Cargar el muro</button></div>'''

# --- página de gracias ---------------------------------------------------------
def gracias_cuerpo(hero_fn, ico, wa_url, DIR, WA_SVG):
    pasos = [
        ('Revisa tu confirmación', 'Booksy te envía un correo y un mensaje con el día, la hora y el tratamiento. Guárdalo: desde ahí puedes cambiar la cita.'),
        ('Llega unos minutos antes', 'Estamos en General Serrano 43, local 3, con el rótulo negro y dorado. Si es tu primera vez, te recibimos con calma.'),
        ('Cuéntanos tus dudas', 'Si tienes alergias, estás embarazada o tomas medicación, díselo a Adriana antes de empezar.'),
    ]
    p = ''.join(f'<li class="rv d{i % 3}"><h4>{e(t)}</h4><p>{e(d)}</p></li>' for i, (t, d) in enumerate(pasos))
    antes = [
        ('Cejas', 'Ven sin maquillaje en la zona y sin haberte depilado los días previos para ver tu forma natural.'),
        ('Pestañas', 'Llega sin máscara ni lentillas si es posible, y con las pestañas limpias.'),
        ('Uñas', 'No hace falta que hagas nada. Si traes semipermanente de otro sitio, avísanos para retirarlo.'),
        ('Faciales y micro', 'Evita el sol intenso y los ácidos en los días anteriores y consúltanos tus dudas.'),
    ]
    a = ''.join(f'<div class="rv d{i % 3}"><h4>{e(t)}</h4><p>{e(d)}</p></div>' for i, (t, d) in enumerate(antes))
    return f'''<section class="sec crema"><div class="wrap-s"><div class="centro cab rv"><span class="eyebrow">Tres pasos</span><h2 class="titulo">Todo listo para <em>tu cita</em></h2></div><ol class="pasos">{p}</ol></div></section>
<section class="sec noir oscuro"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">Antes de venir</span><h2 class="titulo">Prepárate según tu <em>tratamiento</em></h2></div><div class="grid-4 gracias-ant">{a}</div>
<div class="centro rv" style="margin-top:2.6rem"><a class="btn btn-oro" href="{wa_url}" target="_blank" rel="noopener">{WA_SVG} Escríbenos por WhatsApp</a> <a class="btn btn-linea" href="cuidados.html">Guía de cuidados</a></div></div></section>'''

# --- inyecciones globales --------------------------------------------------------
SEGUIR = f'''<a class="seguir-flota" href="{IG}" target="_blank" rel="noopener" aria-label="Seguir a @babydollstudio_ en Instagram"><span>Síguenos</span> <b>@babydollstudio_</b></a>'''
AJUSTE = '''<div class="ajuste-mov"><button type="button" class="btn-mov" aria-pressed="false">Reducir animaciones</button><a href="gracias.html">¿Ya has reservado?</a><a href="servicios.html#glosario">Glosario</a></div>'''
