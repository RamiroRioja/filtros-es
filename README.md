# Filtros ES

Lista de filtros para sitios en español que las listas grandes cubren mal: anuncios invasivos, ventanas emergentes y carteles de "desactivá tu bloqueador".

No es una extensión. Es una lista que se agrega a un bloqueador que ya tengas instalado.

> Estado: el repo trae la estructura y plantillas. Las reglas para sitios reales se van agregando con la [guía](docs/GUIA.md).

## Instalar

Dirección de la lista (cambiá `RamiroRioja` si el repo está en otra cuenta):

```
https://raw.githubusercontent.com/RamiroRioja/filtros-es/main/filtros.txt
```

**uBlock Origin** (recomendado, en Firefox): panel de control → *Listas de filtros* → *Importar* → pegar la dirección → *Aplicar cambios*.

**Brave**: abrir `brave://settings/shields/filters` → *Agregar listas de filtros personalizadas* → pegar la dirección.

Las reglas avanzadas contra detectores (scriptlets) funcionan completas en uBlock Origin. Brave admite solo una parte, y uBlock Origin Lite (Chrome) es más limitado.

## Reportar un sitio

Abrí un [issue](../../issues/new/choose) con la dirección exacta de la página y una captura.

## Colaborar

Leé [docs/GUIA.md](docs/GUIA.md). Antes de enviar cambios:

```powershell
python herramientas/validar.py
```

## Licencia

La lista se publica bajo [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
