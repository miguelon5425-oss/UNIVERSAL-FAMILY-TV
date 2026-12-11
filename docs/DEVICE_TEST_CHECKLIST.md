# Pruebas reales de UNIVERSAL FAMILY TV

Estado de esta guía: pendiente de ejecución manual en Kodi 21.2 Omega.

## Antes de empezar

- [ ] Tener Kodi 21.2 Omega instalado.
- [ ] Descargar el artefacto `UNIVERSAL-FAMILY-TV-Skin` desde la ejecución correcta de **Package UNIVERSAL FAMILY TV skin** en GitHub Actions.
- [ ] Conservar el ZIP sin modificarlo.
- [ ] No introducir contraseñas, tokens ni URLs privadas en capturas o registros que se compartan.

## Instalación de la skin

- [ ] Instalar el ZIP desde **Complementos → Instalar desde un archivo ZIP**.
- [ ] Abrir **Ajustes → Interfaz → Skin**.
- [ ] Seleccionar **UNIVERSAL FAMILY TV**.
- [ ] Confirmar que Kodi vuelve a la pantalla principal sin errores.
- [ ] Si Kodi informa de una dependencia o incompatibilidad, cancelar y conservar Estuary; anotar el mensaje exacto.

## Pantalla principal y navegación

- [ ] Se muestra el título UNIVERSAL FAMILY TV y las nueve opciones.
- [ ] El foco inicial aparece claramente en **Películas**.
- [ ] El mando permite moverse por la cuadrícula con arriba, abajo, izquierda y derecha.
- [ ] El botón de selección abre la opción enfocada.
- [ ] Atrás/Escape vuelve a la pantalla anterior o al inicio según corresponda.
- [ ] El foco no desaparece ni queda atrapado fuera de los botones.
- [ ] Los textos no se cortan ni se superponen.

## Ventanas de categorías

- [ ] Películas abre la ventana 1100.
- [ ] TV en vivo abre la ventana 1101; comprobar PVR solo si está configurado.
- [ ] Deportes abre la ventana 1102.
- [ ] Series abre la ventana 1103.
- [ ] Dibujos animados abre la ventana 1104.
- [ ] Jellyfin abre la ventana 1105; comprobar JellyCon solo si está instalado y configurado.
- [ ] Ajustes abre la ventana 1106.
- [ ] Cada pantalla secundaria permite volver al inicio.

## Complementos externos

- [ ] Complementos de vídeo abre la sección de complementos de Kodi.
- [ ] YouTube intenta abrir `plugin.video.youtube`; si no está instalado, registrar el aviso.
- [ ] No marcar ningún complemento como funcional hasta probarlo dentro de Kodi.
- [ ] No probar ni agregar fuentes de contenido sin autorización.

## Pantalla, mando y dispositivos

Repetir las comprobaciones principales en cada dispositivo disponible:

- [ ] Android TV: mando, selección, atrás, foco y legibilidad.
- [ ] Fire TV: mando, selección, atrás, foco y legibilidad.
- [ ] Windows: ratón, teclado, Enter, Escape y navegación.
- [ ] Resolución 1920x1080.
- [ ] Resolución 1280x720 o escalado equivalente.
- [ ] Interfaz táctil en Android: los botones se pueden tocar sin dificultad.

## Informe de resultado

Anotar:
- Dispositivo y versión del sistema:
- Versión exacta de Kodi:
- Versión de la skin: 0.2.1
- Pruebas aprobadas:
- Pruebas fallidas:
- Mensaje de error:
- ¿Se pudo volver a Estuary?:

Si hay un fallo, compartir el texto del error o el fragmento pertinente de `kodi.log`. Revisar el registro antes de compartirlo y quitar datos privados.

**Criterio de aprobación:** no declarar compatibilidad de un dispositivo hasta completar sus pruebas reales. La validación de GitHub solo comprueba estructura y empaquetado; no ejecuta Kodi ni verifica reproducción, PVR o Jellyfin.
