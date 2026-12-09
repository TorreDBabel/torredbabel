"""Copia el artefacto «Torre D. Babel · Portada» al sitio: src/portada/portada.css y src/portada/portada.html.

Uso:  python3 herramientas/copiar-portada.py ARTEFACTO.html
      (ARTEFACTO.html es el HTML del artefacto https://claude.ai/artifact/3F9pXH7RNbqATt3BKGysgi, sin el
      esqueleto que agrega la publicación: empieza en <title> y termina en el último </script>).

Diferencias permitidas con el artefacto: los enlaces a torredbabel.com se vuelven internos y los logos salen
de /marcas/. Las letras las sirve el sitio (src/layouts/Portada.astro), no Google Fonts.
"""
import re
import sys
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
html = Path(sys.argv[1]).read_text()

m = re.search(r'\n<style>\n(.*?)\n</style>\n', html, re.S)
assert m, 'no encontré el <style> de la página'
css = m.group(1).replace('url(torre.png)', 'url(/marcas/torre.png)').replace('url(firma.png)', 'url(/marcas/firma.png)')
cuerpo = html[m.end():].lstrip('\n').rstrip() + '\n'  # todo lo que sigue a la hoja de estilos
cuerpo = cuerpo.replace('href="https://torredbabel.com/', 'href="/')
assert 'https://torredbabel.com' not in cuerpo

carpeta = raiz / 'src/portada'
carpeta.mkdir(exist_ok=True)
(carpeta / 'portada.css').write_text(
    '/* Copia exacta del estilo del artefacto «Torre D. Babel · Portada»\n'
    '   (https://claude.ai/artifact/3F9pXH7RNbqATt3BKGysgi). Solo cambian las rutas de los logos (/marcas/).\n'
    '   Se regenera con herramientas/copiar-portada.py. */\n\n' + css + '\n')
(carpeta / 'portada.html').write_text(cuerpo)
print('copiada la portada:', len(css), 'caracteres de estilo,', len(cuerpo), 'de marcado')
