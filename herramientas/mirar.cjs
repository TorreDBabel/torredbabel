// Captura una página pantalla por pantalla. Por omisión, con movimiento reducido: el cielo y las animaciones
// quedan quietas y dos copias de la misma página se pueden comparar píxel a píxel (herramientas/diferencia.py).
// Uso: node herramientas/mirar.cjs URL ANCHO CARPETA [movimiento=reducido|normal] [esperaMs=250]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [url, ancho, carpeta, movimiento = 'reducido', espera = '250'] = process.argv.slice(2);
  const alto = +ancho >= 1000 ? 900 : +ancho >= 700 ? 1024 : 844;
  fs.mkdirSync(carpeta, { recursive: true });
  const nav = await chromium.launch();
  const pag = await nav.newPage({ viewport: { width: +ancho, height: alto }, reducedMotion: movimiento === 'normal' ? 'no-preference' : 'reduce' });
  const errores = [];
  pag.on('pageerror', e => errores.push(String(e)));
  pag.on('console', m => { if (m.type() === 'error') errores.push(m.text()); });
  await pag.goto(url, { waitUntil: 'networkidle' });
  await pag.evaluate(() => document.fonts.ready);
  const total = await pag.evaluate(() => document.documentElement.scrollHeight);
  let n = 0;
  for (let y = 0; y < total; y += alto) {
    await pag.evaluate(y => window.scrollTo(0, y), y);
    await pag.waitForTimeout(+espera);
    await pag.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))));
    await pag.screenshot({ path: `${carpeta}/${String(n).padStart(2, '0')}.png` });
    n++;
  }
  const anchoDoc = await pag.evaluate(() => document.documentElement.scrollWidth);
  console.log(JSON.stringify({ pantallas: n, alto: total, ancho_doc: anchoDoc, errores }));
  await nav.close();
})();
