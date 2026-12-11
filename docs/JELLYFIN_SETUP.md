# Conectar la biblioteca familiar Jellyfin

Esta guía configura una biblioteca propia. Se necesita un servidor Jellyfin administrado por la familia y acceso autorizado.

## 1. Preparar Jellyfin
1. Instala Jellyfin Server en el equipo o NAS que guardarà los medios familiares.
2. Crea bibliotecas separadas: Movies, Shows y Animation.
3. Crea una cuenta individual para cada miembro de la familia y asigna permisos.
4. Si se accederá desde fuera de casa, configura HTTPS y acceso remoto seguro en el servidor o en una VPN privada. No publiques el panel de administración directamente.

## 2. Conectar desde Kodi
1. Instala JellyCon desde el repositorio oficial de Kodi si está disponible para tu versión, o sigue la documentación oficial del proyecto Jellyfin.
2. Abre JellyCon y añade la dirección de tu servidor Jellyfin (por ejemplo, una URL local de tu propia red).
3. Inicia sesión con la cuenta creada para ese dispositivo.
4. Selecciona las bibliotecas Movies, Shows y Animation.
5. Comprueba reproducción, subtítulos y perfiles por separado.

## 3. Seguridad
- No subas URL privada, usuario, contraseña, token ni claves a GitHub.
- No pegues credenciales en archivos de configuración que se vayan a compartir.
- Usa una cuenta limitada para cada televisor.
- Mantén Jellyfin y sus clientes actualizados.

## Nota
El repositorio contiene solo una plantilla sin credenciales. La conexión real se completa dentro de Kodi/JellyCon en cada dispositivo.
