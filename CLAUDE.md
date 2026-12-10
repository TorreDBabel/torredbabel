# Instrucciones para Claude en este proyecto

- Sitio de Torre D. Babel (Alexander Beltrán). Trate siempre de usted y escriba en español cuidado.
- Textos: skill `voz-maestro-babel`. Aspecto: skill `estilo-libro-subrayado`.
- Lo público no usa lenguaje religioso ni referencias a One Piece: la idea de Babel se explica desde la filosofía.
  Sin autobombo: ni elogios a la empresa ni a Alex.
- El sitio funciona como Ecos: una portada corta y la lectura a fondo aparte.
  - La portada (`/`: `src/pages/index.astro`, `src/portada/`, `src/layouts/Portada.astro`, registro
    «Portada clara») es copia exacta del artefacto https://claude.ai/artifact/3F9pXH7RNbqATt3BKGysgi:
    qué ofrecemos y cómo, en una lectura de un minuto, e invitación a `/datosyprocesos`.
    Se copia con `herramientas/copiar-portada.py`.
  - La lectura a fondo (`/datosyprocesos`: `src/pages/datosyprocesos.astro`, `src/styles/datosyprocesos.css`,
    `src/layouts/Lectura.astro`, en el fondo claro de la portada) es copia exacta del artefacto
    https://claude.ai/artifact/HFjH4CdTu5KDdfQRmXSPDA.
    Se copia con `herramientas/copiar-datos.py`; el bloque `.contacto` y su guion se reemplazan por
    `<Formulario />` (`src/components/Formulario.astro`, el mismo bloque con `action=`).
  - Si se cambia cualquiera de las dos, cambie primero el artefacto, cópielo aquí y compruebe que se ven
    igual a 1440, 768 y 390 px con movimiento reducido (`herramientas/preparar.py`, `mirar.cjs` y
    `diferencia.py`; pasos en el README). Publique cada artefacto desde su propia ruta de archivo:
    publicar desde una ruta ya usada reemplaza el artefacto que salió de ella.
  - Nada se completa al desplazarse: las figuras están enteras al cargar. Las barras de lectura (portada,
    `/datosyprocesos` y Ecos) las llena un guion, no CSS ligado al desplazamiento.
  - `src/styles/noche.css` (Noche clara) queda solo para `/contacto/`.
- Contacto: el formulario envía a la aplicación web de Google Apps Script (`herramientas/formularios.gs`),
  que guarda el mensaje en una hoja de Google Drive y avisa a contacto@torredbabel.com; `/datosyprocesos` y
  `/contacto/` lo comparten, y la portada y las páginas interiores enlazan a `/contacto/`. No vuelva a poner `mailto:` como única
  vía de contacto. Pide solo lo necesario y lleva la autorización de la Ley 1581 de 2012.
- No se publican el NIT ni el teléfono en ninguna página.
- Las páginas interiores comparten cabecera y pie (`marco.css`); el interior de cada pieza lleva su registro.
- Los logos están en `public/marcas/` y se pintan con máscara CSS: el color lo pone el estilo, no el archivo.
- Simetría: todo logo, ícono, foto o dibujo queda centrado en la caja que lo contiene, a lo ancho y a lo alto.
  Si va encima del texto, ambos se centran en el eje de la caja; si va al lado, se centra en la altura del texto
  y la fila lleva el mismo aire arriba y abajo. Los dibujos de tarjetas hermanas comparten la línea de suelo.
  En toda cabecera, logo y menú van apilados y centrados, en cualquier ancho. Todo título en Imbue
  (la letra del logo) va centrado, con su rótulo y lo que lo acompaña.
  Antes de entregar, `herramientas/simetria.py` a 390, 768 y 1440 px no debe avisar nada (pasos en el README).
- Cada laboratorio de clase nuevo se publica aquí, en `/<curso><sesión en dos cifras>`
  (`/masvalendatos03`, `/diseñometricas03`), con `src/layouts/Clase.astro`: sin cabecera ni pie de
  Torre D. Babel y sin el nombre del docente (ni en la firma ni en el pie); el pie solo lleva el
  correo babeltran@universidadean.edu.co. Si la dirección lleva eñe, se agrega la versión sin eñe
  en `redirects` de `astro.config.mjs`.
  Detalles en el README, sección «Laboratorios de clase».
- Antes de entregar: `npm run build` sin errores y revisión a 390, 768 y 1440 px de ancho.
