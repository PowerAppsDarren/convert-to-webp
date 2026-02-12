# 🎯 INTENT — Convert to WebP

## Purpose

A command-line Python utility that batch-converts images (JPEG, PNG, BMP, SVG) to WebP format while preserving directory structures. Designed for static website migration workflows where hundreds of images need format conversion with minimal manual effort.

## Problem Statement

Mark Kloch has static websites with hundreds of images in legacy formats (JPEG, BMP, PNG). Modern browsers support WebP, which offers 25-35% smaller file sizes with equivalent quality. Manually converting and reorganizing hundreds of images is time-prohibitive.

## Core Value Proposition

1. **Drop images in `import/`** — respecting any subfolder structure
2. **Run the app** — all images are converted to `.webp` format
3. **Pick up from `export/`** — same folder structure, ready for FTP upload
4. **Originals moved to `processed/`** — clean separation, nothing lost

After conversion, a simple global find-and-replace (`.jpg` → `.webp`) in the website's HTML/CSS makes everything work.

## Success Criteria

- Converts JPEG, PNG, BMP, and SVG to WebP
- Preserves folder hierarchy from `import/` → `export/` and `processed/`
- Uses identical filenames (only extension changes)
- Handles edge cases (duplicates, unsupported files, empty folders)
- Runs as a simple CLI command with no configuration needed

## Out of Scope (for MVP)

- GUI interface
- Quality/compression settings (use sensible defaults)
- Batch parallelism / performance optimization
- Cloud integration or API
