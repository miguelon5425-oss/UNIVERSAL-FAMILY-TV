#!/usr/bin/env bash
set -Eeuo pipefail

KODI_TAG="21.2-Omega"
KODI_COMMIT="d1a1d48c3cb3722d39264ffdd8132f755ffecd27"
WORK_ROOT="${BUILD_ROOT:-$HOME/kodi-build-work}"
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SOURCE_DIR="$WORK_ROOT/kodi-21.2"
BUILD_DIR="$WORK_ROOT/build-arm64"
SDK="${ANDROID_SDK_ROOT:-${ANDROID_HOME:-$HOME/android-tools/android-sdk-linux}}"
NDK="$SDK/ndk/21.4.7075529"
DEPENDS_PREFIX="$WORK_ROOT/xbmc-depends"
JOBS="${JOBS:-2}"

die() { printf 'ERROR: %s\n' "$*" >&2; exit 1; }

command -v git >/dev/null || die "Git no está instalado."
command -v make >/dev/null || die "Make no está instalado."
command -v java >/dev/null || die "Java/JDK no está instalado."
command -v cmake >/dev/null || die "CMake no está instalado o no está en PATH."
command -v python3 >/dev/null || die "Python 3 no está instalado."

JAVA_VERSION="$(java -XshowSettings:properties -version 2>&1 | awk -F "= " '/^[[:space:]]*java.specification.version = / {print $2; exit}')"
JAVA_MAJOR="${JAVA_VERSION%%.*}"
if [[ "$JAVA_MAJOR" == "1" ]]; then JAVA_MAJOR="${JAVA_VERSION#1.}"; JAVA_MAJOR="${JAVA_MAJOR%%.*}"; fi
[[ "$JAVA_MAJOR" =~ ^[0-9]+$ ]] && (( JAVA_MAJOR >= 17 )) || die "Se requiere JDK 17 o superior (detectado: ${JAVA_VERSION:-desconocido})."
[[ "${JAVA_MAJOR:-0}" -ge 17 ]] || die "Se requiere JDK 17 o superior."

[[ -d "$SDK/platform-tools" ]] || die "No se encuentra Android SDK platform-tools en $SDK."
[[ -d "$SDK/platforms/android-34" ]] || die "Falta Android SDK Platform android-34."
[[ -d "$SDK/build-tools/33.0.1" ]] || die "Falta Android Build Tools 33.0.1."
[[ -d "$NDK" ]] || die "Falta Android NDK 21.4.7075529 en $NDK."

python3 -c 'import cairosvg' 2>/dev/null || die "Instala CairoSVG y libcairo2 antes de compilar: python3 -m pip install cairosvg"

mkdir -p "$WORK_ROOT"
if [[ ! -d "$SOURCE_DIR/.git" ]]; then
  git clone --branch "$KODI_TAG" --depth 1 https://github.com/xbmc/xbmc.git "$SOURCE_DIR"
fi

cd "$SOURCE_DIR"
git fetch --depth 1 origin "$KODI_COMMIT"
git checkout --detach "$KODI_COMMIT"
ACTUAL_COMMIT="$(git rev-parse HEAD)"
[[ "$ACTUAL_COMMIT" == "$KODI_COMMIT" ]] || die "Checkout incorrecto: $ACTUAL_COMMIT"

export ANDROID_HOME="$SDK"
export ANDROID_SDK_ROOT="$SDK"
export PATH="$SDK/platform-tools:$PATH"

python3 "$PROJECT_ROOT/tools/apply_universal_family_tv.py" \
  --phase prepare --kodi-source "$SOURCE_DIR"

printf '\n== Kodi %s / ARM64 ==\n' "$KODI_TAG"
printf 'Commit: %s\nSDK: %s\nNDK: %s\nJobs: %s\n' "$ACTUAL_COMMIT" "$SDK" "$NDK" "$JOBS"

cd tools/depends
./bootstrap
./configure \
  --with-tarballs="$WORK_ROOT/xbmc-tarballs" \
  --host=aarch64-linux-android \
  --with-sdk-path="$SDK" \
  --with-ndk-path="$NDK" \
  --prefix="$DEPENDS_PREFIX"
make "-j$JOBS"

cd "$SOURCE_DIR"
make -C tools/depends/target/cmakebuildsys BUILD_DIR="$BUILD_DIR"

python3 "$PROJECT_ROOT/tools/apply_universal_family_tv.py" \
  --phase stage --kodi-source "$SOURCE_DIR" --depends-path "$DEPENDS_PREFIX"

make -C "$BUILD_DIR" "-j$JOBS"
make -C "$BUILD_DIR" apk

printf '\n== APK generados (verificar antes de instalar) ==\n'
find "$WORK_ROOT" -type f -name '*.apk' -print
printf '\nIntegración de UNIVERSAL FAMILY TV aplicada.\n'
printf 'Verifica firma, paquete, arquitectura e instalación antes de distribuir.\n'
