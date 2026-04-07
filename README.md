# brand

MATESTAIN visual identity — logos, icons, color palettes, and design templates.

## What's here

```
brand/
├── assets/       # Exported PNGs and other raster files
├── icons/        # Standalone icon assets
├── identity/     # Core brand files (logo, color palette, typography)
└── templates/    # Reusable design templates (presentations, docs, etc.)
```

## Source format

All design assets are authored in **Inkscape** using **SVG** as the source format. SVG files are the single source of truth — do not edit exported files.

## Export conventions

| Target   | Format | DPI  | Tool                     |
| -------- | ------ | ---- | ------------------------ |
| Print    | PNG    | 300  | Inkscape CLI / export UI |
| Web      | PNG    | 96   | Inkscape CLI / export UI |
| Web      | SVG    | —    | Direct (optimized)       |

Export script example:
```bash
inkscape logo.svg --export-type=png --export-dpi=300 --export-filename=logo-print.png
inkscape logo.svg --export-type=png --export-dpi=96 --export-filename=logo-web.png
```

## Who it's for

Internal use and public brand reference. Assets here are the canonical versions used across all MATESTAIN products and communications.

---

_Maintained by Lucas Viera — lucas@matestain.com_
