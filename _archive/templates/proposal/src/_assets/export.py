#!/usr/bin/env python3
"""
MATESTAIN Document Export Tool — v2

Single source of truth workflow:
  1. Fill project.yaml once per project (client + commercial data).
  2. Run this script with the template you want — it fills, names, and saves automatically.

Usage:
    python export.py --template ../01-nda.md --project <path>/project.yaml
    python export.py --template ../03-cq-simple.md --project <path>/project.yaml \\
                     --var TOTAL_AMOUNT=15000 --var ADVANCE_AMOUNT=7500
    python export.py --template ../01-nda.md --project <path>/project.yaml --pdf
    python export.py --template ../01-nda.md --project <path>/project.yaml --dry-run

Dependencies:
    pip install playwright mistune pyyaml
    python -m playwright install chromium
"""

import argparse
import re
import sys
from datetime import date
from pathlib import Path

import mistune
import yaml

LOGO_REL_PATH = Path("brand/identity/logo/export/svg/Horizontal_v1.svg")

# YAML key → updates this ref key in project.yaml after generation
DOC_SHORT_TO_REF_KEY = {
    "NDA": "NDA_REF",
    "TO":  "TO_REF",
    "CQ":  "CQ_REF",
    "SA":  "SA_REF",
    "POI": "POI_REF",
    "POO": "POO_REF",
    "INV": "INV_REF",
    "BOM": "BOM_REF",
}


# ---------------------------------------------------------------------------
# Path discovery
# ---------------------------------------------------------------------------

def find_matestain_root(start: Path) -> Path | None:
    """Walk up looking for the MATESTAIN org root (has .github/CLAUDE.md)."""
    current = start.resolve()
    for _ in range(12):
        if (current / ".github" / "CLAUDE.md").exists():
            return current
        parent = current.parent
        if parent == current:
            break
        current = parent
    return None


def find_matestain_yaml(cli_path: str | None, start: Path) -> Path | None:
    if cli_path:
        p = Path(cli_path)
        if p.exists():
            return p
        print(f"Warning: --matestain path not found: {cli_path}", file=sys.stderr)
        return None

    root = find_matestain_root(start)
    if root:
        candidate = root / "company" / "config" / "matestain.yaml"
        if candidate.exists():
            return candidate

    return None


def load_logo_svg(start: Path) -> str:
    root = find_matestain_root(start)
    logo_path = (root / LOGO_REL_PATH) if root else None
    if logo_path and logo_path.exists():
        content = logo_path.read_text(encoding="utf-8")
        content = re.sub(r'<\?xml[^>]+\?>', '', content).strip()
        return content
    return '<p style="font-family:Arial;font-size:20px;font-weight:bold;color:#2f4a21;">MATESTAIN</p>'


# ---------------------------------------------------------------------------
# Variable loading and merging
# ---------------------------------------------------------------------------

def load_yaml_flat(path: Path) -> dict[str, str]:
    """Load a YAML file and return all keys as strings. Handles nested dicts."""
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    result: dict[str, str] = {}
    for k, v in raw.items():
        if isinstance(v, list):
            for i, item in enumerate(v, start=1):
                result[f"{k}_{i}"] = str(item) if item is not None else ""
        elif not isinstance(v, dict):
            result[str(k)] = str(v) if v is not None else ""
        # nested dicts are ignored — project.yaml is intentionally flat
    return result


def parse_cli_vars(var_list: list[str]) -> dict[str, str]:
    out: dict[str, str] = {}
    for item in var_list:
        if "=" not in item:
            print(f"Warning: skipping --var '{item}' (expected KEY=VALUE)", file=sys.stderr)
            continue
        key, _, value = item.partition("=")
        out[key.strip()] = value.strip()
    return out


def build_variables(
    project_yaml: Path,
    matestain_yaml: Path | None,
    cli_overrides: dict[str, str],
) -> dict[str, str]:
    vars: dict[str, str] = {}

    # Layer 1: MATESTAIN entity config
    if matestain_yaml:
        vars.update(load_yaml_flat(matestain_yaml))

    # Layer 2: project/client data
    vars.update(load_yaml_flat(project_yaml))

    # Layer 3: auto-computed values — fill only if missing OR empty string
    today = date.today()
    if not vars.get("DOC_DATE"): vars["DOC_DATE"] = str(today)
    if not vars.get("YEAR"):     vars["YEAR"]     = str(today.year)
    if not vars.get("REVISION"): vars["REVISION"] = "1.0"
    if not vars.get("CURRENCY"): vars["CURRENCY"] = "USD"

    # Layer 4: CLI overrides (highest priority)
    vars.update(cli_overrides)

    return vars


# ---------------------------------------------------------------------------
# Template parsing
# ---------------------------------------------------------------------------

def parse_frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 4)
    if end == -1:
        return {}, text
    meta = yaml.safe_load(text[4:end]) or {}
    body = text[end + 4:].lstrip("\n")
    return meta, body


def substitute(text: str, variables: dict[str, str]) -> str:
    for key, value in variables.items():
        text = text.replace(f"{{{{{key}}}}}", value)
    return text


# ---------------------------------------------------------------------------
# Document numbering and output path
# ---------------------------------------------------------------------------

def next_seq(commercial_dir: Path, doc_short: str, client_code: str, year: str) -> str:
    """Find the next sequential number for this doc type / client / year."""
    pattern = f"{doc_short}-{client_code}-{year}-"
    existing_nums: list[int] = []
    for p in commercial_dir.iterdir():
        if p.suffix == ".md" and p.name.startswith(pattern):
            parts = p.stem.split("-")
            if len(parts) >= 4 and parts[3].isdigit():
                existing_nums.append(int(parts[3]))
    return f"{max(existing_nums) + 1:03d}" if existing_nums else "001"


def resolve_doc_number(
    meta: dict,
    variables: dict[str, str],
    commercial_dir: Path,
    seq_override: str | None,
) -> str:
    doc_short   = meta.get("doc_short", variables.get("DOC_SHORT", "DOC"))
    client_code = variables.get("CLIENT_CODE", "XX")
    year        = variables.get("YEAR", str(date.today().year))
    seq         = seq_override or next_seq(commercial_dir, doc_short, client_code, year)
    return f"{doc_short}-{client_code}-{year}-{seq}"


def resolve_output_path(doc_number: str, revision: str, commercial_dir: Path) -> Path:
    return commercial_dir / f"{doc_number}-v{revision}.md"


# ---------------------------------------------------------------------------
# HTML / PDF generation
# ---------------------------------------------------------------------------

CSS_PATH = Path(__file__).parent / "styles.css"


def build_cover_html(meta: dict, variables: dict[str, str], logo_svg: str) -> str:
    doc_type    = meta.get("doc_type", variables.get("DOC_TYPE", "Document"))
    doc_number  = variables.get("DOC_NUMBER", "—")
    doc_date    = variables.get("DOC_DATE", "—")
    revision    = variables.get("REVISION", "1.0")
    client      = variables.get("CLIENT_NAME", "—")
    project     = variables.get("PROJECT_NAME", "—")
    conf        = meta.get("confidentiality", "CONFIDENTIAL")

    return f"""
<div class="cover-page">
  <div class="cover-top-bar"></div>
  <div class="cover-logo">{logo_svg}</div>
  <div class="cover-separator"></div>
  <div class="cover-body">
    <div class="cover-doc-type">{doc_type}</div>
    <div class="cover-project">{project}</div>
    <div class="cover-client">{client}</div>
  </div>
  <div class="cover-footer">
    <table class="cover-meta">
      <tr>
        <td class="meta-label">Document</td><td class="meta-value">{doc_number}</td>
        <td class="meta-label">Date</td><td class="meta-value">{doc_date}</td>
        <td class="meta-label">Revision</td><td class="meta-value">{revision}</td>
      </tr>
    </table>
    <div class="cover-confidentiality">{conf}</div>
  </div>
  <div class="cover-bottom-bar"></div>
</div>"""


def render_pdf(cover_html: str, body_html: str, output_pdf: Path, base_url: str) -> None:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Error: playwright not installed. Run: pip install playwright && python -m playwright install chromium", file=sys.stderr)
        sys.exit(1)

    css = CSS_PATH.read_text(encoding="utf-8") if CSS_PATH.exists() else ""
    full_html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<style>{css}</style></head>
<body>
{cover_html}
<div class="page-break"></div>
{body_html}
</body></html>"""

    output_pdf.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.set_content(full_html, wait_until="networkidle")
        page.pdf(
            path=str(output_pdf),
            format="A4",
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
            print_background=True,
        )
        browser.close()
    print(f"  PDF -> {output_pdf}")


# ---------------------------------------------------------------------------
# project.yaml ref update
# ---------------------------------------------------------------------------

def update_project_refs(project_yaml: Path, doc_short: str, doc_number: str, revision: str) -> None:
    ref_key = DOC_SHORT_TO_REF_KEY.get(doc_short)
    if not ref_key:
        return

    raw = project_yaml.read_text(encoding="utf-8")
    ref_value = f"{doc_number}-v{revision}"
    pattern = rf'^({re.escape(ref_key)}\s*:\s*).*$'
    replacement = rf'\g<1>"{ref_value}"'

    if re.search(pattern, raw, re.MULTILINE):
        updated = re.sub(pattern, replacement, raw, flags=re.MULTILINE)
    else:
        updated = raw.rstrip("\n") + f'\n{ref_key}: "{ref_value}"\n'

    project_yaml.write_text(updated, encoding="utf-8")
    print(f"  Updated {ref_key} in project.yaml -> {ref_value}")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def build_filled_frontmatter(meta: dict, variables: dict[str, str]) -> str:
    """Produce a minimal YAML frontmatter block with resolved values for the output .md."""
    fields = {
        "doc_type":        meta.get("doc_type", ""),
        "doc_short":       meta.get("doc_short", ""),
        "doc_number":      variables.get("DOC_NUMBER", ""),
        "doc_date":        variables.get("DOC_DATE", ""),
        "revision":        variables.get("REVISION", "1.0"),
        "client_name":     variables.get("CLIENT_NAME", ""),
        "project_name":    variables.get("PROJECT_NAME", ""),
        "confidentiality": meta.get("confidentiality", "CONFIDENTIAL"),
    }
    lines = ["---"]
    for k, v in fields.items():
        lines.append(f'{k}: "{v}"')
    lines.append("---\n")
    return "\n".join(lines)


def render_md_to_pdf(md_path: Path, project_path: Path | None) -> None:
    """Convert an already-filled .md document to PDF using styles.css and the branded cover."""
    raw = md_path.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(raw)

    if not meta:
        print("Error: the .md file has no frontmatter — was it generated by export.py?", file=sys.stderr)
        print("Re-generate with --pdf to produce both .md and PDF in one step.", file=sys.stderr)
        sys.exit(1)

    # Rebuild minimal variables from frontmatter (enough for the cover page)
    variables = {
        "DOC_NUMBER":   meta.get("doc_number", ""),
        "DOC_DATE":     meta.get("doc_date", ""),
        "REVISION":     meta.get("revision", "1.0"),
        "CLIENT_NAME":  meta.get("client_name", ""),
        "PROJECT_NAME": meta.get("project_name", ""),
    }

    logo_svg  = load_logo_svg(project_path or md_path)
    cover     = build_cover_html(meta, variables, logo_svg)
    md_render = mistune.create_markdown(plugins=["table", "strikethrough"])
    body_html = md_render(body)
    pdf_path  = md_path.parent / "export" / md_path.with_suffix(".pdf").name
    render_pdf(cover, body_html, pdf_path, base_url=str(md_path.parent))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="MATESTAIN document export — fills template from project.yaml and saves to client repo",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate filled .md (and update project.yaml refs):
  export.py --template src/01-nda.md --project project.yaml

  # Generate filled .md AND export to PDF in one step:
  export.py --template src/01-nda.md --project project.yaml --pdf

  # Export an already-generated .md to PDF:
  export.py --render docs/commercial/NDA-TT-2026-001-v1.0.md

  # Preview without writing anything:
  export.py --template src/01-nda.md --project project.yaml --dry-run
        """,
    )
    # Two mutually exclusive modes: generate (--template) or render (--render)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--template", metavar="TEMPLATE", help="Template .md path — fill and save to client repo")
    mode.add_argument("--render",   metavar="FILLED_MD", help="Already-filled .md path — convert to PDF only")

    parser.add_argument("--project",   default=None, help="Path to project.yaml (required for --template; optional for --render)")
    parser.add_argument("--matestain", default=None, help="Path to matestain.yaml (auto-discovered if omitted)")
    parser.add_argument("--var",       action="append", default=[], metavar="KEY=VALUE",
                        help="Override a variable (--template mode only, can repeat)")
    parser.add_argument("--seq",       default=None,  help="Force sequence number, e.g. 003 (--template mode only)")
    parser.add_argument("--output",    default=None,  help="Force output .md path (bypasses auto-naming)")
    parser.add_argument("--pdf",       action="store_true", help="Also generate PDF (--template mode)")
    parser.add_argument("--dry-run",   action="store_true", help="Show what would be generated; write nothing")
    args = parser.parse_args()

    # ── RENDER MODE ──────────────────────────────────────────────────────────
    if args.render:
        md_path = Path(args.render)
        if not md_path.exists():
            print(f"Error: file not found: {md_path}", file=sys.stderr)
            sys.exit(1)
        project_path = Path(args.project) if args.project else None
        render_md_to_pdf(md_path, project_path)
        print("Done.")
        return

    # ── GENERATE MODE ────────────────────────────────────────────────────────
    if not args.project:
        print("Error: --project is required when using --template", file=sys.stderr)
        sys.exit(1)

    template_path = Path(args.template)
    project_path  = Path(args.project)

    if not template_path.exists():
        print(f"Error: template not found: {template_path}", file=sys.stderr)
        sys.exit(1)
    if not project_path.exists():
        print(f"Error: project.yaml not found: {project_path}", file=sys.stderr)
        sys.exit(1)

    commercial_dir = project_path.parent
    matestain_yaml = find_matestain_yaml(args.matestain, project_path)
    if not matestain_yaml:
        print("Warning: matestain.yaml not found — MATESTAIN_* fields will be empty. "
              "Expected at company/config/matestain.yaml.", file=sys.stderr)

    variables = build_variables(project_path, matestain_yaml, parse_cli_vars(args.var))

    raw = template_path.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(raw)

    doc_number = resolve_doc_number(meta, variables, commercial_dir, args.seq)
    revision   = variables.get("REVISION", "1.0")
    variables["DOC_NUMBER"] = doc_number

    output_md = Path(args.output) if args.output else resolve_output_path(doc_number, revision, commercial_dir)

    filled_body = substitute(body, variables)

    remaining = re.findall(r'\{\{([A-Z_0-9]+)\}\}', filled_body)
    if remaining:
        print(f"Warning: {len(sorted(set(remaining)))} placeholder(s) not filled: "
              f"{', '.join(sorted(set(remaining)))}", file=sys.stderr)

    if args.dry_run:
        print("=== DRY RUN — nothing written ===")
        print(f"  Template:  {template_path}")
        print(f"  Project:   {project_path}")
        print(f"  Output MD: {output_md}")
        if args.pdf:
            print(f"  Output PDF: {commercial_dir / 'export' / output_md.with_suffix('.pdf').name}")
        print(f"  Variables ({len(variables)}):")
        for k, v in sorted(variables.items()):
            print(f"    {k} = {v!r}" if v else f"    {k} = (empty)")
        return

    # Write filled .md — includes frontmatter so --render works later
    output_md.parent.mkdir(parents=True, exist_ok=True)
    frontmatter = build_filled_frontmatter(meta, variables)
    output_md.write_text(frontmatter + filled_body, encoding="utf-8")
    print(f"Generated: {output_md}")

    doc_short = meta.get("doc_short", "")
    if doc_short:
        update_project_refs(project_path, doc_short, doc_number, revision)

    if args.pdf:
        logo_svg  = load_logo_svg(project_path)
        cover     = build_cover_html(meta, variables, logo_svg)
        md_render = mistune.create_markdown(plugins=["table", "strikethrough"])
        body_html = md_render(filled_body)
        pdf_path  = commercial_dir / "export" / output_md.with_suffix(".pdf").name
        render_pdf(cover, body_html, pdf_path, base_url=str(template_path.parent))

    print("Done.")


if __name__ == "__main__":
    main()
