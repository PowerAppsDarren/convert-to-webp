# 📋 PRD — Convert to WebP

## Overview

| Field | Value |
|-------|-------|
| **Project** | convert-to-webp |
| **Client** | Mark Kloch |
| **Type** | Python CLI utility |
| **Status** | MVP Development |

## 🎯 Intent

See [INTENT.md](./INTENT.md) — **VITAL REFERENCE**

## Functional Requirements

### FR-1: Image Format Support

The app MUST convert the following formats to WebP:

| Input Format | Extensions |
|-------------|------------|
| JPEG | `.jpg`, `.jpeg` |
| PNG | `.png` |
| Bitmap | `.bmp` |
| SVG | `.svg` |

### FR-2: Directory Structure Preservation

- The app reads from `./import/` directory
- Converted `.webp` files are written to `./export/` directory
- After conversion, original files are moved to `./processed/` directory
- Subfolder structures in `import/` MUST be replicated exactly in both `export/` and `processed/`

**Example:**

```
import/
├── hero.jpg
├── icons/
│   ├── logo.png
│   └── favicon.bmp
└── gallery/
    ├── photo1.jpg
    └── photo2.jpg

→ After running:

export/
├── hero.webp
├── icons/
│   ├── logo.webp
│   └── favicon.webp
└── gallery/
    ├── photo1.webp
    └── photo2.webp

processed/
├── hero.jpg
├── icons/
│   ├── logo.png
│   └── favicon.bmp
└── gallery/
    ├── photo1.jpg
    └── photo2.jpg

import/
(empty — all files moved to processed/)
```

### FR-3: File Naming

- Output files MUST use the same base filename as the input
- Only the extension changes to `.webp`
- Example: `photo-gallery-01.jpg` → `photo-gallery-01.webp`

### FR-4: Execution

- Single command to run: `python convert.py` (or similar)
- No configuration files or command-line arguments required for MVP
- Process all supported images found in `import/` recursively

## Non-Functional Requirements

### NFR-1: Quality

- WebP output should use sensible default quality (80-85% recommended)
- Lossless conversion for PNG images with transparency (preserve alpha channel)

### NFR-2: Error Handling

- Skip unsupported file types with a warning message
- Continue processing if one file fails
- Report summary at end (X converted, Y skipped, Z errors)

### NFR-3: Dependencies

- Python 3.8+
- Pillow (PIL) for raster image conversion
- CairoSVG or similar for SVG → WebP conversion

## Tech Stack

| Layer | Tool | Reason |
|-------|------|--------|
| Language | Python 3.x | Simple CLI utility, excellent image library ecosystem |
| Image Processing | Pillow (PIL) | Industry standard for raster image manipulation |
| SVG Processing | CairoSVG | Reliable SVG rendering to raster formats |
| Package Management | pip / requirements.txt | Standard Python packaging |

> **Note:** This project intentionally deviates from the global TypeScript-first tech stack (see `~/.claude/tech-stack.md`) because Python's image processing ecosystem (Pillow, CairoSVG) is significantly more mature and better suited for this specific utility. A TypeScript version would require Sharp + additional SVG tooling with more friction.

## Milestones

| # | Milestone | Description |
|---|-----------|-------------|
| 1 | Project Setup | Python project structure, dependencies, virtual env |
| 2 | Core Conversion | JPEG/PNG/BMP → WebP via Pillow |
| 3 | SVG Support | SVG → WebP via CairoSVG |
| 4 | Directory Handling | Recursive scanning, structure preservation |
| 5 | File Management | Move originals to `processed/` after conversion |
| 6 | Error Handling & Reporting | Skip bad files, summary output |
| 7 | Testing | End-to-end test with sample images |
