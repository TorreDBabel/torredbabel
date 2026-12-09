"""Arma una copia local de un artefacto para mirarlo y compararlo con el sitio.

Uso:  python3 herramientas/preparar.py ARTEFACTO.html DESTINO
- Pone delante el esqueleto que la publicación del artefacto agrega.
- Cambia el enlace de Google Fonts por las mismas letras que sirve el sitio (@fontsource), para que la
  comparación mida marcado y estilo, no la procedencia de las letras.
- Copia los logos de public/marcas/ junto a la página.
Después: sirva DESTINO con `python3 -m http.server` y compare con herramientas/mirar.cjs y diferencia.py.
"""
import re
import shutil
import sys
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
art, dest = Path(sys.argv[1]), Path(sys.argv[2])
if dest.exists():
    shutil.rmtree(dest)
dest.mkdir(parents=True)

ESQUELETO = ('<!doctype html><html><head><meta charset=utf8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover">'
             '<style>:root{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}'
             'html{scroll-padding-top:env(safe-area-inset-top,0px)}body{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif;background:#fff;color:#000}'
             'img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}</style></head><body>\n')

html = art.read_text()
html = re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com/css2\?[^"]*">', '<link rel="stylesheet" href="fuentes.css">', html)
html = re.sub(r'<link rel="preconnect" href="https://fonts.(googleapis|gstatic).com"( crossorigin)?>\n', '', html)
(dest / 'index.html').write_text(ESQUELETO + html + '\n</body></html>\n')
for logo in ('torre.png', 'firma.png'):
    shutil.copy(raiz / 'public/marcas' / logo, dest / logo)

hojas = {
    '@fontsource/bitter': ['300', '400', '500', '600', '300-italic', '400-italic', '500-italic'],
    '@fontsource/outfit': ['200', '300', '400', '500', '600', '700'],
    '@fontsource/chivo-mono': ['300', '400', '500'],
    '@fontsource-variable/imbue': ['opsz'],
}
css = []
for paquete, hojas_paquete in hojas.items():
    base = raiz / 'node_modules' / paquete
    nombre = paquete.split('/')[1]
    shutil.copytree(base / 'files', dest / 'fuentes' / nombre)
    for hoja in hojas_paquete:
        css.append((base / f'{hoja}.css').read_text().replace('url(./files/', f'url(fuentes/{nombre}/'))
(dest / 'fuentes.css').write_text('\n'.join(css))
print('listo:', dest)
