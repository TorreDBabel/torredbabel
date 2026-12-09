// Ecos · suscripción
// Recibe el formulario de suscripción de torredbabel.com/ecos-*/ y guarda cada suscripción en la hoja
// «Suscriptores» del libro «Ecos · Suscriptores» (Google Drive). Avisa a contacto@torredbabel.com de cada suscripción nueva.
// Se publica como aplicación web: se ejecuta como el propietario y la puede llamar cualquiera.

const LIBRO = '1bsUzZLtbylsMta3ffVMbvtNv9bQPocJKDs_8wi0PR2E'; // «Ecos · Suscriptores»
const HOJA = 'Suscriptores';
const AVISO = 'contacto@torredbabel.com';
const ENCABEZADOS = ['Fecha', 'Correo', 'Nombre', 'Autorización', 'Página', 'Estado'];
const GRACIAS = 'https://torredbabel.com/ecos-buda/gracias/';

function doPost(e) {
  const html = !!(e && e.parameter && e.parameter._formulario === 'html'); // envío sin guion
  let d = (e && e.parameter) || {};
  if (!html && e && e.postData && e.postData.contents) {
    try { d = JSON.parse(e.postData.contents); } catch (err) { /* se queda con e.parameter */ }
  }
  const resultado = registrar(d);
  if (html) {
    const destino = resultado.ok ? GRACIAS : 'https://torredbabel.com/ecos-buda/';
    return HtmlService.createHtmlOutput(
      '<p style="font:16px sans-serif">' + (resultado.ok ? 'Su suscripción quedó registrada.' : 'Revise el correo y la autorización.') +
      ' <a href="' + destino + '" target="_top">Volver a Ecos</a></p>' +
      '<script>window.top.location.href=' + JSON.stringify(destino) + '</script>');
  }
  return ContentService.createTextOutput(JSON.stringify(resultado)).setMimeType(ContentService.MimeType.JSON);
}

function doGet() {
  return ContentService.createTextOutput('Ecos · suscripción: en funcionamiento.');
}

function registrar(d) {
  if (d._honey) return { ok: true };                       // trampa para robots: se finge éxito
  const correo = String(d.email || '').trim().toLowerCase();
  const nombre = String(d.nombre || '').trim().slice(0, 120);
  const autorizacion = String(d.autorizacion || '').trim().slice(0, 400);
  const pagina = String(d.pagina || '').trim().slice(0, 200);
  if (correo.length > 160 || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(correo)) return { ok: false, error: 'correo' };
  if (!autorizacion) return { ok: false, error: 'autorizacion' };

  const candado = LockService.getScriptLock();
  candado.waitLock(10000);
  try {
    const libro = SpreadsheetApp.openById(LIBRO);
    const hoja = libro.getSheetByName(HOJA) || libro.insertSheet(HOJA);
    if (hoja.getLastRow() === 0) hoja.appendRow(ENCABEZADOS);
    const filas = hoja.getLastRow() - 1;
    const correos = filas > 0 ? hoja.getRange(2, 2, filas, 1).getValues().map(f => String(f[0]).toLowerCase()) : [];
    if (correos.includes(correo)) return { ok: true, repetido: true };
    hoja.appendRow([new Date(), limpio(correo), limpio(nombre), limpio(autorizacion), limpio(pagina), 'Activa']);
  } finally {
    candado.releaseLock();
  }
  MailApp.sendEmail({
    to: AVISO,
    subject: 'Nueva suscripción a Ecos',
    body: 'Correo: ' + correo + '\nNombre: ' + (nombre || '—') + '\nPágina: ' + (pagina || '—') +
          '\n\nLa lista completa está en la hoja «Ecos · Suscriptores» de Google Drive.',
  });
  return { ok: true };
}

// Un texto que empieza por = + - @ se guarda como texto, no como fórmula.
function limpio(v) {
  return /^[=+\-@]/.test(v) ? "'" + v : v;
}
