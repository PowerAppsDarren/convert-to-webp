#!/usr/bin/env python3
"""End-to-end tests for the convert-to-webp tool."""

import subprocess
import sys
import shutil
from pathlib import Path
from PIL import Image


def setup_test_files(import_dir):
    """Create test image files in import/."""
    import_dir.mkdir(parents=True, exist_ok=True)

    # JPEG
    img = Image.new("RGB", (100, 100), "red")
    img.save(str(import_dir / "test_jpeg.jpg"), "JPEG")

    # PNG with alpha
    img = Image.new("RGBA", (100, 100), (0, 255, 0, 128))
    img.save(str(import_dir / "test_png.png"), "PNG")

    # BMP
    img = Image.new("RGB", (100, 100), "blue")
    img.save(str(import_dir / "test_bmp.bmp"), "BMP")

    # SVG
    svg_content = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100">'
        '<rect width="100" height="100" fill="purple"/>'
        "</svg>"
    )
    (import_dir / "test_svg.svg").write_text(svg_content, encoding="utf-8")

    # Nested directory with JPEG
    subdir = import_dir / "subdir"
    subdir.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (50, 50), "yellow")
    img.save(str(subdir / "nested.jpg"), "JPEG")

    # Unsupported file
    (import_dir / "readme.txt").write_text("hello", encoding="utf-8")


def clean_dir(directory, keep_special=False):
    """Remove contents of a directory, optionally preserving .gitkeep and README.md."""
    if not directory.exists():
        return
    for item in directory.iterdir():
        if keep_special and item.name in (".gitkeep", "README.md"):
            continue
        if item.is_dir():
            shutil.rmtree(item)
        else:
            item.unlink()


def run_tests():
    """Run all end-to-end tests."""
    base_dir = Path(__file__).resolve().parent
    import_dir = base_dir / "import"
    export_dir = base_dir / "export"
    processed_dir = base_dir / "processed"

    passed = 0
    failed = 0

    def check(condition, message):
        nonlocal passed, failed
        if condition:
            print(f"  PASS: {message}")
            passed += 1
        else:
            print(f"  FAIL: {message}")
            failed += 1

    try:
        # Clean dirs before test
        print("Setting up test environment...")
        for d in (import_dir, export_dir, processed_dir):
            clean_dir(d, keep_special=True)
            d.mkdir(exist_ok=True)

        # Generate test images
        setup_test_files(import_dir)

        # Verify test files were created
        print("\nChecking test file setup...")
        check((import_dir / "test_jpeg.jpg").exists(), "test_jpeg.jpg created")
        check((import_dir / "test_png.png").exists(), "test_png.png created")
        check((import_dir / "test_bmp.bmp").exists(), "test_bmp.bmp created")
        check((import_dir / "test_svg.svg").exists(), "test_svg.svg created")
        check((import_dir / "subdir" / "nested.jpg").exists(), "subdir/nested.jpg created")
        check((import_dir / "readme.txt").exists(), "readme.txt created")

        # Run convert.py via subprocess
        print("\nRunning convert.py...")
        result = subprocess.run(
            [sys.executable, str(base_dir / "convert.py")],
            capture_output=True,
            text=True,
            cwd=str(base_dir),
        )
        print(result.stdout)
        if result.stderr:
            print(f"STDERR: {result.stderr}")

        check(result.returncode == 0, "convert.py exited with code 0")

        # Check exported WebP files exist and are valid
        print("\nChecking exported WebP files...")
        for name, desc in [
            ("test_jpeg.webp", "JPEG -> WebP"),
            ("test_png.webp", "PNG -> WebP"),
            ("test_bmp.webp", "BMP -> WebP"),
            ("test_svg.webp", "SVG -> WebP"),
        ]:
            webp_path = export_dir / name
            check(webp_path.exists(), f"{name} exists ({desc})")
            if webp_path.exists():
                img = Image.open(str(webp_path))
                check(img.format == "WEBP", f"{name} is valid WebP")
                img.close()

        # Check nested file
        nested_webp = export_dir / "subdir" / "nested.webp"
        check(nested_webp.exists(), "subdir/nested.webp exists (nested dir preserved)")
        if nested_webp.exists():
            img = Image.open(str(nested_webp))
            check(img.format == "WEBP", "subdir/nested.webp is valid WebP")
            img.close()

        # Check originals moved to processed/
        print("\nChecking processed/ originals...")
        check((processed_dir / "test_jpeg.jpg").exists(), "test_jpeg.jpg moved to processed/")
        check((processed_dir / "test_png.png").exists(), "test_png.png moved to processed/")
        check((processed_dir / "test_bmp.bmp").exists(), "test_bmp.bmp moved to processed/")
        check((processed_dir / "test_svg.svg").exists(), "test_svg.svg moved to processed/")
        check(
            (processed_dir / "subdir" / "nested.jpg").exists(),
            "subdir/nested.jpg moved to processed/",
        )

        # Check unsupported file stayed in import/
        print("\nChecking unsupported files...")
        check(
            (import_dir / "readme.txt").exists(),
            "readme.txt still in import/ (unsupported not moved)",
        )

        # Check no image files remain in import/
        remaining_images = [
            f
            for f in import_dir.rglob("*")
            if f.is_file() and f.suffix.lower() in {".jpg", ".jpeg", ".png", ".bmp", ".svg", ".webp"}
        ]
        check(len(remaining_images) == 0, "No image files remain in import/")

    finally:
        # Cleanup test files only, preserve directories and special files
        print("\nCleaning up test files...")
        for d in (import_dir, export_dir, processed_dir):
            clean_dir(d, keep_special=True)

    print(f"\n{'='*40}")
    print(f"Results: {passed} passed, {failed} failed")
    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    run_tests()
