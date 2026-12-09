// Torre D. Babel · formularios
// Recibe los dos formularios de torredbabel.com y guarda cada envío en una hoja de Google Drive:
//   · la suscripción a Ecos (/ecos-*/)          → «Ecos · Suscriptores», hoja «Suscriptores»
//   · el formulario de contacto (/contacto/ y /datosyprocesos) → «Torre D. Babel · Mensajes de contacto», hoja «Mensajes»
// Avisa a contacto@torredbabel.com de cada envío. Se publica como aplicación web: se ejecuta como el
// propietario y la puede llamar cualquiera. El guion de las páginas envía JSON como texto plano; sin guion,
// el formulario llega como campos y la respuesta lleva de vuelta a la página de gracias.

const AVISO = 'contacto@torredbabel.com';
const ECOS = {
  libro: '1bsUzZLtbylsMta3ffVMbvtNv9bQPocJKDs_8wi0PR2E',
  hoja: 'Suscriptores',
  encabezados: ['Fecha', 'Correo', 'Nombre', 'Autorización', 'Página', 'Estado'],
  gracias: 'https://torredbabel.com/ecos-buda/gracias/',
  volver: 'https://torredbabel.com/ecos-buda/',
};
const CONTACTO = {
  libro: '17HtaPl_-7-XmN8nwjBHVx5hpO1KLHVY51yXNm86JQRw',
  hoja: 'Mensajes',
  encabezados: ['Fecha', 'Nombre', 'Correo', 'Organización', 'Mensaje', 'Autorización', 'Página', 'Estado'],
  gracias: 'https://torredbabel.com/contacto/gracias/',
  volver: 'https://torredbabel.com/contacto/',
};
const CORREO_VALIDO = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

function doPost(e) {
  const p = (e && e.parameter) || {};
  const html = p._formulario === 'html';                       // envío sin guion
  let d = p;
  if (!html && e && e.postData && e.postData.contents) {
    try { d = JSON.parse(e.postData.contents); } catch (err) { /* se queda con los campos */ }
  }
  const contacto = (d._tipo || p._tipo) === 'contacto';
  const resultado = contacto ? registrarMensaje(d) : registrarSuscripcion(d);
  if (html) {
    const destino = resultado.ok ? (contacto ? CONTACTO : ECOS).gracias : (contacto ? CONTACTO : ECOS).volver;
    return HtmlService.createHtmlOutput(
      '<p style="font:16px sans-serif">' + (resultado.ok ? 'Recibido.' : 'Faltan datos: revise el formulario.') +
      ' <a href="' + destino + '" target="_top">Continuar</a></p>' +
      '<script>window.top.location.href=' + JSON.stringify(destino) + '</script>');
  }
  return ContentService.createTextOutput(JSON.stringify(resultado)).setMimeType(ContentService.MimeType.JSON);
}

function doGet() {
  return ContentService.createTextOutput('Torre D. Babel · formularios: en funcionamiento.');
}

// ---- Suscripción a Ecos -----------------------------------------------------------------------------
function registrarSuscripcion(d) {
  if (d._honey) return { ok: true };                           // trampa para robots: se finge éxito
  const correo = texto(d.email, 160).toLowerCase();
  const nombre = texto(d.nombre, 120);
  const autorizacion = texto(d.autorizacion, 400);
  const pagina = texto(d.pagina, 200);
  if (!CORREO_VALIDO.test(correo)) return { ok: false, error: 'correo' };
  if (!autorizacion) return { ok: false, error: 'autorizacion' };

  const repetido = conCandado(() => {
    const hoja = hojaDe(ECOS);
    const filas = hoja.getLastRow() - 1;
    const correos = filas > 0 ? hoja.getRange(2, 2, filas, 1).getValues().map(f => String(f[0]).toLowerCase()) : [];
    if (correos.includes(correo)) return true;
    hoja.appendRow([new Date(), limpio(correo), limpio(nombre), limpio(autorizacion), limpio(pagina), 'Activa']);
    return false;
  });
  if (repetido) return { ok: true, repetido: true };
  MailApp.sendEmail({
    to: AVISO,
    subject: 'Nueva suscripción a Ecos',
    body: 'Correo: ' + correo + '\nNombre: ' + (nombre || '—') + '\nPágina: ' + (pagina || '—') +
          '\n\nLa lista completa está en la hoja «Ecos · Suscriptores» de Google Drive.',
  });
  return { ok: true };
}

// ---- Mensajes de contacto ---------------------------------------------------------------------------
function registrarMensaje(d) {
  if (d._honey) return { ok: true };
  const nombre = texto(d.nombre, 120);
  const correo = texto(d.email, 160).toLowerCase();
  const organizacion = texto(d.organizacion, 160);
  const mensaje = texto(d.mensaje, 5000);
  const autorizacion = texto(d.autorizacion, 400);
  const pagina = texto(d.pagina, 200);
  if (!nombre) return { ok: false, error: 'nombre' };
  if (!CORREO_VALIDO.test(correo)) return { ok: false, error: 'correo' };
  if (!mensaje) return { ok: false, error: 'mensaje' };
  if (!autorizacion) return { ok: false, error: 'autorizacion' };

  conCandado(() => {
    hojaDe(CONTACTO).appendRow([new Date(), limpio(nombre), limpio(correo), limpio(organizacion), limpio(mensaje),
                                limpio(autorizacion), limpio(pagina), 'Por responder']);
  });
  MailApp.sendEmail({
    to: AVISO,
    replyTo: correo,
    name: 'torredbabel.com',
    subject: 'Nuevo mensaje desde torredbabel.com: ' + nombre,
    body: 'Nombre: ' + nombre + '\nCorreo: ' + correo + '\nOrganización: ' + (organizacion || '—') +
          '\nPágina: ' + (pagina || '—') + '\n\n' + mensaje +
          '\n\n—\nPara contestar, responda este correo: la respuesta va a ' + correo + '.' +
          '\nTodos los mensajes quedan en la hoja «Torre D. Babel · Mensajes de contacto» de Google Drive.',
  });
  return { ok: true };
}

// ---- Utilidades --------------------------------------------------------------------------------------
function hojaDe(destino) {
  const libro = SpreadsheetApp.openById(destino.libro);
  const hoja = libro.getSheetByName(destino.hoja) || libro.insertSheet(destino.hoja);
  if (hoja.getLastRow() === 0) hoja.appendRow(destino.encabezados);
  return hoja;
}

function conCandado(trabajo) {
  const candado = LockService.getScriptLock();
  candado.waitLock(10000);
  try { return trabajo(); } finally { candado.releaseLock(); }
}

function texto(v, largo) {
  return String(v == null ? '' : v).trim().slice(0, largo);
}

// Un texto que empieza por = + - @ se guarda como texto, no como fórmula.
function limpio(v) {
  return /^[=+\-@]/.test(v) ? "'" + v : v;
}
