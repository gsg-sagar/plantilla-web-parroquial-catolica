# Plantilla web parroquial

Web completa y gratuita para una parroquia católica, pensada para parroquias pequeñas sin presupuesto ni informático. Se publica gratis con **GitHub Pages** y la edita el párroco (o quien él diga) desde un **panel con formularios**, sin tocar código.

> Todo lo que verás al abrirla es **de ejemplo** ("Parroquia de San Ejemplo", en "Villaejemplo"). Cámbialo por los datos de tu parroquia siguiendo los pasos de abajo.

## Qué incluye

**Para la gente**
- Portada con las **próximas misas**, "esta semana en la parroquia", avisos y el versículo del día.
- **Horarios y calendario** en una sola página: horario habitual, semana, mes a mes y año litúrgico (colores, solemnidades, jornadas de la Iglesia, fiestas locales). Las catequesis se marcan como suspendidas en las solemnidades.
- **Avisos** que caducan solos y **horario especial de Navidad** que se oculta al terminar.
- **Oración**: lecturas del día, santo del día, intención del Papa del mes, Oficio divino (opcional, ver abajo), **rosario** con los misterios del día, **rosario guiado paso a paso**, **rezar escuchando** y **rezar a dos coros** (tú dices tu parte y la web contesta), **oraciones** (con versión en latín), **Vía Crucis** (solo en Cuaresma), **novenas** (solo en sus fechas) y **confesión** con examen de conciencia.
- **Ángelus** en portada a mediodía (Regina Coeli en Pascua).
- Pastoral y catequesis, cofradías, historia con **recorrido por el templo**, galería, contacto y donativos.
- **Lectura en voz alta** con la voz más natural del dispositivo, o con grabaciones naturales gratuitas (ver `5-GENERAR-VOCES.bat`).
- **App instalable** (PWA) que funciona sin conexión, con **modo oscuro** de verdad en la app.
- En español, y preparada para valenciano e inglés (se activan en *Datos de la parroquia → Idiomas* y quitando `hidden: true` de esos campos en `.pages.yml`). Tamaño de letra ajustable y accesibilidad revisada (sin errores en axe).
- Datos para Google (ficha de la iglesia y eventos especiales).

**Para quien la mantiene**
- Sin bases de datos ni servidor: HTML, CSS y un solo archivo JavaScript sin dependencias.
- **Panel de edición** con Pages CMS (`.pages.yml`), agrupado por secciones y con listas plegables.
- Sin cookies, sin analítica y sin tipografías de Google: la política de privacidad incluida lo explica.

## Primeros pasos

1. **Crea tu copia.** Arriba en GitHub pulsa **Use this template → Create a new repository**.
2. **Publícala.** En tu repositorio: *Settings → Pages → Branch: `main` / `(root)` → Save*. En uno o dos minutos estará en `https://TU-USUARIO.github.io/TU-REPOSITORIO/`.
3. **Conecta el panel.** Entra en https://app.pagescms.org con tu cuenta de GitHub y elige el repositorio.
4. **Pon tus datos.** En el panel, abre **Datos de la parroquia** (nombre, localidad, diócesis, dirección, dominio, idiomas…) y después el resto de apartados: horarios, avisos, pastoral, cofradías, contacto y donativos…
5. **Regenera las páginas.** Los títulos y la cabecera se escriben al generar las páginas. Después de cambiar *Datos de la parroquia*, descarga el repositorio y haz doble clic en `herramientas/3-REGENERAR-PAGINAS.bat` (necesita Python), o ejecuta `python3 herramientas/construir/construir.py`, y publica.
6. **Cambia las imágenes.** Sustituye las de `imagenes/` (son dibujos de ejemplo) por fotos de tu parroquia **con los mismos nombres**, o súbelas desde el panel. Cambia también el escudo (`imagenes/escudo.webp`), los iconos de la app (`imagenes/app/`), `favicon.ico`, `favicon.png` y `apple-touch-icon.png`.
7. **Revisa los textos fijos** de `datos/textos.json` (presentación, historia, lemas) y la **política de privacidad** (`herramientas/construir/fuentes/politica.html`).

La guía de mantenimiento está en `herramientas/documentacion/` y la explicación de cada herramienta en `herramientas/LEEME.txt`.

## Estructura

```
datos/          Todo el contenido (JSON): lo edita el panel
  sitio.json      Nombre, localidad, diócesis, dirección, dominio, idiomas
  textos.json     Textos fijos (español; también VA/EN) (admite {sitio.nombre}, {sitio.localidad}…)
assets/         CSS, JavaScript y tipografías
imagenes/       Fotos e iconos (los de ejemplo se sustituyen)
herramientas/   Generador de páginas, Oficio, voces, servidor local y .bat (no se publican)
*.html          Páginas generadas: no se editan a mano (se rehacen con 3-REGENERAR-PAGINAS.bat)
```

## Derechos de los textos: importante

- **Lecturas y santo del día**: se piden en el momento al servicio **Evangelizo** (traducción *El Libro del Pueblo de Dios*). Revisa sus condiciones de uso.
- **Oficio divino** y **respuestas de la Misa**: los textos litúrgicos oficiales en España son propiedad de la **Conferencia Episcopal Española**. Por eso esta plantilla **no los incluye**. `4-GENERAR-OFICIO-DIVINO.bat` los genera con la biblioteca libre `breviarium`, y el apartado "La Misa" se activa al rellenar `datos/misa.json`. Pide permiso a la CEE (Secretariado de la Comisión Episcopal de Liturgia) antes de publicarlos.
- **Oraciones tradicionales**, rosario y letanías: de uso común en la Iglesia.
- **Oraciones en latín**: de [Oraciones Latín-Castellano](https://github.com/gsg-sagar/oracioneslatin).
- **Meditaciones del Vía Crucis, novenas y examen de conciencia**: textos propios de esta plantilla (licencia CC BY-SA 4.0). Conviene que los revise un sacerdote antes de publicarlos y se pueden cambiar desde el panel.

## Limitaciones

- Pensada para **España**: hora de Madrid, calendario litúrgico español (Ascensión y Corpus en domingo) y política de privacidad según el RGPD y la LSSI. Para otros países hay que adaptar la zona horaria en `assets/js/app.js` y la política de privacidad.
- La lectura en voz alta depende del navegador si no se generan las grabaciones. `5-GENERAR-VOCES.bat` usa el servicio de lectura de Microsoft Edge, que no es un servicio oficial para webs.
- Se ofrece **tal cual, sin soporte**. Si te es útil, ¡que lo sea para tu parroquia!

## Licencias

- **Código**: MIT © 2026 Ginés Saval García (ver `LICENSE`).
- **Textos propios** (meditaciones, novenas, examen de conciencia, ayudas): [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es).
- **Tipografías** EB Garamond y Source Serif 4: SIL Open Font License 1.1 (ver `assets/fonts/LICENCIA-FUENTES.txt`).

## Autor y contacto

Creada por **Ginés Saval García**. Para cualquier contacto: [LinkedIn](https://www.linkedin.com/in/gin%C3%A9s-saval-garc%C3%ADa-355756345/).

Hecho con la ayuda de [Claude AI](https://claude.ai).

*Ad maiorem Dei gloriam.*
