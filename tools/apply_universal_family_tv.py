#!/usr/bin/env python3
"""Prepare the pinned Kodi 21.2 source and stage the UNIVERSAL FAMILY TV skin."""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

EXPECTED_COMMIT = "d1a1d48c3cb3722d39264ffdd8132f755ffecd27"
SKIN_ID = "skin.universalfamilytv"
APP_LABEL = "UNIVERSAL FAMILY TV"
APP_INTERNAL_NAME = "UniversalFamilyTV"
APP_PACKAGE = "com.miguelon5425.universalfamilytv"


def fail(message: str) -> None:
    raise SystemExit(f"ERROR: {message}")


def verify_source(source: Path) -> None:
    if not (source / ".git").is_dir():
        fail(f"No parece un checkout Git de Kodi: {source}")
    try:
        commit = subprocess.check_output(
            ["git", "-C", str(source), "rev-parse", "HEAD"], text=True
        ).strip()
    except (OSError, subprocess.CalledProcessError) as exc:
        fail(f"No se pudo comprobar el commit de Kodi: {exc}")
    if commit != EXPECTED_COMMIT:
        fail(f"Se esperaba Kodi {EXPECTED_COMMIT}, pero se encontró {commit}")


def prepare_source(source: Path, project_root: Path | None = None) -> None:
    strings = source / "tools/android/packaging/xbmc/strings.xml.in"
    if not strings.is_file():
        fail(f"No existe la plantilla Android: {strings}")
    content = strings.read_text(encoding="utf-8")
    for key in ("app_name", "search_hint"):
        old = f'<string name="{key}">@APP_NAME@</string>'
        new = f'<string name="{key}">{APP_LABEL}</string>'
        if new in content:
            continue
        if old not in content:
            fail(f"No se encontró el marcador Android esperado: {key}")
        content = content.replace(old, new, 1)
    strings.write_text(content, encoding="utf-8")

    version_file = source / "version.txt"
    if not version_file.is_file():
        fail(f"No existe version.txt de Kodi: {version_file}")
    version = version_file.read_text(encoding="utf-8")
    package_line = re.compile(r"^APP_PACKAGE\\s+[^\\r\\n]+$", re.MULTILINE)
    version, package_changed = package_line.subn(
        f"APP_PACKAGE {APP_PACKAGE}", version, count=1
    )
    if package_changed != 1:
        fail("No se encontró APP_PACKAGE en version.txt de Kodi.")
    version_file.write_text(version, encoding="utf-8")

    settings = source / "system/settings/settings.xml"
    if not settings.is_file():
        fail(f"No existe la configuración de Kodi: {settings}")
    content = settings.read_text(encoding="utf-8")
    pattern = re.compile(
        r'(<setting\s+id="lookandfeel\.skin"[^>]*>[\s\S]*?<default>)'
        r"skin\.estuary(</default>)"
    )
    content, changed = pattern.subn(
        rf"\g<1>{SKIN_ID}\g<2>", content, count=1
    )
    if changed == 0 and f"<default>{SKIN_ID}</default>" not in content:
        fail("No se pudo establecer la skin personalizada como skin inicial.")
    settings.write_text(content, encoding="utf-8")
    ET.parse(settings)

    project_root = (project_root or Path(__file__).resolve().parent.parent).resolve()
    renderer = project_root / "tools/prepare_brand_assets.py"
    subprocess.check_call([
        "python3", str(renderer),
        "--project-root", str(project_root),
        "--kodi-source", str(source),
    ])
    print(f"OK: etiqueta Android = {APP_LABEL}")
    print(f"OK: skin predeterminada = {SKIN_ID}")
    print(f"OK: icono/banner de marca generados; package previsto = {APP_PACKAGE}")


def stage_skin(project_root: Path, depends_path: Path) -> None:
    source_skin = project_root / "skin"
    manifest = source_skin / "addon.xml"
    if not manifest.is_file():
        fail(f"No se encontró la skin del proyecto: {source_skin}")
    root = ET.parse(manifest).getroot()
    if root.get("id") != SKIN_ID:
        fail(f"El addon.xml debe tener id={SKIN_ID}")
    skin_extension = root.find("./extension[@point='xbmc.gui.skin']")
    if skin_extension is None:
        fail("La skin no declara la extensión xbmc.gui.skin")
    default_res = skin_extension.find("./res[@default='true']")
    if default_res is None:
        fail("La skin no declara una resolución predeterminada.")

    destination = depends_path / "share/kodi/addons" / SKIN_ID
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source_skin, destination, dirs_exist_ok=True)
    ET.parse(destination / "addon.xml")
    print(f"OK: skin integrada en {destination}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--kodi-source", required=True, type=Path)
    parser.add_argument("--phase", choices=("prepare", "stage"), required=True)
    parser.add_argument("--depends-path", type=Path)
    args = parser.parse_args()

    source = args.kodi_source.resolve()
    project_root = Path(__file__).resolve().parent.parent
    verify_source(source)

    if args.phase == "prepare":
        prepare_source(source, project_root)
    else:
        if args.depends_path is None:
            fail("--depends-path es obligatorio para --phase stage")
        stage_skin(project_root, args.depends_path.resolve())


if __name__ == "__main__":
    main()
