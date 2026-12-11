# Compilar Kodi 21.2 Omega para Android ARM64

Este documento fija una base reproducible para preparar la APK Android. La compilación se realiza desde el código fuente oficial de Kodi; no se renombra una APK descargada ni se presenta la skin ZIP como si fuera una aplicación.

## Fuente fijada

- Proyecto upstream: https://github.com/xbmc/xbmc
- Etiqueta: `21.2-Omega`
- Commit fijado: `d1a1d48c3cb3722d39264ffdd8132f755ffecd27`
- Arquitectura inicial: `aarch64` / Android ARM64
- NDK indicado por la guía de esa etiqueta: `21.4.7075529`
- SDK Platform: `android-34`
- Android Build Tools: `33.0.1`
- Java: JDK 17 o superior (Gradle 8 requiere JDK 17+).

La guía `docs/README.Android.md` del propio tag 21.2-Omega es la referencia principal. No mezclar automáticamente dependencias de la rama master: sus requisitos NDK/SDK pueden haber cambiado.

## Máquina necesaria

Usa una máquina Linux x86_64 (Ubuntu recomendado) con espacio libre amplio, memoria suficiente y conexión estable. La compilación de Kodi descarga y compila numerosas dependencias nativas; no es una tarea adecuada para QPython ni para ejecutarse directamente en un teléfono Android modesto.

Instala las herramientas base:

```bash
sudo apt update
sudo apt install -y autoconf bison build-essential curl default-jdk flex gawk git gperf lib32stdc++6 lib32z1 lib32z1-dev libcurl4-openssl-dev unzip zip zlib1g-dev
java --version
```

Confirma que Java sea 17 o superior.

## Android SDK y NDK

Instala Android SDK Command-line Tools desde la página oficial de Android Developer y extrae el paquete en:

```text
$HOME/android-tools/android-sdk-linux
```

Luego ejecuta `sdkmanager` desde la carpeta `cmdline-tools/latest/bin` (la ubicación puede variar según cómo se extrajo):

```bash
SDK="$HOME/android-tools/android-sdk-linux"
"$SDK/cmdline-tools/latest/bin/sdkmanager" --sdk_root="$SDK" --licenses
"$SDK/cmdline-tools/latest/bin/sdkmanager" --sdk_root="$SDK" platform-tools
"$SDK/cmdline-tools/latest/bin/sdkmanager" --sdk_root="$SDK" "platforms;android-34"
"$SDK/cmdline-tools/latest/bin/sdkmanager" --sdk_root="$SDK" "build-tools;33.0.1"
"$SDK/cmdline-tools/latest/bin/sdkmanager" --sdk_root="$SDK" "ndk;21.4.7075529"
```

Si el archivo `sdkmanager` quedó en otra ruta, ajusta únicamente esa ruta. No cambies las versiones fijadas sin validar la guía del tag.

## Compilación ARM64

Desde una carpeta de trabajo con suficiente espacio:

```bash
git clone --filter=blob:none --branch 21.2-Omega https://github.com/xbmc/xbmc.git kodi-21.2
cd kodi-21.2
git checkout d1a1d48c3cb3722d39264ffdd8132f755ffecd27
```

Verifica que el checkout sea exacto:

```bash
git rev-parse HEAD
```

Debe mostrar:

```text
d1a1d48c3cb3722d39264ffdd8132f755ffecd27
```

Prepara el sistema de dependencias:

```bash
export SDK="$HOME/android-tools/android-sdk-linux"
export NDK="$SDK/ndk/21.4.7075529"
export ANDROID_HOME="$SDK"
export ANDROID_SDK_ROOT="$SDK"
cd tools/depends
./bootstrap
./configure --with-tarballs="$HOME/android-tools/xbmc-tarballs" --host=aarch64-linux-android --with-sdk-path="$SDK" --with-ndk-path="$NDK" --prefix="$HOME/android-tools/xbmc-depends"
make -j2
```

Se usa `-j2` como valor prudente inicial para evitar agotar la memoria. Si la máquina dispone de más RAM y CPU, puede aumentarse gradualmente. Espera el mensaje `Dependencies built successfully.`.

Configura y compila Kodi:

```bash
cd ../..
make -C tools/depends/target/cmakebuildsys
mkdir -p "$HOME/kodi-build-arm64"
make -C tools/depends/target/cmakebuildsys BUILD_DIR="$HOME/kodi-build-arm64"
cd "$HOME/kodi-build-arm64"
make -j2
make apk
```

Localiza el APK generado dentro del árbol de trabajo de Kodi y confirma su arquitectura y firma antes de instalarlo. La ruta exacta del artefacto la determina el target de empaquetado del checkout.

## Firma y seguridad

- La guía upstream proporciona una clave de depuración de ejemplo para pruebas.
- Para distribuir una versión propia se debe generar y custodiar una clave de firma privada.
- Nunca subir keystores, contraseñas, tokens ni archivos de firma al repositorio.
- No usar una clave de depuración compartida como clave de publicación.
- No publicar un APK hasta revisar su firma, arquitectura, instalación y arranque.

## Integración de UNIVERSAL FAMILY TV

La skin actual se entrega como complemento Kodi independiente en el ZIP `UNIVERSAL-FAMILY-TV-Skin`. La compilación upstream de Kodi no incorpora automáticamente ese ZIP dentro de la APK.

Por tanto, el primer APK compilado desde este procedimiento será una base Kodi 21.2 ARM64. Para llamarlo **UNIVERSAL FAMILY TV APK personalizada** todavía hay que integrar correctamente la skin en el paquete Android, aplicar nombre/icono/branding en el proyecto Android y validar que Kodi arranque con esa skin. No se debe cambiar el identificador de paquete ni forzar una actualización sobre Kodi oficial sin una decisión explícita: puede afectar la instalación paralela y los datos de usuario.

## Compatibilidad por dispositivo

- Android ARM64: objetivo de esta primera compilación.
- Android TV y Fire TV: probar instalación, mando, reproducción autorizada, audio y suspensión en cada dispositivo; la compatibilidad no se presume solo por compilar ARM64.
- Windows: no usa APK. Se instala Kodi para Windows y luego el mismo ZIP de la skin; el instalador Windows requiere su propio proceso de compilación.

## Criterios para declarar una APK lista

- [ ] Checkout coincide con el commit fijado.
- [ ] Dependencias terminan correctamente.
- [ ] El target `apk` genera un archivo real.
- [ ] APK corresponde a ARM64.
- [ ] Firma APK verificada.
- [ ] Instalación limpia y actualización probadas.
- [ ] Kodi inicia sin cierres.
- [ ] Skin UNIVERSAL FAMILY TV integrada y seleccionada.
- [ ] Mando, atrás, escalado y navegación probados en Android TV y Fire TV.
- [ ] No se incluyen credenciales, listas privadas ni contenido protegido.

## Referencias oficiales

- Guía Android del tag 21.2-Omega: https://github.com/xbmc/xbmc/blob/21.2-Omega/docs/README.Android.md
- Código fuente/tag 21.2-Omega: https://github.com/xbmc/xbmc/tree/21.2-Omega
- Android SDK: https://developer.android.com/studio
- Kodi 21.2 Omega release: https://kodi.tv/article/kodi-21-2-omega-release/
