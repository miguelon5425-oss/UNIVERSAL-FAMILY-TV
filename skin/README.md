# UNIVERSAL FAMILY TV — Skin

Base visual personalizada para Kodi 21.2 Omega.

## Pantalla principal
- Películas: abre la pantalla secundaria de películas.
- Series: abre la pantalla secundaria de series.
- Dibujos animados: abre una pantalla para la colección Animation.
- TV en vivo: abre la pantalla secundaria de PVR.
- Deportes: abre el catálogo de complementos de vídeo.
- Jellyfin: abre una pantalla con accesos a JellyCon y ajustes.
- Complementos de vídeo y YouTube: accesos a los servicios correspondientes.
- Ajustes: abre una pantalla de configuración.

## Pantallas secundarias
- `Custom_1100_Movies.xml`: acceso a la biblioteca de películas.
- `Custom_1101_LiveTV.xml`: canales y guía PVR.
- `Custom_1102_Entertainment.xml`: complementos de vídeo y YouTube.
- `Custom_1103_TVShows.xml`: acceso a la biblioteca de series.
- `Custom_1104_Animation.xml`: accesos a la colección de animación y Jellyfin.
- `Custom_1105_Jellyfin.xml`: JellyCon y ajustes.
- `Custom_1106_Settings.xml`: ajustes de Kodi y complementos instalados.

## Recursos
- `1080i/Font.xml`: fuentes de la interfaz.
- `colors/defaults.xml`: paleta oscura con acento cian.
- `language/resource.language.es_es/strings.po`: primeras cadenas en español.

## Android TV y Fire TV
Los controles tienen áreas grandes y navegación espacial para cruceta, OK y Atrás. El diseño también admite interacción táctil. La navegación con mandos físicos debe verificarse en dispositivos reales antes de declarar compatibilidad probada.

## Limitaciones y estado
Esta es una skin en desarrollo, no una skin completa certificada ni un APK independiente. GitHub Actions valida sintaxis XML, JSON y referencias de fuentes; no ejecuta Kodi ni comprueba el comportamiento visual.
La pantalla de animación reutiliza la biblioteca de series de Kodi como alternativa. Para una colección separada, crea una biblioteca Animation en Kodi/Jellyfin y configúrala en JellyCon.
Los complementos de terceros están documentados en `config/addons.json`; consulta `docs/ADDON_STATUS.md`. Sus nombres no implican que estén instalados o verificados.
