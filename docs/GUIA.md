# Guía de mantenimiento

Todo se hace con Firefox + uBlock Origin y un editor de texto. Solo hace falta Python 3 para validar.

## 1. Preparar el entorno (una vez)

1. Instalar Firefox y uBlock Origin. Conviene un perfil de Firefox aparte, solo para probar.
2. En uBlock Origin → panel de control → *Configuración*: marcar *Soy un usuario avanzado*.
3. Dejar activadas las listas que vienen por defecto. Tu lista solo debe cubrir lo que esas no cubren.
4. No suscribirte a tu propia lista en ese perfil: las reglas nuevas se prueban primero en *Mis filtros*.

## 2. Flujo para cada sitio

1. **Reproducir.** Abrir la página reportada y confirmar el problema con las listas por defecto.
2. **Mirar qué carga.** Abrir el registrador de uBlock Origin (ícono de lista en el panel emergente) y recargar la página. Muestra cada pedido de red, si fue bloqueado y por qué regla.
3. **Escribir la regla** en *Mis filtros* (ver sección 3). Guardar y recargar.
4. **Comprobar que no rompe nada:** el video se reproduce, el buscador funciona, se puede iniciar sesión.
5. **Pasarla a `filtros.txt`** con su comentario (`! sitio | fecha | qué arregla`).
6. **Validar y publicar:**

```powershell
python herramientas/validar.py --subir-version
git add filtros.txt
git commit -m "sitio.com: bloquea pop-ups"
git push
```

Los usuarios reciben el cambio cuando su bloqueador actualiza la lista (la cabecera `Expires` pide una vez por día).

## 3. Qué regla usar

| Problema | Tipo de regla | Forma |
|---|---|---|
| Anuncio cargado desde otro dominio | Red | `\|\|dominio-anuncios.com^$third-party,domain=sitio.com` |
| Hueco, banner o cartel que queda visible | Cosmética | `sitio.com##.clase` o `sitio.com###id` |
| Ventanas emergentes | Red con `popup` | `\|\|dominio-popups.com^$popup` |
| El sitio comprueba si cargó un script de anuncios | Redirección | `\|\|sitio.com/js/ads.js$script,redirect=noopjs` |
| Código en la página que detecta el bloqueador | Scriptlet | `sitio.com##+js(abort-on-property-read, nombreVariable)` |
| Otra lista rompe el sitio | Excepción | `@@\|\|dominio.com^$domain=sitio.com` |

Reglas generales:

- Siempre limitar la regla al sitio (`domain=` o el dominio antes de `##`). Una regla global mal hecha rompe miles de páginas.
- Empezar por la regla más simple. Usar scriptlets solo si las de red y cosméticas no alcanzan.
- Para ocultar elementos, usar el selector de elementos de uBlock Origin (ícono del cuentagotas) y después simplificar el selector a mano. Evitar clases con letras al azar (`.x7f3a`): suelen cambiar en cada visita.

## 4. Sitios que detectan el bloqueador

Los detectores suelen usar uno de estos métodos. Para saber cuál, abrir las herramientas de desarrollador (F12) y buscar en los scripts palabras como `adblock`, `blocker` o el texto del cartel.

| Cómo detecta | Cómo se ve | Respuesta habitual |
|---|---|---|
| Carga un script "cebo" (`ads.js`, `prebid.js`) y mira si llegó | El registrador muestra ese script bloqueado | `redirect=noopjs` en vez de bloquear |
| Crea un elemento con clase tipo `ad-banner` y mira si quedó oculto | No hay pedido de red bloqueado relacionado | Excepción cosmética: `sitio.com#@#.ad-banner` |
| Revisa una variable que define el script de anuncios | El código compara algo como `window.algo === undefined` | `##+js(set-constant, algo, true)` |
| Lanza la comprobación con un temporizador | El cartel aparece unos segundos después | `##+js(no-setTimeout-if, textoDelCodigo)` |
| El código detector está en un script propio del sitio | Función con nombre reconocible | `##+js(abort-on-property-read, nombre)` |

La lista completa de scriptlets y sus parámetros está en la wiki de uBlock Origin ("Resources Library"). Los que empiezan con `trusted-` no funcionan desde listas de terceros.

Cuando un sitio cambia su detector, se repite el flujo de la sección 2. No hay una regla que sirva para siempre.

## 5. Mantener la lista sana

- Una vez por mes, revisar los bloques más viejos: si el sitio ya no existe o la regla ya no hace falta, borrarla.
- Si una regla tuya sirve para muchos sitios, proponerla en la lista grande que corresponda (EasyList Spanish o uAssets). Menos reglas propias es menos mantenimiento.
- Responder los issues aunque sea con "no lo pude reproducir": es lo que hace que la gente siga reportando.

## 6. Donaciones

- Para aceptar aportes, crear `.github/FUNDING.yml`. GitHub muestra entonces el botón *Sponsor* en el repo. Ejemplo:

```yaml
ko_fi: tu_usuario
custom: ["https://cafecito.app/tu_usuario"]
```

- Cafecito cobra en pesos y Ko-fi en dólares. Verificá las condiciones y los medios de cobro de cada plataforma para Argentina antes de publicarlo.
- Poner el enlace una sola vez en el README. No mostrar avisos ni pedir dinero dentro de las páginas.

## 7. Difusión

- Publicar la lista en [filterlists.com](https://filterlists.com), el directorio donde se buscan listas.
- Compartirla en comunidades en español donde la gente ya pregunta por estos sitios, mostrando un antes y después de un caso concreto.
