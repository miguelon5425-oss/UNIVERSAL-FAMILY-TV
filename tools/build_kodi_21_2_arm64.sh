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
JOBS="${JOBS:-2}"

die() { printf 'ERROR: %s\n' "$*" >&2; exit 1; }

command -v git >/dev/null || die "Git no está instalado."
command -v make >/dev/null || die "Make no está instalado."
command -v java >/dev/null || die "Java/JDK no está instalado."
command -v cmake >/dev/null || die "CMake no está instalado o no está en PATH."

JAVA_MAJOR="$(java -version 2>&1 | sed -n '1s/.*version "\\([0-9]*\\).*/\\1/p')"
[[ "${JAVA_MAJOR:-0}" -ge 17 ]] || die "Se requiere JDK 17 o superior."

[[ -d "$SDK/platform-tools" ]] || die "No se encuentra Android SDK platform-tools en $SDK."
[[ -d "$SDK/platforms/android-34" ]] || die "Falta Android SDK Platform android-34."
[[ -d "$SDK/build-tools/33.0.1" ]] || die "Falta Android Build Tools 33.0.1."
[[ -d "$NDK" ]] || die "Falta Android NDK 21.4.7075529 en $NDK."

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

# Apply the product label and default-skin selection before CMake generates Android files.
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
  --prefix="$WORK_ROOT/xbmc-depends"
make "-j$JOBS"

cd "$SOURCE_DIR"
make -C tools/depends/target/cmakebuildsys BUILD_DIR="$BUILD_DIR"

# Stage the skin in the dependency share directory used by Kodi Android packaging.
DEPENDS_PATH="$(sed -n -e 's/^DEPENDS_PATH:PATH=//p' -e 's/^DEPENDS_PATH:STRING=//p' "$BUILD_DIR/CMakeCache.txt" | tail -n 1)"
if [[ -z "$DEPENDS_PATH" ]]; then
  DEPENDS_PATH="$BUILD_DIR/build"
fi
python3 "$PROJECT_ROOT/tools/apply_universal_family_tv.py" \
  --phase stage --kodi-source "$SOURCE_DIR" --depends-path "$DEPENDS_PATH"

make -C "$BUILD_DIR" "-j$JOBS"
make -C "$BUILD_DIR" apk

printf '\n== APK generados (verificar antes de instalar) ==\n'
find "$SOURCE_DIR" -type f -name '*.apk' -print
printf '\nIntegración de UNIVERSAL FAMILY TV aplicada.\n'
printf 'El icono Android aún conserva el recurso upstream de Kodi; falta incorporar el arte final de la marca.\n'
printf 'Verifica firma, paquete e instalación antes de distribuir.\n'
