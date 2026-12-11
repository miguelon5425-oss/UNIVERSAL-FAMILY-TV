# UNIVERSAL FAMILY TV

Proyecto familiar de entretenimiento para Android TV, Fire TV y Windows.

## Objetivo
Preparar una experiencia personalizada basada en Kodi 21.2 Omega, con interfaz táctil y navegación sencilla para películas, series, dibujos animados, TV en vivo y deportes mediante servicios y complementos autorizados.

## Biblioteca familiar
Plantilla de conexión y guía inicial incluidas en `config/library.json` y `docs/JELLYFIN_SETUP.md`. Cada dispositivo se conecta al servidor propio desde Kodi/JellyCon; no se almacenan credenciales en el repositorio.

## Principios
- No incluye cuentas, contraseñas ni credenciales.
- No incluye listas IPTV privadas ni enlaces de contenido.
- No incluye Real-Debrid.
- Los complementos se instalarán desde repositorios oficiales o fuentes autorizadas.
- No distribuye contenido audiovisual protegido.

## Estado
Estado actual: primera pantalla de navegación Kodi y plantilla/guía Jellyfin añadidas. La pantalla y los manifiestos pasan validación XML automatizada; aún falta probar la skin dentro de Kodi, enlazar servicios autorizados y preparar el proceso de compilación. Todavía no existe un APK compilado.

## Dispositivos objetivo
- Android ARM64.
- Android TV y Fire TV compatibles.
- Windows para configuración y pruebas.

Kodi y los complementos de terceros mantienen sus propias licencias y condiciones.
