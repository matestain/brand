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

## Templates

`brand/templates/` contains reusable client-facing document templates:

```
templates/
├── proposal/   — NDA, Technical Offer, Commercial Quote, Service Agreement, POs
└── invoice/    — Invoice template
```

- **Source format:** Markdown (`.md`) with YAML frontmatter. Versioned in Git, diffable.
- **Export:** `brand/templates/proposal/src/_assets/export.py` — substitutes `{{PLACEHOLDER}}` variables and renders PDF via pandoc + weasyprint.
- **Cover:** `brand/templates/proposal/src/_assets/cover.svg` — Inkscape source for the branded cover page. The export script embeds the logo inline.
- **Filled documents live in client repos** under `docs/commercial/` — not in `brand/`.
- **Naming convention for filled docs:** `[DOCTYPE]-[CLIENTCODE]-[YEAR]-[NNN]-v[x.y].md`

See `brand/templates/proposal/README.md` for the full workflow and placeholder reference.

---

## What Not to Do

- Do not edit exported PNGs directly — edit the SVG and re-export
- Do not commit Inkscape's `.~lock.*` backup files or swap files
- Do not introduce raster-only assets without a corresponding SVG source
- Do not use Figma or Illustrator — Inkscape only
- Do not store filled client documents in `brand/` — they go in private client repos

## Commit Conventions

Follow org-level Conventional Commits. Scope examples:
```
fix(brand): correct logo padding in SVG
chore(brand): export all icons at 96dpi for web
feat(brand): add dark-mode logo variant
```

---

_Part of the MATESTAIN organization — see `.github/CLAUDE.md` for org-wide context._
