# Compilación Android ARM64

Base: Kodi 21.2 Omega, commit `d1a1d48c3cb3722d39264ffdd8132f755ffecd27`, Android SDK Platform 34, Build Tools 33.0.1, NDK 21.4.7075529 y JDK 17+.

La compilación debe ejecutarse en Linux x86_64 con memoria y espacio suficientes. No se compila de forma fiable desde QPython ni desde un teléfono Android modesto.

## Requisitos

En Ubuntu instala las herramientas de compilación indicadas por la guía oficial de Kodi 21.2 y añade Cairo para renderizar los gráficos:

```bash
sudo apt update
sudo apt install -y autoconf bison build-essential cmake curl default-jdk flex gawk git gperf libcairo2 lib32stdc++6 lib32z1 lib32z1-dev libcurl4-openssl-dev unzip zip zlib1g-dev
python3 -m pip install --user cairosvg
```

Instala Android SDK Platform 34, Build Tools 33.0.1 y NDK 21.4.7075529 con `sdkmanager`. Configura `ANDROID_SDK_ROOT` apuntando al SDK.

## Ejecutar

Clona este repositorio y ejecuta:

```bash
chmod +x tools/build_kodi_21_2_arm64.sh
tools/build_kodi_21_2_arm64.sh
```

El script verifica el commit upstream, cambia el nombre visible, establece el identificador independiente `com.miguelon5425.universalfamilytv` en `version.txt`, selecciona la skin, convierte los SVG de `assets/brand/` en `ic_launcher.png` y `banner.png` dentro del árbol Android de Kodi, integra la skin y ejecuta el target APK. El identificador es distinto de `org.xbmc.kodi`, por lo que la app no reemplaza Kodi oficial.

## Identidad visual aprobada

- `assets/brand/universalfamilytv-icon.svg`: icono cuadrado.
- `assets/brand/universalfamilytv-banner.svg`: banner panorámico 16:9.
- Los PNG Android se generan en tiempo de compilación; no se guardan como binarios derivados en el repositorio.

## Estado de la APK

El workflow de validación solo comprueba archivos y scripts; no compila Kodi. La APK solo estará lista después de completar el build en Linux y comprobar el archivo resultante, su package ID, arquitectura ARM64, firma e instalación en un dispositivo real. La clave de firma privada y sus contraseñas nunca deben subirse al repositorio.

## Compatibilidad

Android ARM64 es el primer objetivo. Android TV y Fire TV requieren pruebas de instalación, mando, reproducción autorizada, audio y suspensión. Windows requiere su propio proceso de instalación Kodi + skin; no utiliza APK.

## Referencias

- [Kodi 21.2 Android build guide](https://github.com/xbmc/xbmc/blob/21.2-Omega/docs/README.Android.md)
- [Kodi 21.2 source](https://github.com/xbmc/xbmc/tree/21.2-Omega)
- [Android SDK](https://developer.android.com/studio)


## Compilación mediante GitHub Actions

En el repositorio abre **Actions → Build UNIVERSAL FAMILY TV Android ARM64 APK → Run workflow**. Este flujo manual prepara JDK, SDK y NDK, ejecuta la compilación completa y, si se genera, publica el APK como artefacto temporal durante 7 días. La validación normal del repositorio no compila APK.
