"""Copia el artefacto «Torre D. Babel · Datos y procesos» al sitio: /datosyprocesos y su hoja de estilos.

Uso:  python3 herramientas/copiar-datos.py ARTEFACTO.html
      (ARTEFACTO.html es el HTML del artefacto https://claude.ai/artifact/HFjH4CdTu5KDdfQRmXSPDA, sin el
      esqueleto que agrega la publicación: empieza en <title> y termina en el último </script>).

Diferencias permitidas con el artefacto (CLAUDE.md): el logo lleva a la portada, los enlaces a Artículos y
Demos son internos, los logos salen de /marcas/ y el bloque .contacto con su guion es <Formulario />.
"""
import re
import sys
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
html = Path(sys.argv[1]).read_text()

m = re.search(r'\n<style>\n(.*?)\n</style>\n', html, re.S)
assert m, 'no encontré el <style> de la página'
css = m.group(1).replace('url(torre.png)', 'url(/marcas/torre.png)').replace('url(firma.png)', 'url(/marcas/firma.png)')
(raiz / 'src/styles/datosyprocesos.css').write_text(
    '/* Copia exacta del estilo del artefacto «Torre D. Babel · Datos y procesos»\n'
    '   (https://claude.ai/artifact/HFjH4CdTu5KDdfQRmXSPDA). Solo cambian las rutas de los logos (/marcas/).\n'
    '   Se regenera con herramientas/copiar-datos.py. */\n\n' + css + '\n')

cuerpo = html[html.index('<div class="progreso"'):].rstrip() + '\n'
for viejo, nuevo in (
    ('href="https://torredbabel.com/articulos/"', 'href="/articulos/"'),
    ('href="https://torredbabel.com/demos/"', 'href="/demos/"'),
    ('<a class="inicio" href="#contenido" aria-label="Torre D. Babel, inicio">', '<a class="inicio" href="/" aria-label="Torre D. Babel, portada">'),
):
    assert cuerpo.count(viejo) == 1, viejo
    cuerpo = cuerpo.replace(viejo, nuevo)
a = cuerpo.index('<div class="contacto" id="escribir">')
b = cuerpo.index('</script>', a) + len('</script>')
cuerpo = cuerpo[:a] + '<Formulario />' + cuerpo[b:]
assert cuerpo.count('<script>') == 1
cuerpo = cuerpo.replace('<script>', '<script is:inline>')

frente = (
    '---\n'
    '// /datosyprocesos: la lectura a fondo de Torre D. Babel, en el registro claro de la portada. A ella invita la portada.\n'
    '// El marcado, el estilo (src/styles/datosyprocesos.css) y el guion son copia exacta del artefacto\n'
    '// https://claude.ai/artifact/HFjH4CdTu5KDdfQRmXSPDA; se regenera con herramientas/copiar-datos.py.\n'
    '// Diferencias con el artefacto: el logo lleva a la portada, los enlaces a Artículos y Demos son internos,\n'
    '// los logos salen de /marcas/ y el formulario de contacto vive en src/components/Formulario.astro.\n'
    "import Lectura from '../layouts/Lectura.astro';\n"
    "import Formulario from '../components/Formulario.astro';\n"
    '---\n'
)
apertura = ('<Lectura titulo="Datos y procesos" descripcion="La lectura a fondo: seis preguntas para saber por dónde empezar, '
            'las dos líneas de Torre D. Babel —aprovechar los datos y optimizar procesos productivos— y la norma que las une.">\n')
(raiz / 'src/pages/datosyprocesos.astro').write_text(frente + apertura + cuerpo + '</Lectura>\n')
print('copiado /datosyprocesos:', len(css), 'caracteres de estilo,', len(cuerpo), 'de marcado')
