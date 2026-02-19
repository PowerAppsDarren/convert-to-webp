import os
from pathlib import Path
from io import BytesIO

from PIL import Image  # pip install pillow

# === CONFIGURATION ===
FOLDER = r"D:\WEBP\shrink"   # <-- change this
MAX_SIZE_BYTES = 249 * 1024        # 249 KB
TARGET_WIDTH = None                # e.g. 1600, or None to keep original width
MIN_QUALITY = 40
MAX_QUALITY = 95

WEBP_EXTS = {".webp", ".WEBP"}


def get_file_size(path: Path) -> int:
    return path.stat().st_size


def compress_webp(path: Path):
    size = get_file_size(path)
    if size <= MAX_SIZE_BYTES:
        print(f"SKIP (<= {MAX_SIZE_BYTES} bytes): {path.name} ({size/1024:.1f} KB)")
        return

    print(f"Processing: {path.name} ({size/1024:.1f} KB)")

    with Image.open(path) as im:
        im.load()

        # Optional resize by width, keeping aspect ratio
        if TARGET_WIDTH is not None:
            w, h = im.size
            if w > TARGET_WIDTH:
                new_h = int(h * TARGET_WIDTH / w)
                im = im.resize((TARGET_WIDTH, new_h), Image.Resampling.LANCZOS)

        # Binary search quality to get under size limit
        low, high = MIN_QUALITY, MAX_QUALITY
        best_bytes = None
        best_data = None

        while low <= high:
            q = (low + high) // 2
            buf = BytesIO()
            # method=6 is relatively slow but good compression; adjust if needed
            im.save(buf, format="WEBP", quality=q, method=6)
            data = buf.getvalue()
            sz = len(data)

            if sz <= MAX_SIZE_BYTES:
                best_bytes = sz
                best_data = data
                # try higher quality that still stays under the limit
                low = q + 1
            else:
                high = q - 1

        if best_data is None:
            print(f"  Could not reach target size even at quality {MIN_QUALITY}. Keeping original.")
            return

        with open(path, "wb") as f:
            f.write(best_data)

        print(f"  Saved {path.name}: {best_bytes/1024:.1f} KB (best quality found)")


def main():
    folder = Path(FOLDER)
    if not folder.is_dir():
        print(f"Folder not found: {folder}")
        return

    for p in folder.iterdir():
        if p.is_file() and p.suffix in WEBP_EXTS:
            compress_webp(p)


if __name__ == "__main__":
    main()
