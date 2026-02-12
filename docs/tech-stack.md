# 🛠️ Tech Stack — Convert to WebP

| Layer | Tool | Version | Purpose |
|-------|------|---------|---------|
| **Language** | Python | 3.8+ | CLI utility with excellent image processing libraries |
| **Image Processing** | Pillow (PIL) | Latest | JPEG, PNG, BMP → WebP conversion |
| **SVG Processing** | CairoSVG | Latest | SVG → PNG → WebP conversion pipeline |
| **Package Manager** | pip | Standard | `requirements.txt` based |

## Why Python (Not TypeScript)

This project deviates from the global TypeScript-first stack because:

1. **Pillow** is the gold standard for image processing — mature, fast, well-documented
2. **CairoSVG** handles SVG rendering reliably with no browser dependency
3. Python's image ecosystem has decades of battle-testing
4. This is a simple CLI utility, not a web application — no frontend/backend concerns

## Dependencies

```
Pillow>=10.0.0
CairoSVG>=2.7.0
```
