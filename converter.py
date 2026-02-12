import os
import sys
from pathlib import Path
from io import BytesIO

# On Windows, Cairo DLLs from GTK3 runtime must be on PATH for cffi to find them
if sys.platform == "win32":
    _gtk_path = r"C:\Program Files\GTK3-Runtime Win64\bin"
    if os.path.isdir(_gtk_path) and _gtk_path not in os.environ.get("PATH", ""):
        os.environ["PATH"] = _gtk_path + os.pathsep + os.environ.get("PATH", "")
        os.add_dll_directory(_gtk_path)

from PIL import Image
import cairosvg

SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".svg"}


def convert_to_webp(input_path: Path, output_path: Path) -> bool:
    """Convert an image file to WebP format.

    Routes to the correct converter based on file extension.
    Returns True on success. Raises on failure.
    """
    ext = input_path.suffix.lower()
    if ext == ".svg":
        _convert_svg(input_path, output_path)
    else:
        _convert_raster(input_path, output_path)
    return True


def _convert_raster(input_path: Path, output_path: Path) -> None:
    """Convert JPEG/PNG/BMP to WebP using Pillow."""
    output_path.parent.mkdir(parents=True, exist_ok=True)

    img = Image.open(input_path)

    if img.mode in ("RGBA", "LA", "PA"):
        img = img.convert("RGBA")
    elif img.mode != "RGB":
        img = img.convert("RGB")

    img.save(str(output_path), "WEBP", quality=80)


def _convert_svg(input_path: Path, output_path: Path) -> None:
    """Convert SVG to WebP via CairoSVG + Pillow pipeline."""
    output_path.parent.mkdir(parents=True, exist_ok=True)

    png_data = cairosvg.svg2png(url=str(input_path))
    img = Image.open(BytesIO(png_data))

    if img.mode in ("RGBA", "LA", "PA"):
        img = img.convert("RGBA")
    elif img.mode != "RGB":
        img = img.convert("RGB")

    img.save(str(output_path), "WEBP", quality=80)
