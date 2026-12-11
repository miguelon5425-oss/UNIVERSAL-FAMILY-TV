# UNIVERSAL FAMILY TV — Skin

Base visual personalizada para Kodi 21.2 Omega.

## Pantalla principal y navegación secundaria
- **Películas:** abre una pantalla secundaria y desde allí la biblioteca de películas de Kodi.
- **Series:** abre los títulos de series de Kodi.
- **Dibujos animados:** abre la biblioteca de series; organiza la animación en una biblioteca Kodi llamada Animation.
- **TV en vivo:** abre una pantalla secundaria con accesos a Canales y Guía; requiere un servicio PVR legal configurado.
- **Deportes y complementos:** abre una pantalla secundaria con el catálogo de complementos de vídeo y YouTube.
- **Jellyfin:** ejecuta JellyCon; requiere instalarlo y configurar un servidor propio.
- **YouTube:** ejecuta el complemento de YouTube.
- **Ajustes:** abre los ajustes de Kodi.

## Recursos incluidos
- `1080i/Font.xml`: conjunto de fuentes con fuente de reserva obligatoria `font13`.
- `colors/defaults.xml`: paleta oscura con acento cian.
- `language/resource.language.es_es/strings.po`: primeras cadenas de idioma español.
- `1080i/Custom_1100_Movies.xml`: pantalla secundaria de películas.
- `1080i/Custom_1101_LiveTV.xml`: pantalla secundaria de TV en vivo.
- `1080i/Custom_1102_Entertainment.xml`: pantalla secundaria de deportes y complementos.

## Controles y compatibilidad
- Resolución base 1920×1080 (16:9).
- Botones grandes y orden lineal para navegación con cruceta/OK/Back en Android TV y Fire TV.
- Diseño también utilizable con pantalla táctil.
- Los controles de foco todavía deben probarse con mandos y dispositivos reales.
- El conjunto de fuentes usa `arial.ttf` del directorio de fuentes compartidas de Kodi; si el dispositivo no la proporciona, se deberá incluir una fuente redistribuible compatible.

## Estado y limitaciones
Esta es una base de skin en desarrollo, no una skin completa certificada ni un APK independiente. La validación de GitHub Actions comprueba sintaxis XML y referencias de fuentes, pero no sustituye la ejecución dentro de Kodi.
Los complementos externos están registrados en `config/addons.json`; consulta `docs/ADDON_STATUS.md`. Los nombres no se convierten automáticamente en IDs de paquetes ni se consideran instalados.
