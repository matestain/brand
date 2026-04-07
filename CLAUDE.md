# CLAUDE.md — brand

AI context for the MATESTAIN `brand` repository. Read the org-level `.github/CLAUDE.md` first.

---

## Purpose

This repo is the single source of truth for MATESTAIN's visual identity. It contains logos, icons, color palettes, typography specs, and reusable templates.

## Design Tool

**Inkscape** is the only design tool used here. All source files are `.svg`. Do not introduce `.ai`, `.psd`, `.fig`, or any proprietary format.

## Source Format

- Source files: **SVG** (Inkscape-native)
- SVG files must be clean and optimized before committing (no Inkscape metadata bloat where avoidable)
- Never commit exported raster files as replacements for SVG sources — SVG is always the source

## Export Conventions

| Target | Format | DPI | Notes                         |
| ------ | ------ | --- | ----------------------------- |
| Print  | PNG    | 300 | High-res for physical use     |
| Web    | PNG    | 96  | Screen-ready raster           |
| Web    | SVG    | —   | Preferred for web when usable |

Exports live in `assets/`. Source SVGs live in `identity/` or `icons/`.

## Directory Structure

```
brand/
├── assets/       # Exported raster outputs (PNG, etc.)
├── icons/        # Standalone icon SVG sources and exports
├── identity/     # Core brand: logo SVG, color palette, typography
└── templates/    # Reusable design templates (slide decks, doc covers, etc.)
```

This structure already exists — do not restructure it.

## What Not to Do

- Do not edit exported PNGs directly — edit the SVG and re-export
- Do not commit Inkscape's `.~lock.*` backup files or swap files
- Do not introduce raster-only assets without a corresponding SVG source
- Do not use Figma or Illustrator — Inkscape only

## Commit Conventions

Follow org-level Conventional Commits. Scope examples:
```
fix(brand): correct logo padding in SVG
chore(brand): export all icons at 96dpi for web
feat(brand): add dark-mode logo variant
```

---

_Part of the MATESTAIN organization — see `.github/CLAUDE.md` for org-wide context._
