#!/usr/bin/env python3
"""Batch convert images from import/ to WebP in export/, move originals to processed/."""

import sys
import shutil
from pathlib import Path

from converter import convert_to_webp, SUPPORTED_EXTENSIONS


def main():
    # Resolve directories relative to script location
    base_dir = Path(__file__).resolve().parent
    import_dir = base_dir / "import"
    export_dir = base_dir / "export"
    processed_dir = base_dir / "processed"

    # Ensure directories exist
    for d in (import_dir, export_dir, processed_dir):
        d.mkdir(exist_ok=True)

    converted = 0
    skipped = 0
    errors = 0

    # Walk import/ recursively
    for src_path in sorted(import_dir.rglob("*")):
        if not src_path.is_file():
            continue

        # Check extension
        if src_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            print(f"  SKIP: {src_path.relative_to(import_dir)} (unsupported format)")
            skipped += 1
            continue

        # Compute relative path and output paths
        rel_path = src_path.relative_to(import_dir)
        webp_name = rel_path.with_suffix(".webp")
        dst_path = export_dir / webp_name
        move_path = processed_dir / rel_path

        # Ensure output subdirectories exist
        dst_path.parent.mkdir(parents=True, exist_ok=True)
        move_path.parent.mkdir(parents=True, exist_ok=True)

        # Convert
        try:
            convert_to_webp(src_path, dst_path)
            # Move original to processed/
            shutil.move(str(src_path), str(move_path))
            print(f"  OK: {rel_path} -> {webp_name}")
            converted += 1
        except Exception as e:
            print(f"  ERROR: {rel_path} - {e}")
            errors += 1

    # Summary
    print(f"\nDone! {converted} converted, {skipped} skipped, {errors} errors")


if __name__ == "__main__":
    main()
