"""Busca asimetrías: íconos, logos, fotos y dibujos pequeños que no están centrados en su caja.

Para cada svg, img o logo pintado con máscara (de hasta 260 px de ancho) mide:
  · horizontal: si está solo en su fila (apilado con texto), cuánto se aparta su centro del centro de la caja de
    contenido de su contenedor;
  · vertical: si comparte fila con texto (grid o flex en fila), cuánto se aparta su centro del centro de la fila
    que forma con el texto que tiene al lado.
Avisa lo que se aparte más de 6 px.

Uso:  python3 herramientas/simetria.py http://localhost:4329 390 / /datosyprocesos/ /contacto/ ...
      (repítalo a 390, 768 y 1440; con el sitio servido por `npx astro preview`).

Excepciones a propósito, que el guion no mide (A_PROPOSITO): la marca de fin de artículo (.fin-hoja), que va
en línea al final del último párrafo; el ornamento sobre una cita destacada, centrado arriba de ella; y los
marcadores de lista (números de encuentro o de paso), que van alineados a la izquierda con su texto.
"""
import json, sys
from playwright.sync_api import sync_playwright

base, ancho, rutas = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
# Lo que se aparta a propósito: marca de fin en línea con el último párrafo y ornamento sobre la cita destacada.
A_PROPOSITO = '.fin-hoja, .destacado > svg'
JS = r"""
(A_PROPOSITO) => {
  const out = [];
  const caja = el => el.getBoundingClientRect();
  const contenido = el => {
    const r = el.getBoundingClientRect(), s = getComputedStyle(el);
    const pl = parseFloat(s.paddingLeft) + parseFloat(s.borderLeftWidth), pr = parseFloat(s.paddingRight) + parseFloat(s.borderRightWidth);
    const pt = parseFloat(s.paddingTop) + parseFloat(s.borderTopWidth), pb = parseFloat(s.paddingBottom) + parseFloat(s.borderBottomWidth);
    return { left: r.left + pl, right: r.right - pr, top: r.top + pt, bottom: r.bottom - pb };
  };
  const visible = el => { const r = caja(el); const s = getComputedStyle(el); return r.width > 8 && r.height > 8 && s.visibility !== 'hidden' && s.display !== 'none'; };
  const nombre = el => (el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (el.classList.length ? '.' + [...el.classList].join('.') : ''));
  const ruta = el => { const p = []; let e = el; for (let i = 0; i < 4 && e && e !== document.body; i++) { p.unshift(nombre(e)); e = e.parentElement; } return p.join(' > '); };
  const marcas = [...document.querySelectorAll('body *')].filter(e => { const s = getComputedStyle(e); return (s.maskImage && s.maskImage !== 'none') || (s.webkitMaskImage && s.webkitMaskImage !== 'none'); });
  for (const el of [...document.querySelectorAll('svg, img'), ...marcas]) {
    if (el.closest('svg') && el.closest('svg') !== el) continue;           // svg dentro de svg
    if (!visible(el)) continue;
    if (el.matches(A_PROPOSITO)) continue;                                 // excepciones a propósito (ver arriba)
    const r = caja(el);
    const grande = r.width > 260;
    // si la caja de arriba lo envuelve justo (un enlace alrededor del logo), se mide la caja que contiene a esa
    let pieza = el, padre = el.parentElement;
    while (padre && padre !== document.body) { const q = caja(padre); if (Math.abs(q.width - r.width) > 2 || Math.abs(q.height - r.height) > 2) break; pieza = padre; padre = padre.parentElement; }
    if (!padre) continue;
    const sp = getComputedStyle(padre);
    const hermanos = [...padre.children].filter(c => c !== pieza && visible(c));
    const enFila = (sp.display.includes('flex') && !sp.flexDirection.startsWith('column')) || sp.display.includes('grid');
    const c = contenido(padre);
    let horizontal = null, vertical = null;
    // ¿comparte fila con algo? (algún hermano solapa verticalmente al elemento)
    // la franja de la fila: los hermanos que están al lado (no encima ni debajo) y la tocan (o quedan a menos de 12 px), hasta que no crezca más
    const alLado = hermanos.filter(h => { const b = caja(h); return b.left >= r.right - 2 || b.right <= r.left + 2; });
    let top = r.top, bottom = r.bottom, vecinos = [], crece = true;
    while (crece) {
      crece = false;
      for (const h of alLado) { if (vecinos.includes(h)) continue; const b = caja(h);
        if (b.top < bottom + 12 && b.bottom > top - 12) { vecinos.push(h); top = Math.min(top, b.top); bottom = Math.max(bottom, b.bottom); crece = true; } }
    }
    if (vecinos.length) {
      vertical = Math.round(((r.top + r.bottom) / 2 - (top + bottom) / 2) * 10) / 10;
    } else {
      horizontal = Math.round(((r.left + r.right) / 2 - (c.left + c.right) / 2) * 10) / 10;
      if (grande && r.width > (c.right - c.left) - 4) horizontal = 0;           // ocupa todo el ancho
      if (!hermanos.length && (c.bottom - c.top) > r.height + 16) vertical = Math.round(((r.top + r.bottom) / 2 - (c.top + c.bottom) / 2) * 10) / 10;
    }
    const texto = (padre.innerText || '').trim().slice(0, 50).replace(/\s+/g, ' ');
    out.push({ grande, el: ruta(el), w: Math.round(r.width), h: Math.round(r.height), horizontal, vertical, texto });
  }
  return out;
}
"""
with sync_playwright() as p:
    b = p.chromium.launch()
    for r in rutas:
        pg = b.new_page(viewport={'width': ancho, 'height': 900})
        pg.emulate_media(reduced_motion='reduce')
        pg.goto(base + r); pg.wait_for_timeout(900)
        datos = pg.evaluate(JS, A_PROPOSITO)
        malos = [d for d in datos if (d['horizontal'] is not None and abs(d['horizontal']) > 6) or (d['vertical'] is not None and abs(d['vertical']) > 6)]
        print(f'\n== {r} ({ancho}px): {len(datos)} piezas, {len(malos)} descentradas')
        for d in malos:
            print('  ', d['el'][-90:], f"{d['w']}x{d['h']}", 'H', d['horizontal'], 'V', d['vertical'], '|', d['texto'])
        pg.close()
    b.close()
