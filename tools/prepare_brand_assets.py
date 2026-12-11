#!/usr/bin/env python3
"""Render approved SVG brand artwork into Kodi Android launcher resources."""
from __future__ import annotations

import argparse
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-root", type=Path, required=True)
    parser.add_argument("--kodi-source", type=Path, required=True)
    args = parser.parse_args()

    project = args.project_root.resolve()
    kodi = args.kodi_source.resolve()
    brand = project / "assets" / "brand"
    icon_svg = brand / "universalfamilytv-icon.svg"
    banner_svg = brand / "universalfamilytv-banner.svg"
    for asset in (icon_svg, banner_svg):
        if not asset.is_file():
            raise SystemExit(f"Falta recurso de marca: {asset}")

    try:
        import cairosvg
    except ImportError as exc:
        raise SystemExit(
            "Falta CairoSVG. Instala con: python3 -m pip install cairosvg "
            "(en Ubuntu también se requiere libcairo2)."
        ) from exc

    drawable = kodi / "tools/android/packaging/xbmc/res/drawable"
    drawable.mkdir(parents=True, exist_ok=True)
    outputs = (
        (icon_svg, drawable / "ic_launcher.png", 512, 512),
        (banner_svg, drawable / "banner.png", 320, 180),
    )
    for source, target, width, height in outputs:
        cairosvg.svg2png(
            url=str(source), write_to=str(target),
            output_width=width, output_height=height
        )
        if not target.is_file() or target.stat().st_size < 1000:
            raise SystemExit(f"No se pudo generar el recurso Android: {target}")
        print(f"OK: {target.relative_to(kodi)} ({width}x{height})")


if __name__ == "__main__":
    main()
