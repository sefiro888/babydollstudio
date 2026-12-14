/* The Brows Studio BabyDoll — interacción */
(() => {
  const $ = (s, c = document) => c.querySelector(s), $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const reducido = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const CFG = window.BD || {}, CARTA = window.CARTA || [], porId = Object.fromEntries(CARTA.map(s => [s.k, s]));

  /* ---------- Polvo dorado ---------- */
  const polvo = (cv, n = 70) => {
    if (!cv || reducido) return { stop() {} };
    const ctx = cv.getContext('2d'), dpr = Math.min(2, devicePixelRatio || 1);
    let W, H, run = true;
    const size = () => { const r = cv.getBoundingClientRect(); W = cv.width = r.width * dpr; H = cv.height = r.height * dpr; };
    size(); addEventListener('resize', size);
    const P = Array.from({ length: n }, () => ({ x: Math.random(), y: Math.random(), r: Math.random() * 1.5 + .4, v: Math.random() * .0007 + .00015, f: Math.random() * 6.3, a: Math.random() * .55 + .25 }));
    const loop = t => {
      if (!run) return; ctx.clearRect(0, 0, W, H);
      for (const p of P) {
        p.y -= p.v; if (p.y < -.03) { p.y = 1.03; p.x = Math.random(); }
        const tw = .45 + .55 * Math.sin(t / 650 + p.f);
        ctx.beginPath(); ctx.fillStyle = `rgba(236,208,140,${p.a * tw})`; ctx.shadowColor = 'rgba(239,217,154,.9)'; ctx.shadowBlur = 7 * dpr;
        ctx.arc(p.x * W + Math.sin(t / 2200 + p.f) * 18 * dpr, p.y * H, p.r * dpr, 0, 6.29); ctx.fill();
      }
      requestAnimationFrame(loop);
    };
    requestAnimationFrame(loop);
    return { stop() { run = false; ctx.clearRect(0, 0, W, H); } };
  };
  $$('.hero .polvo').filter(c => !c.closest('.portada')).forEach(c => polvo(c, 50));

  /* ---------- Intro: la pared del estudio ---------- */
  const intro = $('#intro');
  const revelarHero = () => $$('.hero .rv,.hero .rv-img,.hero .palabras').forEach(el => el.classList.add('visto'));
  if (intro) {
    if (sessionStorage.getItem('bd-intro') || reducido) { intro.classList.add('fuera'); setTimeout(revelarHero, 100); }
    else {
      document.body.classList.add('intro-on');
      const p = polvo($('.polvo', intro), 26); let hecho = false;
      const cerrar = () => {
        if (hecho) return; hecho = true; sessionStorage.setItem('bd-intro', '1');
        intro.classList.add('salida'); setTimeout(revelarHero, 350);
        setTimeout(() => { document.body.classList.remove('intro-on'); intro.classList.add('fuera'); p.stop(); }, 1250);
      };
      setTimeout(cerrar, 4600);
      intro.addEventListener('click', cerrar);
    }
  } else setTimeout(revelarHero, 120);

  /* ---------- Portadas del inicio ---------- */
  $$('.portada[data-video]').forEach(sec => { sec.dataset.pendiente = '1'; });
  const portadas = $$('.portada').filter(p => !p.dataset.pendiente);
  const vids = $$('.portada[data-video]');
  if (portadas.length) {
    let pol = null, tSlide = null, total = portadas.length, pedida = 0, mostrarVideo = null;
    vids.forEach(sec => { const movil = matchMedia('(max-width:760px)').matches && sec.dataset.videoMovil; const url = movil || sec.dataset.video; fetch(url, { method: 'HEAD' }).then(r => { const v = $('video', sec); if (!r.ok || !v) return; if (movil && sec.dataset.posterMovil) v.poster = sec.dataset.posterMovil; v.src = url; v.preload = 'auto'; portadas.push(sec); portadas.sort((x, y) => +x.dataset.portada - +y.dataset.portada); total = portadas.length; const tl = $('.sp-txt b'); if (tl) tl.textContent = tl.textContent.replace(/^(\d+)\/\d+/, '$1/' + total); if (pedida === +sec.dataset.portada && mostrarVideo) mostrarVideo(pedida); }).catch(() => {}); });
    const slides = sec => {
      clearInterval(tSlide);
      const sl = $$('.slide', sec), caps = $$('.sl-cap', sec), dots = $$('.sl-dot', sec);
      if (!sl.length) return; let i = 0;
      const ir = n => { i = (n + sl.length) % sl.length; [sl, caps, dots].forEach(g => g.forEach((x, k) => x.classList.toggle('on', k === i))); dots.forEach(d => { const b = $('i', d); b.style.animation = 'none'; void b.offsetWidth; b.style.animation = ''; }); };
      const arranca = () => { clearInterval(tSlide); tSlide = setInterval(() => ir(i + 1), 6000); };
      dots.forEach((d, k) => d.onclick = () => { ir(k); arranca(); });
      caps.forEach((c, k) => c.addEventListener('mouseenter', () => { ir(k); arranca(); }));
      ir(0); arranca();
    };
    const mostrar = n => {
      n = ((n - 1 + total) % total) + 1;
      portadas.forEach(p => { const on = +p.dataset.portada === n; p.hidden = !on; if (!on) $$('video', p).forEach(v => v.pause()); });
      const secV = portadas.find(p => +p.dataset.portada === n); $$('video', secV).forEach(v => { v.muted = true; v.play().catch(() => {}); });
      const sec = portadas.find(p => +p.dataset.portada === n);
      $$('.rv,.rv-img,.palabras', sec).forEach(el => el.classList.remove('visto'));
      requestAnimationFrame(() => setTimeout(() => $$('.rv,.rv-img,.palabras', sec).forEach(el => el.classList.add('visto')), 60));
      pol?.stop(); pol = $('.polvo', sec) ? polvo($('.polvo', sec), 50) : null;
      slides(sec);
      const t = $('.sp-txt b'); if (t) t.textContent = `${n}/${total} · ${sec.dataset.nombre}`;
      return n;
    };
    let guardada = 1; try { guardada = localStorage.getItem('bd-portada') || 1; } catch (e) {}
    pedida = +(new URLSearchParams(location.search).get('portada') || guardada);
    let actual = mostrar(pedida);
    const recordar = () => { try { localStorage.setItem('bd-portada', actual); } catch (e) {} };
    $('.sp-ant')?.addEventListener('click', () => { actual = mostrar(actual - 1); recordar(); scrollTo({ top: 0 }); });
    $('.sp-sig')?.addEventListener('click', () => { actual = mostrar(actual + 1); recordar(); scrollTo({ top: 0 }); });
    mostrarVideo = n => { actual = mostrar(n); };
    const selp = $('.selector-portada');
    addEventListener('scroll', () => selp?.classList.toggle('oculto', scrollY > innerHeight * .7), { passive: true });
  }

  /* ---------- Toque premium: progreso y parallax ---------- */
  const barraP = document.createElement('div'); barraP.className = 'progreso-scroll'; document.body.appendChild(barraP);
  const pares = $$('.banda-foto img, .manifiesto .foto img, .marco-hero img');
  pares.forEach(i => i.dataset.par = '1');
  let tickP = false;
  const frame = () => {
    tickP = false;
    const h = document.documentElement.scrollHeight - innerHeight; barraP.style.transform = `scaleX(${h > 0 ? Math.min(1, scrollY / h) : 0})`;
    if (!reducido) pares.forEach(i => { const r = i.parentElement.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) return; const k = (r.top + r.height / 2 - innerHeight / 2) / innerHeight; i.style.transform = `translate3d(0,${(-k * 34).toFixed(1)}px,0)`; });
  };
  addEventListener('scroll', () => { if (!tickP) { tickP = true; requestAnimationFrame(frame); } }, { passive: true }); frame();

  /* ---------- Cabecera, menú ---------- */
  const top = $('.top'), flot = $('.flotante'), carril = $('.carril');
  const onScroll = () => { const y = scrollY; top?.classList.toggle('solido', y > 40); flot?.classList.toggle('on', y > innerHeight * .6); carril?.classList.toggle('on', y > innerHeight * .6); };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  $('.hamb')?.addEventListener('click', () => document.body.classList.toggle('menu-abierto'));
  $$('.movil a').forEach(a => a.addEventListener('click', () => document.body.classList.remove('menu-abierto')));

  /* ---------- Revelados ---------- */
  $$('.palabras').forEach(el => {
    el.innerHTML = el.innerHTML.split(/(<[^>]+>|\s+)/).map(t => (!t.trim() || t.startsWith('<')) ? t : `<span class="w"><span>${t}</span></span>`).join('');
    $$('.w>span', el).forEach((s, i) => s.style.transitionDelay = (i * .06) + 's');
  });
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('visto'); io.unobserve(e.target); } }), { threshold: .12, rootMargin: '0px 0px -40px 0px' });
  $$('.rv,.rv-img,.palabras').filter(el => !el.closest('.hero')).forEach(el => io.observe(el));
  const repaso = () => $$('.rv:not(.visto),.rv-img:not(.visto),.palabras:not(.visto)').forEach(el => { if (el.closest('.hero')) return; if (el.getBoundingClientRect().top < innerHeight * .95) el.classList.add('visto'); });
  let tR = 0; addEventListener('scroll', () => { if (tR) return; tR = setTimeout(() => { tR = 0; repaso(); }, 90); }, { passive: true });
  addEventListener('pageshow', repaso); setTimeout(repaso, 1500);

  /* ---------- Contadores ---------- */
  const ioC = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return; ioC.unobserve(e.target);
    const el = e.target, fin = parseFloat(el.dataset.n), dec = (el.dataset.n.split('.')[1] || '').length, suf = el.dataset.suf || '', t0 = performance.now();
    const paso = t => { const k = Math.min(1, (t - t0) / 1800), v = fin * (1 - Math.pow(1 - k, 3)); el.textContent = v.toFixed(dec).replace('.', ',') + suf; if (k < 1) requestAnimationFrame(paso); };
    requestAnimationFrame(paso);
  }), { threshold: .5 });
  $$('[data-n]').forEach(el => ioC.observe(el));

  /* ---------- Antes / después ---------- */
  $$('.ad').forEach(ad => {
    const set = x => { const r = ad.getBoundingClientRect(); ad.style.setProperty('--p', Math.max(2, Math.min(98, (x - r.left) / r.width * 100)) + '%'); };
    let on = false;
    ad.addEventListener('pointerdown', e => { on = true; ad.setPointerCapture(e.pointerId); set(e.clientX); });
    ad.addEventListener('pointermove', e => { if (on) set(e.clientX); });
    ad.addEventListener('pointerup', () => on = false);
    ad.tabIndex = 0; ad.setAttribute('role', 'slider'); ad.setAttribute('aria-label', 'Comparador antes y después');
    ad.addEventListener('keydown', e => { const p = parseFloat(getComputedStyle(ad).getPropertyValue('--p')) || 50; if (e.key === 'ArrowLeft') ad.style.setProperty('--p', Math.max(2, p - 5) + '%'); if (e.key === 'ArrowRight') ad.style.setProperty('--p', Math.min(98, p + 5) + '%'); });
    const demo = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting || reducido) return; demo.disconnect(); let t0 = null; const a = t => { t0 ??= t; const k = (t - t0) / 1600; ad.style.setProperty('--p', (50 + Math.sin(k * Math.PI * 2) * 22 * (1 - Math.min(k, 1))) + '%'); if (k < 1) requestAnimationFrame(a); else ad.style.setProperty('--p', '50%'); }; requestAnimationFrame(a); }), { threshold: .6 });
    demo.observe(ad);
  });

  /* ---------- Índice (scrollspy) ---------- */
  const ind = $$('.indice a[href^="#"]');
  if (ind.length) {
    const ioI = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) ind.forEach(a => a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id)); }), { rootMargin: '-45% 0px -50% 0px' });
    ind.forEach(a => { const s = $(a.getAttribute('href')); s && ioI.observe(s); });
  }

  /* ---------- Filtros + lightbox ---------- */
  $$('.filtros,.tabs[data-objetivo]').forEach(f => f.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    $$('button', f).forEach(x => x.classList.toggle('on', x === b));
    const cat = b.dataset.f, obj = $(f.dataset.objetivo);
    $$('[data-cat]', obj).forEach(it => it.classList.toggle('oculto', cat !== 'todo' && !it.dataset.cat.split(' ').includes(cat)));
  }));
  const lb = $('.lightbox');
  if (lb) {
    let lista = [], i = 0;
    const ver = () => { if (!lista[i]) return; $('img', lb).src = lista[i].href; };
    document.addEventListener('click', e => {
      const a = e.target.closest('[data-lb] a'); if (!a) return; e.preventDefault();
      lista = $$('a', a.closest('[data-lb]')).filter(x => !x.classList.contains('oculto')); i = lista.indexOf(a); ver(); lb.classList.add('on');
    });
    $('.cerrar', lb).onclick = () => lb.classList.remove('on');
    $('.ant', lb).onclick = () => { i = (i - 1 + lista.length) % lista.length; ver(); };
    $('.sig', lb).onclick = () => { i = (i + 1) % lista.length; ver(); };
    lb.addEventListener('click', e => { if (e.target === lb) lb.classList.remove('on'); });
    addEventListener('keydown', e => { if (!lb.classList.contains('on')) return; if (e.key === 'Escape') lb.classList.remove('on'); if (e.key === 'ArrowLeft') $('.ant', lb).click(); if (e.key === 'ArrowRight') $('.sig', lb).click(); });
  }

  /* ---------- Vídeos de TikTok / Instagram bajo demanda ---------- */
  document.addEventListener('click', e => {
    const t = e.target.closest('.tt[data-embed]'); if (!t || t.querySelector('iframe') || e.target.closest('.abrir')) return;
    const f = document.createElement('iframe'); f.src = t.dataset.embed; f.allow = 'autoplay; encrypted-media; fullscreen'; f.allowFullscreen = true; f.title = t.dataset.titulo || 'Vídeo';
    t.appendChild(f); $('.play', t)?.remove();
  });

  /* ---------- Visor de destacados ---------- */
  const visor = $('.visor');
  if (visor && window.HISTORIAS) {
    let h = null, i = 0, timer = null;
    const caja = $('.caja', visor), barras = $('.barras', visor);
    const mostrar = () => {
      clearTimeout(timer); $$('img.fotoh', caja).forEach(x => x.remove());
      barras.innerHTML = h.items.map((_, k) => `<i><b style="width:${k < i ? 100 : 0}%"></b></i>`).join('');
      const img = document.createElement('img'); img.className = 'fotoh'; img.src = h.items[i]; img.alt = h.t; caja.prepend(img);
      $$('b', barras)[i].animate([{ width: '0%' }, { width: '100%' }], { duration: 4200, fill: 'forwards' });
      timer = setTimeout(sig, 4200);
    };
    const sig = () => { i++; if (i >= h.items.length) return cerrarV(); mostrar(); };
    const ant = () => { i = Math.max(0, i - 1); mostrar(); };
    const cerrarV = () => { clearTimeout(timer); visor.classList.remove('on'); };
    $$('[data-historia]').forEach(b => b.addEventListener('click', () => { h = window.HISTORIAS[b.dataset.historia]; i = 0; $('.t-h', visor).textContent = h.t; $('.p-h', visor).textContent = h.d; $('.l-h', visor).href = h.u; visor.classList.add('on'); mostrar(); }));
    $('.zona.der', visor).onclick = sig; $('.zona.izq', visor).onclick = ant; $('.cerrar', visor).onclick = cerrarV;
    visor.addEventListener('click', e => { if (e.target === visor) cerrarV(); });
    addEventListener('keydown', e => { if (!visor.classList.contains('on')) return; if (e.key === 'Escape') cerrarV(); if (e.key === 'ArrowRight') sig(); if (e.key === 'ArrowLeft') ant(); });
  }

  /* ---------- Horario: abierto ahora ---------- */
  const H = { 0: null, 1: [[10, 13], [13.5, 17]], 2: [[10, 13], [13.5, 17]], 3: [[10, 13], [13.5, 17]], 4: [[10, 13], [13.5, 17]], 5: [[10, 13], [13.5, 17]], 6: [[10, 14]] };
  const dias = ['domingo', 'lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado'];
  const hm = n => { const h = Math.floor(n), m = Math.round((n - h) * 60); return h + ':' + String(m).padStart(2, '0'); };
  const estadoTxt = () => {
    const a = new Date(), d = a.getDay(), h = a.getHours() + a.getMinutes() / 60;
    // hora de Canarias
    const c = new Date(a.toLocaleString('en-US', { timeZone: 'Atlantic/Canary' })), dc = c.getDay(), hc = c.getHours() + c.getMinutes() / 60;
    const tr = H[dc] || [];
    for (const [ini, fin] of tr) if (hc >= ini && hc < fin) return { on: true, txt: `Abierto ahora · hasta las ${hm(fin)}` };
    for (const [ini] of tr) if (hc < ini) return { on: false, txt: `Cerrado · abre hoy a las ${hm(ini)}` };
    let k = 1, dd; do { dd = (dc + k) % 7; k++; } while (!H[dd] && k < 8);
    return { on: false, txt: `Cerrado · abre ${k === 2 ? 'mañana' : 'el ' + dias[dd]} a las ${hm(H[dd][0][0])}` };
  };
  const est = estadoTxt();
  $$('.estado,.hi-estado').forEach(el => { el.classList.toggle('abierto', est.on); el.innerHTML = `<i></i><span>${est.txt}</span>`; });
  const dh = new Date().getDay(); $$('.horario tr[data-d]').forEach(tr => tr.classList.toggle('hoy', +tr.dataset.d === dh));

  /* ---------- Hoja de información móvil ---------- */
  const hoja = $('.hoja-info');
  if (hoja) {
    const velo = $('.velo');
    const abrirH = () => { hoja.classList.add('on'); velo.classList.add('on'); };
    const cerrarH = () => { hoja.classList.remove('on'); if (!$('.cajon.on')) velo.classList.remove('on'); };
    $('.bm-info')?.addEventListener('click', abrirH); $('.hi-x', hoja).addEventListener('click', cerrarH); velo.addEventListener('click', cerrarH);
  }

  /* ================= CAJÓN DE RESERVA ================= */
  const cajon = $('.cajon'), velo = $('.velo'); if (!cajon) return;
  let cesta = JSON.parse(localStorage.getItem('bd-cesta') || '[]').filter(k => porId[k]);
  const euros = n => (Math.round(n * 100) / 100).toString().replace('.', ',') + ' €';
  const dur = m => !m ? '' : m >= 60 ? (Math.floor(m / 60) + ' h' + (m % 60 ? ' ' + (m % 60) + ' min' : '')) : m + ' min';
  const guardar = () => localStorage.setItem('bd-cesta', JSON.stringify(cesta));
  const toast = html => { const t = $('.aviso-toast'); t.innerHTML = html; t.classList.add('on'); clearTimeout(t._t); t._t = setTimeout(() => t.classList.remove('on'), 2600); };
  // Booksy abre el calendario con el tratamiento principal ya elegido; los demás se marcan en la misma pantalla.
  const urlBooksy = () => cesta.length ? `${CFG.booksy}?do=open-widget&variantId=${porId[cesta[0]].v}` : CFG.booksy;
  const urlWA = () => {
    const txt = cesta.length ? `¡Hola! Me gustaría reservar en The Brows Studio BabyDoll:\n${cesta.map(k => '• ' + porId[k].n).join('\n')}\n${localStorage.getItem('bd-primera') === '1' ? '(Es mi primera vez en BabyDoll)\n' : ''}¿Qué disponibilidad tenéis?` : '¡Hola! Me gustaría información para reservar una cita en BabyDoll.';
    return `https://wa.me/${CFG.wa}?text=${encodeURIComponent(txt)}`;
  };
  const pintar = () => {
    const tot = cesta.reduce((a, k) => a + porId[k].p, 0), todosDur = cesta.every(k => porId[k].d), min = cesta.reduce((a, k) => a + (porId[k].d || 0), 0);
    $('.c-lista', cajon).innerHTML = cesta.length ? cesta.map((k, n) => { const s = porId[k]; return `<div class="linea-cesta ${n === 0 && cesta.length > 1 ? 'principal' : ''}"><img src="${s.img}" alt=""><div><b>${s.n}</b><small>${[dur(s.d), s.g].filter(Boolean).join(' · ')}</small></div><span class="p">${euros(s.p)}</span><button class="q" data-quitar="${k}" aria-label="Quitar ${s.n}">×</button></div>`; }).join('')
      : `<div class="vacia"><span class="ico">✦</span>Tu selección está vacía. Añade uno o varios tratamientos aquí abajo.</div>`;
    const am = $('.aviso-multi', cajon);
    if (cesta.length > 1) { am.hidden = false; am.innerHTML = `<b>Varios tratamientos.</b> Booksy abrirá el calendario con <b>${porId[cesta[0]].n}</b> ya elegido. En esa misma pantalla marca también: ${cesta.slice(1).map(k => porId[k].n).join(', ')}. Si lo prefieres, mándanos la lista por WhatsApp.`; } else am.hidden = true;
    $('.totales b', cajon).textContent = euros(tot);
    $('.totales .t-dur', cajon).textContent = cesta.length ? `${cesta.length} tratamiento${cesta.length > 1 ? 's' : ''}${todosDur && min ? ' · ' + dur(min) : ''}` : 'Total';
    const ir = $('.ir-horas', cajon); ir.disabled = !cesta.length; ir.style.opacity = cesta.length ? 1 : .45;
    $('.ir-wa', cajon).href = urlWA();
    $$('.pasos span', cajon).forEach((s, i) => s.classList.toggle('on', i === 0 || (i === 1 && cesta.length)));
    $$('.cesta-btn i,.bm-num').forEach(i => { i.textContent = cesta.length; i.classList.toggle('on', cesta.length > 0); });
    $$('[data-reservar]').forEach(b => { const on = cesta.includes(b.dataset.reservar); b.classList.toggle('add', on); if (b.classList.contains('btn-res')) b.textContent = on ? '✓ Añadido' : 'Reservar'; });
    $$('.flotante .btn span').forEach(s => s.textContent = cesta.length ? `Reservar (${cesta.length})` : 'Reservar cita');
  };
  const abrir = () => { $('.hoja-info')?.classList.remove('on'); cajon.classList.add('on'); velo.classList.add('on'); setTimeout(() => $('.x', cajon).focus(), 300); };
  const cerrarC = () => { cajon.classList.remove('on'); velo.classList.remove('on'); };
  const anadir = (k, abrirTras = true) => {
    if (!porId[k]) return;
    if (!cesta.includes(k)) { cesta.push(k); guardar(); toast(`<b>✓</b> ${porId[k].n} añadido a tu cita`); }
    pintar(); if (abrirTras) abrir();
  };
  document.addEventListener('click', e => {
    const r = e.target.closest('[data-reservar]');
    if (r) { e.preventDefault(); const k = r.dataset.reservar; if (r.classList.contains('btn-res') && cesta.includes(k)) { abrir(); return; } anadir(k); return; }
    if (e.target.closest('[data-abrir-cesta]')) { e.preventDefault(); abrir(); return; }
    const q = e.target.closest('[data-quitar]'); if (q) { cesta = cesta.filter(k => k !== q.dataset.quitar); guardar(); pintar(); buscar($('.buscador', cajon).value); return; }
    const s = e.target.closest('[data-sug]'); if (s) { anadir(s.dataset.sug, false); $('.buscador', cajon).value = ''; buscar(''); }
  });
  velo.addEventListener('click', cerrarC); $('.x', cajon).addEventListener('click', cerrarC);
  addEventListener('keydown', e => { if (e.key === 'Escape') cerrarC(); });
  const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  const buscar = q => {
    q = norm(q || '');
    const res = CARTA.filter(s => !cesta.includes(s.k) && (!q || norm(s.n + ' ' + s.g).includes(q))).slice(0, q ? 30 : 7);
    $('.sugerencias', cajon).innerHTML = res.map(s => `<button class="sug" data-sug="${s.k}"><span>${s.n}<small>${[s.g, dur(s.d)].filter(Boolean).join(' · ')}</small></span><em>+ ${euros(s.p)}</em></button>`).join('') || '<p class="vacia">Sin resultados</p>';
  };
  $('.buscador', cajon).addEventListener('input', e => buscar(e.target.value)); buscar('');
  const pu = $('.puente');
  $('.ir-horas', cajon).addEventListener('click', () => {
    if (!cesta.length) return;
    const url = urlBooksy(); const w = window.open(url, '_blank');
    if (w) { try { w.opener = null; } catch (e) {} $('p', pu).textContent = 'Abriendo la agenda de BabyDoll…'; pu.classList.add('on'); setTimeout(() => { pu.classList.remove('on'); cerrarC(); }, 1600); }
    else { pu.classList.add('on', 'bloqueado'); $('.puente-link', pu).href = url; $('p', pu).textContent = 'Tu agenda está lista'; $('small', pu).textContent = 'Pulsa para abrirla en una pestaña nueva · tu tratamiento ya está seleccionado'; }
  });
  $('.puente-link', pu)?.addEventListener('click', () => setTimeout(() => { pu.classList.remove('on', 'bloqueado'); cerrarC(); }, 300));
  $('.puente-volver', pu)?.addEventListener('click', () => pu.classList.remove('on', 'bloqueado'));
  const qs = new URLSearchParams(location.search).get('reservar'); if (qs) setTimeout(() => anadir(qs), 700);
  pintar();
})();

/* ===== EXTRAS ===== */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const root = document.documentElement;
  // Reducir animaciones
  if (localStorage.getItem('bd-sinmov') === '1') root.classList.add('sin-mov');
  $$('.btn-mov').forEach(b => { b.setAttribute('aria-pressed', root.classList.contains('sin-mov')); b.addEventListener('click', () => { const on = root.classList.toggle('sin-mov'); localStorage.setItem('bd-sinmov', on ? '1' : '0'); b.setAttribute('aria-pressed', on); b.textContent = on ? 'Activar animaciones' : 'Reducir animaciones'; }); if (root.classList.contains('sin-mov')) b.textContent = 'Activar animaciones'; });
  // Separadores dorados animados
  const ios = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { x.target.classList.add('on'); ios.unobserve(x.target); } }), { threshold: .5 });
  $$('.sec').forEach((s, i) => { if (i === 0 || s.closest('.hero')) return; const d = document.createElement('div'); d.className = 'sep-oro'; d.setAttribute('aria-hidden', 'true'); d.innerHTML = '<i></i>'; s.prepend(d); ios.observe(d); });
  // Test de tratamiento
  const q = $('.quiz');
  if (q) {
    const mapa = JSON.parse(q.dataset.test), resp = []; const pasos = $$('.q-paso', q), res = $('.q-res', q), prog = $('.q-prog i', q), rei = $('.q-reiniciar', q);
    const euros = n => n ? n.toLocaleString('es-ES', { minimumFractionDigits: n % 1 ? 2 : 0 }) + ' €' : 'Valoración';
    q.addEventListener('click', e => {
      const b = e.target.closest('.q-ops button'); if (!b) return; resp.push(b.dataset.v); const n = resp.length;
      pasos.forEach((p, i) => p.classList.toggle('on', i === n)); prog.style.width = (n / 3 * 100) + '%';
      if (n === 3) {
        const k = mapa[resp[0]][+resp[1]], it = (window.CARTA || []).find(x => x.k === k);
        if (!it) return;
        const nota = resp[2] === 'si' ? 'Como es tu primera vez, te lo explicamos todo paso a paso en la cita.' : 'Si ya lo conoces, Adriana ajusta el resultado a lo que más te gustó.';
        res.innerHTML = '<img src="' + it.img + '" alt=""><div><small>Te recomendamos</small><h3></h3><p>' + (it.d ? '◷ ' + it.d + ' min · ' : '') + 'Desde ' + euros(it.p) + '</p><p>' + nota + '</p></div><div class="acc"><button class="btn btn-oro" data-reservar="' + k + '">Reservar este tratamiento</button><a class="btn btn-linea" href="servicios.html">Ver todos</a></div>';
        $('h3', res).textContent = it.n; res.classList.add('on'); rei.hidden = false;
      }
    });
    rei.addEventListener('click', () => { resp.length = 0; res.classList.remove('on'); rei.hidden = true; prog.style.width = 0; pasos.forEach((p, i) => p.classList.toggle('on', i === 0)); });
  }
  // Muro de Instagram bajo demanda
  $$('.muro-ig').forEach(m => $('.muro-btn', m).addEventListener('click', () => { const f = document.createElement('iframe'); f.src = m.dataset.muro; f.loading = 'lazy'; f.title = 'Publicaciones de Instagram de BabyDoll'; f.setAttribute('allowtransparency', 'true'); $('p', m).remove(); $('.muro-btn', m).replaceWith(f); }));
  // Botón flotante de seguir
  const seg = $('.seguir-flota'), zonas = $$('.ig-grid, .red-cab');
  if (seg && zonas.length) { const io2 = new IntersectionObserver(es => { seg.classList.toggle('on', es.some(x => x.isIntersecting)); }, { threshold: .1 }); zonas.forEach(z => io2.observe(z)); }
  // Contadores
  const cu = $$('[data-cuenta]'); if (cu.length) { const io3 = new IntersectionObserver(es => es.forEach(x => { if (!x.isIntersecting) return; io3.unobserve(x.target); const f = +x.target.dataset.cuenta; if (root.classList.contains('sin-mov')) return; let t0; const a = t => { t0 ??= t; const k = Math.min((t - t0) / 1400, 1); x.target.textContent = Math.round(f * (1 - Math.pow(1 - k, 3))).toLocaleString('es-ES'); if (k < 1) requestAnimationFrame(a); }; requestAnimationFrame(a); }), { threshold: .6 }); cu.forEach(c => io3.observe(c)); }
})();

(() => {
  const c = document.querySelector('#primera-vez'); if (!c) return; const tip = document.querySelector('.primera-tip');
  const pon = () => { tip.hidden = !c.checked; localStorage.setItem('bd-primera', c.checked ? '1' : '0'); const w = document.querySelector('.ir-wa'); if (w) { try { const u = new URL(w.href); let t = (u.searchParams.get('text') || '').replace('(Es mi primera vez en BabyDoll)\n', ''); if (c.checked) t = t.replace('¿Qué disponibilidad', '(Es mi primera vez en BabyDoll)\n¿Qué disponibilidad'); u.searchParams.set('text', t); w.href = u.toString(); } catch (e) {} } };
  c.checked = localStorage.getItem('bd-primera') === '1'; tip.hidden = !c.checked; c.addEventListener('change', pon);
})();
