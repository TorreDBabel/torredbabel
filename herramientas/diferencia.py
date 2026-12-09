"""Compara dos carpetas de capturas (herramientas/mirar.cjs) pantalla por pantalla.
Uso: python3 herramientas/diferencia.py CARPETA_ARTEFACTO CARPETA_SITIO
Cuenta como distinto un píxel que cambia más de 8 niveles; imprime el porcentaje por pantalla."""
import glob
import sys
from PIL import Image, ImageChops

a, b = sys.argv[1], sys.argv[2]
fa, fb = sorted(glob.glob(a + '/*.png')), sorted(glob.glob(b + '/*.png'))
print('pantallas:', len(fa), 'artefacto;', len(fb), 'sitio')
peor = 0 if len(fa) == len(fb) else 100
for x, y in zip(fa, fb):
    ia, ib = Image.open(x).convert('RGB'), Image.open(y).convert('RGB')
    if ia.size != ib.size:
        print('tamaño distinto', x, ia.size, ib.size)
        peor = 100
        continue
    d = ImageChops.difference(ia, ib).convert('L').point(lambda v: 255 if v > 8 else 0)
    pct = 100 * d.histogram()[255] / (ia.width * ia.height)
    peor = max(peor, pct)
    if pct > 0:
        print(x.split('/')[-1], f'{pct:.3f} %', d.getbbox())
print(f'diferencia máxima por pantalla: {peor:.3f} %')
sys.exit(0 if peor == 0 else 1)
