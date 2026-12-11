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
Estado actual: skin personalizada con pantallas principales y secundarias, plantilla/guía Jellyfin y flujo de empaquetado ZIP en GitHub Actions. El ZIP se publica como artefacto de la ejecución del flujo **Package UNIVERSAL FAMILY TV skin**. Consulta `docs/SKIN_INSTALL.md`. La validación automatizada no sustituye las pruebas reales dentro de Kodi; aún falta probar en Android TV, Fire TV y Windows, verificar los complementos y preparar la compilación de la APK. Todavía no existe un APK compilado.

## Dispositivos objetivo
- Android ARM64.
- Android TV y Fire TV compatibles.
- Windows para configuración y pruebas.

Kodi y los complementos de terceros mantienen sus propias licencias y condiciones.
