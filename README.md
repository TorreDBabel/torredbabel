# torredbabel.com

Sitio de Torre D. Babel, hecho con [Astro](https://astro.build) y publicado en GitHub Pages.

## La portada y la lectura a fondo se publican idénticas a sus artefactos

Desde diciembre de 2026 el sitio funciona como Ecos: una portada corta y la lectura completa en su propia
dirección.

- **La portada** (`/`, registro «Portada clara»: papel cálido, tinta de noche, Imbue para los nombres y
  Bitter para leer) dice en una pantalla qué ofrece Torre D. Babel y, en una lectura de un minuto, cómo lo
  hace; termina invitando a la lectura a fondo y a escribir. Es copia exacta del artefacto «Torre D. Babel ·
  Portada» (https://claude.ai/artifact/3F9pXH7RNbqATt3BKGysgi): el estilo y el cuerpo están en
  `src/portada/` y se copian con `python3 herramientas/copiar-portada.py ARTEFACTO.html`. Las letras las
  sirve el sitio (`src/layouts/Portada.astro`).
- **La lectura a fondo** (`/datosyprocesos/`) es la portada anterior: la pregunta de madurez, la torre, el
  camino y la norma. Desde el 9 de diciembre de 2026 va en el mismo fondo claro de la portada y todo está
  quieto y completo al cargar: el dibujo de la apertura, la torre con sus cuatro tarjetas y la constelación ya
  no esperan a que el lector baje. Es copia exacta del artefacto «Torre D. Babel · Datos y procesos»
  (https://claude.ai/artifact/HFjH4CdTu5KDdfQRmXSPDA), con su hoja de estilos (`src/styles/datosyprocesos.css`,
  plantilla `src/layouts/Lectura.astro`) y su guion; se copia con `python3 herramientas/copiar-datos.py
  ARTEFACTO.html`. Las diferencias son solo de lugar: el logo lleva a la portada, los enlaces a Artículos y
  Demos son internos, los logos salen de `public/marcas/` y el formulario de contacto vive en
  `src/components/Formulario.astro`.

**Barras de lectura.** La portada, `/datosyprocesos/` y las dos páginas de Ecos tienen arriba una barra que se
llena a medida que se baja. La llena un guion corto, no una animación de CSS ligada al desplazamiento, porque
esa técnica no funciona en todos los navegadores y se apaga cuando el lector pide menos movimiento.

**Para que sigan así:** cambie primero el artefacto, cópielo aquí y compare. `ARTEFACTO.html` es el HTML del
artefacto sin el esqueleto que agrega la publicación (empieza en `<title>`). Para comparar:

```bash
python3 herramientas/preparar.py ARTEFACTO.html /tmp/artefacto   # copia local con las letras del sitio
npm run build
python3 -m http.server 4331 --directory /tmp/artefacto &
python3 -m http.server 4332 --directory dist &
node herramientas/mirar.cjs http://localhost:4331/ 390 /tmp/a390
node herramientas/mirar.cjs http://localhost:4332/ 390 /tmp/s390   # o /datosyprocesos/
python3 herramientas/diferencia.py /tmp/a390 /tmp/s390             # debe dar 0 %
```

Repítalo a 1440, 768 y 390 px. Las capturas se toman con movimiento reducido: así el cielo y la animación
de la portada quedan quietos y la comparación es exacta. El 9 de diciembre de 2026 las dos páginas dieron
0 % en los tres anchos. Cada artefacto se publica desde su propia ruta de archivo: publicar desde una ruta
que ya se usó para otro artefacto lo reemplaza.

**Simetría.** Cada logo, ícono, foto o dibujo va centrado en la caja que lo contiene, a lo ancho y a lo alto:
encima del texto, los dos sobre el eje de la caja; al lado del texto, a media altura del texto y con el mismo
aire arriba y abajo de la fila. Los dibujos de tarjetas hermanas comparten la línea de suelo, aunque eso deje
uno más bajo que otro dentro de su marco. Para comprobarlo en todas las páginas:

```bash
npm run build && npx astro preview --port 4329 &
rutas=$(cd dist && find . -name index.html | sed 's|^\.||; s|index.html$||' | sort)
for ancho in 390 768 1440; do python3 herramientas/simetria.py http://localhost:4329 $ancho $rutas; done
```

Debe dar «0 descentradas» en todas (requiere `pip install playwright` y `playwright install chromium`). La
marca de fin de artículo y el ornamento sobre la cita destacada se apartan a propósito y el guion no los mide.
El 9 de diciembre de 2026 las 33 páginas dieron 0 en los tres anchos.

## Qué hay en el proyecto

| Ruta | Qué es |
| --- | --- |
| `src/pages/index.astro`, `src/portada/` y `src/layouts/Portada.astro` | La portada (registro Portada clara) |
| `src/pages/datosyprocesos.astro`, `src/styles/datosyprocesos.css` y `src/layouts/Lectura.astro` | La lectura a fondo, en el fondo claro de la portada |
| `src/styles/noche.css` | El registro Noche clara de las páginas de contacto (ya no se regenera desde el artefacto) |
| `herramientas/` | Copiar los artefactos al sitio y compararlos (ver arriba) |
| `src/components/Formulario.astro` | El formulario de contacto (ver «El formulario de contacto») |
| `src/pages/contacto/` | La página de contacto y la de agradecimiento, en Noche clara |
| `src/styles/contacto.css` | Lo propio de las páginas de contacto: el cielo quieto y la torre de estrellas |
| `src/styles/marco.css` | La cabecera con el logo principal y el pie con la firma, para las páginas interiores |
| `src/styles/libro.css` | El interior de los artículos y demos (registro Libro subrayado) |
| `src/content/articulos/` | Un archivo `.md` por artículo. Cada uno es una página propia |
| `src/pages/demos/index.astro` | La página de demos |
| `src/clases/` y `src/layouts/Clase.astro` | Los laboratorios de clase, uno por sesión (ver «Laboratorios de clase») |
| `src/ecos/` y `src/layouts/Ecos.astro` | Ecos, la revista de divulgación filosófica, un número por carpeta (ver «Ecos») |
| `src/layouts/Noche.astro` | Plantilla del registro Noche clara: letras y estilo de las páginas de contacto |
| `src/layouts/NocheMarco.astro` | Cabecera, pie y apertura corta de las páginas de contacto |
| `src/layouts/Base.astro` | Plantilla de las páginas interiores: cabecera, pie y datos para buscadores |
| `src/layouts/Articulo.astro` | La plantilla de cada artículo |
| `src/components/Cabeza.astro` | Título, descripción e imagen para Google y redes sociales |
| `src/sitio.ts` | Razón social, correo, sello y descripción del sitio (no se publican NIT ni teléfono) |
| `public/marcas/` | Los dos logos: `torre.png` (principal) y `firma.png` (la firma D'Babel) |
| `public/` | Ícono, imagen para redes, `CNAME` y `robots.txt` |
| `.github/workflows/publicar.yml` | Publica el sitio cada vez que usted sube cambios |

---

## Paso a paso: del computador a torredbabel.com

Necesita una cuenta de GitHub, Git y Node.js 22 o más reciente instalados en su computador.
Los pasos 1 a 5 se hacen una sola vez.

### 1. Ver el sitio en su computador

Descomprima la carpeta, ábrala en una terminal y ejecute:

```bash
npm install
npm run dev
```

Abra `http://localhost:4321` en el navegador. Mientras `npm run dev` siga corriendo, cada cambio
que guarde se ve al instante. Para detenerlo, presione `Ctrl + C`.

### 2. Crear el repositorio en GitHub

1. En GitHub, pulse **New repository**.
2. Nombre: `torredbabel` (o el que prefiera).
3. Visibilidad: **Public**. GitHub Pages es gratuito para repositorios públicos; para uno privado
   se necesita un plan pago.
4. No marque ninguna opción de README, `.gitignore` ni licencia: el proyecto ya los trae.
5. Pulse **Create repository** y deje abierta esa página.

### 3. Subir el proyecto

En la terminal, dentro de la carpeta del proyecto (cambie `SU-USUARIO` por su usuario de GitHub):

```bash
git init
git add .
git commit -m "Primera versión del sitio"
git branch -M main
git remote add origin https://github.com/SU-USUARIO/torredbabel.git
git push -u origin main
```

### 4. Activar GitHub Pages

1. En el repositorio, vaya a **Settings → Pages**.
2. En **Build and deployment → Source**, elija **GitHub Actions**.
3. Vaya a la pestaña **Actions**. Verá el flujo «Publicar el sitio» en marcha. Si no arrancó,
   ábralo y pulse **Run workflow**.
4. Cuando termine con una marca verde (uno o dos minutos), el sitio queda en una dirección
   provisional que aparece en **Settings → Pages**.

### 5. Conectar el dominio torredbabel.com

**En GitHub:** en **Settings → Pages → Custom domain**, escriba `torredbabel.com` y pulse **Save**.
El archivo `public/CNAME` del proyecto ya lleva ese dominio.

**En Squarespace:** entre a **Domains → torredbabel.com → DNS** y agregue estos registros:

| Tipo | Host | Valor |
| --- | --- | --- |
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| AAAA | @ | 2606:50c0:8000::153 |
| AAAA | @ | 2606:50c0:8001::153 |
| AAAA | @ | 2606:50c0:8002::153 |
| AAAA | @ | 2606:50c0:8003::153 |
| CNAME | www | SU-USUARIO.github.io |

> **Cuidado con el correo.** No borre los registros **MX** ni los **TXT** que ya existan
> (SPF, DKIM, verificaciones de Google). De ellos depende que contacto@torredbabel.com siga
> recibiendo correo. Si Squarespace muestra registros **A** o **CNAME www** predeterminados que
> apuntan a Squarespace, elimine solo esos, porque chocan con los de GitHub.

Los cambios de DNS tardan desde minutos hasta 24 horas. Cuando GitHub confirme el dominio,
vuelva a **Settings → Pages** y marque **Enforce HTTPS**.

**Recomendado:** en la configuración de **su cuenta** de GitHub (no del repositorio), en
**Settings → Pages → Add a domain**, verifique torredbabel.com con el registro TXT que GitHub le
indique. Así nadie más puede usar su dominio en GitHub.

### 6. Que Google lo encuentre

1. Entre a [Google Search Console](https://search.google.com/search-console) y agregue la
   propiedad de tipo **Dominio**: `torredbabel.com`.
2. Google le dará un registro **TXT**. Agréguelo en el DNS de Squarespace, igual que en el paso 5.
3. Ya verificado, vaya a **Sitemaps** y envíe `https://torredbabel.com/sitemap-index.xml`.
   El mapa solo anuncia lo que se alcanza desde el menú (portada, datos y procesos, artículos, demos y contacto, y Ecos);
   los laboratorios de clase y las páginas que se comparten por enlace no se anuncian
   (se decide en `astro.config.mjs`).

Google suele tardar entre unos días y algunas semanas en mostrar un sitio nuevo. Cada artículo
lleva título, descripción, fecha e imagen para buscadores y redes sociales.

---

## Publicar un artículo nuevo

1. Copie `src/content/articulos/que-es-una-venta.md` con un nombre nuevo, en minúsculas y con
   guiones: `src/content/articulos/el-dato-y-la-pregunta.md`. Ese nombre será la dirección:
   `torredbabel.com/articulos/el-dato-y-la-pregunta/`.
2. Cambie los datos del encabezado (entre las dos líneas `---`):

```yaml
titulo: "El dato y la pregunta"
descripcion: "Lo que aparece en Google bajo el título. Máximo 170 caracteres."
fecha: 2026-10-20
bajada: "Una o dos frases que abren el artículo."
apertura: "Una pregunta o una apuesta que va antes del título (opcional)."
epigrafe:            # opcional
  texto: "La cita, sin comillas."
  autor: "Autor"
  obra: "Obra"
  lugar: "Capítulo o año"
aforismo: "La frase que se lleva el lector (opcional)."
notas:               # notas de método y fuentes (opcional)
  - "De dónde salen los datos o la cita."
borrador: false      # true = no se publica todavía
```

Ponga los textos entre comillas: así un signo de dos puntos dentro de una frase no rompe nada.

3. Escriba el cuerpo en Markdown. Para los resaltadores use estas marcas, con el sentido de siempre:

```html
<mark class="oro">lo que se suele creer</mark>
<mark class="rosa">lo que muestra el dato</mark>
<mark class="lino">el contexto</mark>
<span class="pluma">La única frase subrayada de la sección.</span>
```

Subraye poco: menos de una de cada diez palabras.

4. Revise con `npm run dev` y publique:

```bash
git add .
git commit -m "Artículo: El dato y la pregunta"
git push
```

En uno o dos minutos el artículo está en línea y aparece en la lista de `/articulos/`.

## Agregar una demo

- **Demo que corre en el navegador** (como la de «¿Cuánto se vendió en septiembre?»): se escribe
  en `src/pages/demos/index.astro` o en una página nueva dentro de `src/pages/demos/`. Sirve para
  ejercicios con JavaScript, Python en el navegador (Pyodide o JupyterLite), consultas SQL
  (DuckDB-WASM) o apps de Streamlit (stlite). No necesita servidor.
- **Demo que necesita un servidor** (un modelo pesado, una base de datos, una máquina virtual):
  vive en otro servicio y se muestra dentro de la página con el componente `DemoExterno`:

```astro
---
import DemoExterno from '../../components/DemoExterno.astro';
---
<DemoExterno titulo="Pronóstico de demanda" src="https://demos.torredbabel.com/pronostico/" />
```

## El formulario de contacto

La lectura a fondo (`/datosyprocesos/`, sección «Conversemos») y `torredbabel.com/contacto/` tienen el
mismo formulario (`src/components/Formulario.astro`); la portada, la cabecera y el pie de las páginas
interiores llevan a `/contacto/`.

**Adónde va cada mensaje.** Desde el 9 de diciembre de 2026 lo recibe la aplicación web de Google Apps
Script de Torre D. Babel, la misma de la suscripción a Ecos (proyecto «Ecos · Suscripción» en la cuenta
babeltran@torredbabel.com; su código está en `herramientas/formularios.gs`). La aplicación:

- guarda el mensaje en la hoja «Torre D. Babel · Mensajes de contacto» de Google Drive (fecha, nombre,
  correo, organización, mensaje, autorización, página y estado «Por responder»);
- avisa a contacto@torredbabel.com con el asunto «Nuevo mensaje desde torredbabel.com: …». Para
  contestar basta con **Responder**: la respuesta va al correo de quien escribió.

Antes lo hacía FormSubmit, que el 9 de diciembre de 2026 respondía «Server Error» y dejó de entregar.

**Cómo funciona.**

- Con guion (casi todos los visitantes), el mensaje se envía sin salir de la página, como texto plano
  para que el navegador no pida permiso previo a Google, y aparece un agradecimiento con el correo al que
  se responderá. Si el envío falla, el texto queda en el formulario y la página ofrece el correo para
  escribir desde el programa de cada quien.
- Sin guion, el formulario va a la aplicación web, que lleva de vuelta a `/contacto/gracias/`.
- Contra el correo basura hay un campo trampa invisible (`_honey`): si un robot lo llena, el mensaje no
  se guarda.

**Si se cambia la aplicación,** pegue el código nuevo en el editor de Apps Script, guárdelo y publíquelo en
**Implementar → Administrar las implementaciones → Editar → Nueva versión**. Así la dirección del formulario
no cambia. Una implementación nueva tendría otra dirección y habría que cambiarla en el formulario y en Ecos.

**Datos personales (Ley 1581 de 2012).** El formulario pide solo lo necesario para responder y una
autorización expresa, obligatoria, que dice para qué se usan los datos, dónde se guardan (una hoja de
Torre D. Babel en Google Workspace, servicio de Google que opera fuera de Colombia) y cómo pedir que se
corrijan o se borren.

**Si cambia el correo,** cámbielo en `src/sitio.ts`; en `herramientas/formularios.gs` (`AVISO`, y publique
una versión nueva); en `src/components/Formulario.astro` (la nota de la autorización y el enlace `mailto:`
con su texto); en el pie de la portada y de la lectura a fondo (`src/portada/portada.html` y
`src/pages/datosyprocesos.astro`) y en sus artefactos.

## Laboratorios de clase

Cada laboratorio de clase vive en una dirección con el curso y el número de la sesión, para
seguir el curso lección por lección:

| Dirección | Curso | Sesión |
| --- | --- | --- |
| `torredbabel.com/masvalendatos03` | Más valen datos que percepciones (AFPN0087) | 3 · Laboratorio del promedio |
| `torredbabel.com/diseñometricas03` | Diseño de métricas para el marketing (AFPN0097) | 3 · Laboratorio de adquisición |
| `torredbabel.com/masvalendatos04` | Más valen datos que percepciones (AFPN0087) | 4 · Laboratorio de visualización |
| `torredbabel.com/diseñometricas04` | Diseño de métricas para el marketing (AFPN0097) | 4 · Laboratorio de conversión y atribución |
| `torredbabel.com/masvalendatos05` | Más valen datos que percepciones (AFPN0087) | 5 · Laboratorio de análisis exploratorio |
| `torredbabel.com/diseñometricas05` | Diseño de métricas para el marketing (AFPN0097) | 5 · Laboratorio de retención y lealtad |
| `torredbabel.com/masvalendatos06` | Más valen datos que percepciones (AFPN0087) | 6 · Laboratorio de segmentación RFM |
| `torredbabel.com/diseñometricas06` | Diseño de métricas para el marketing (AFPN0097) | 6 · Laboratorio de ROI de marketing |
| `torredbabel.com/masvalendatos07` | Más valen datos que percepciones (AFPN0087) | 7 · Laboratorio de IA generativa |
| `torredbabel.com/masvalendatos08` | Más valen datos que percepciones (AFPN0087) | 8 · Laboratorio de regresión y predicción |
| `torredbabel.com/diseñometricas07` | Diseño de métricas para el marketing (AFPN0097) | 7 · Laboratorio de métricas de marca y analítica digital |
| `torredbabel.com/diseñometricas08` | Diseño de métricas para el marketing (AFPN0097) | 8 · Laboratorio de scorecards y dashboards |
| `torredbabel.com/programaciondatos03` | Programación y Analítica de Datos (AFPN0006) | 3 · Laboratorio de ciclos (for y while) |
| `torredbabel.com/pad04` | Programación y Analítica de Datos (AFPN0006) | 4 · Laboratorio de estructuras (listas, tuplas, diccionarios, conjuntos y registros) |
| `torredbabel.com/pad04taller` | Programación y Analítica de Datos (AFPN0006) | 4 · Taller de listas y tuplas (práctica autónoma) |
| `torredbabel.com/pad05` | Programación y Analítica de Datos (AFPN0006) | 5 · Laboratorio de pronóstico (exploración de datos y machine learning) |

- Son material de clase: no llevan la cabecera ni el pie de Torre D. Babel, ni el nombre del
  docente. Lo importante es el mensaje: el pie trae solo el correo de contacto.
- Cada uno tiene tres archivos con el mismo nombre de la dirección:
  `src/clases/<dirección>/laboratorio.css` (estilo), `src/clases/<dirección>/laboratorio.html`
  (cuerpo y guion) y `src/pages/<dirección>.astro` (título, descripción y letras). La plantilla
  común es `src/layouts/Clase.astro`.
- El estilo y el cuerpo son copia del laboratorio publicado como artefacto; se corrigen en su
  fuente y se vuelven a copiar, no se editan aquí a mano. La única diferencia es que las letras
  las aloja el sitio, como en el resto de las páginas.
- Si la dirección lleva eñe, agregue en `astro.config.mjs` la versión sin eñe, que lleva a la
  original: `/disenometricas03` abre `/diseñometricas03`; `/disenometricas04`, `/diseñometricas04`, `/disenometricas05`, `/diseñometricas05`, `/disenometricas06`, `/diseñometricas06`, `/disenometricas07`, `/diseñometricas07`, y `/disenometricas08`, `/diseñometricas08`.
- La sesión siguiente es otra dirección (`masvalendatos05`); las anteriores no se borran. Un taller o
  una práctica de la misma sesión lleva la dirección de la sesión y una palabra (`pad04taller`).
- Desde la sesión 4, Programación y Analítica de Datos usa la dirección corta `pad<NN>`
  (`pad04`, `pad05`…): cabe en un QR pequeño y se dicta en clase sin deletrear. La sesión 3 sigue en
  `programaciondatos03`.
- Los laboratorios de Programación corren Python en el navegador con Pyodide 0.26.4, que la página
  descarga de cdn.jsdelivr.net la primera vez (unos 10 MB). El código de los estudiantes no sale
  de su navegador.

## Ecos, la revista de divulgación filosófica

Ecos es la revista de divulgación filosófica de Torre D. Babel. Sale cada quince días y cada número pone a
un maestro frente a otra tradición. El número 1, «La segunda flecha» (el Buda y los filósofos), vive en
`torredbabel.com/ecos-buda/`; el número 2, «El corazón inquieto» (Cristo y los filósofos, 25 de diciembre de
2026), en `torredbabel.com/ecos-cristo/`.

| Dirección | Qué es |
| --- | --- |
| `/ecos-buda/` | Portada del número: el gráfico de las dos flechas, una lectura de un minuto, la invitación al artículo y la suscripción |
| `/ecos-buda/la-segunda-flecha/` | El artículo |
| `/ecos-buda/gracias/` | Agradecimiento de la suscripción para quien navega sin guion (no sale en los buscadores); sirve a todos los números |
| `/ecos-cristo/` | Portada del número 2: el Sermón de la montaña de Carl Bloch con cuatro frases del Sermón del Monte, la lectura de un minuto, el gráfico de las búsquedas que se calman al llegar, la invitación (con el Pantocrátor del Sinaí) y la suscripción |
| `/ecos-cristo/el-corazon-inquieto/` | El artículo del número 2 |

- **Sin la cabecera ni el pie del sitio, sobre blanco.** Así lo decidió Alex en diciembre de 2026: el
  encabezado es solo el nombre de la revista y el pie es la suscripción. Torre D. Babel aparece como editor
  en la última línea, junto con la periodicidad, el número, la licencia y el correo de correcciones.
- **La portada es corta.** Primero un gráfico; después una lectura de un minuto que deje una reflexión a
  quien no siga leyendo, y una invitación al artículo para quien quiera ir a fondo.
- **Cada número tiene el aspecto de la cultura que visita.** El número 1 usa el blanco de algodón, el añil,
  la laca y el oro de la India antigua; el número 2, los mosaicos de las primeras comunidades cristianas de
  Galilea (oro de tesela, azul del lago, verde de olivo) y el rojo de rúbrica para las palabras de Jesús. El
  nombre ECOS va en Imbue, la didona condensada libre más cercana a la letra del logo TORRE·D·BABEL.
- **Archivos.** El estilo y el cuerpo de cada página están en `src/ecos/<número>/` y son copia del artefacto
  «Ecos · Revista de divulgación filosófica» (https://claude.ai/artifact/GGxNXi6hLQt8A8bRxdcyMP): se corrigen allá y se vuelven
  a copiar. Las fotografías y la imagen para compartir están en `public/ecos-<número>/`. En el artefacto las
  imágenes van incrustadas y en el sitio son archivos, así que un cambio de estilo o de guion se aplica igual
  en los dos lugares (así se hizo el hilo de lectura del 9 de diciembre de 2026). El número 2 tiene su propio
  artefacto, «Ecos · Número 2 · El corazón inquieto» (https://claude.ai/artifact/Tp76ekPPkpH2ZZfzaWZgAX): mapas,
  láminas y ornamentos son SVG en línea, y las pinturas, los mosaicos y las fotografías (el Bloch de la portada, el
  Pantocrátor de la tarjeta y veintidós obras del artículo, del 28 de diciembre de 2026) son JPEG en `arte/` dentro del artefacto y en
  `public/ecos-cristo/arte/` en el sitio. Sus créditos y licencias están en «Sobre esta pieza → Arte, fotografías
  y poemas». Su estilo parte del del número 1 y le pone encima el del número 2; los enlaces son relativos en el
  artefacto y absolutos en el sitio.
- **Suscripción.** Desde el 9 de diciembre de 2026 no usa FormSubmit (ese día respondía «Server Error»).
  La recibe la aplicación web de Google Apps Script «Ecos · Suscripción», en la cuenta
  babeltran@torredbabel.com: guarda cada suscripción en la hoja «Ecos · Suscriptores» de Google Drive
  (fecha, correo, nombre, autorización, página y estado; no repite correos) y avisa a
  contacto@torredbabel.com con el asunto «Nueva suscripción a Ecos». Pide solo el correo (el nombre es
  opcional) y la autorización de la Ley 1581 de 2012. El guion envía el formulario como texto plano, para
  que el navegador no pida permiso previo a Google; sin guion, el formulario va a la aplicación web y vuelve
  a `/ecos-buda/gracias/`. El código de la aplicación está en `herramientas/formularios.gs` (la misma del formulario de contacto): si se
  cambia, se pega en el editor de Apps Script y se publica una versión nueva de la misma implementación,
  para que la dirección no cambie. Para dar de baja a alguien, se cambia su «Estado» a «Baja» en la hoja.
- **Mayúsculas.** GitHub Pages distingue mayúsculas en las direcciones. Si alguien escribe `/ecos-Buda`, la
  página 404 lo lleva a `/ecos-buda/`.

## Comandos

| Comando | Qué hace |
| --- | --- |
| `npm install` | Instala lo necesario (una vez, o al cambiar de computador) |
| `npm run dev` | Abre el sitio en `http://localhost:4321` para revisar |
| `npm run build` | Construye el sitio final en la carpeta `dist/` |
| `npm run preview` | Muestra en el navegador lo que se construyó en `dist/` |
