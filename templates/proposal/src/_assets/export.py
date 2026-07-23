#!/usr/bin/env python3
"""
MATESTAIN Document Export Tool — v3

Single source of truth workflow:
  1. Fill project.yaml once per project (client + commercial data).
  2. Run this script with the template you want — it fills, names, and saves automatically.

Usage:
    python export.py --template ../01-nda.md --project <path>/project.yaml
    python export.py --template ../03-commercial-quote.md --project <path>/project.yaml \\
                     --var TOTAL_AMOUNT=15000 --var ADVANCE_AMOUNT=7500
    python export.py --template ../01-nda.md --project <path>/project.yaml --md-only
    python export.py --template ../01-nda.md --project <path>/project.yaml --dry-run
    python export.py --all --project <path>/project.yaml --output ./output/
    python export.py --render docs/commercial/NDA-TT-2026-001-v1.0.md

Dependencies:
    pip install playwright mistune pyyaml jinja2 python-dateutil
    python -m playwright install chromium
"""

import argparse
import re
import sys
from datetime import date, timedelta
from pathlib import Path

import mistune
import yaml
import html
from dateutil import parser as dateutil_parser
from jinja2 import BaseLoader, Environment, Undefined

LOGO_REL_PATH = Path("brand/identity/logo/export/svg/FullH_v1.svg")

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

DOC_PREFIX_TO_SHORT = {
    "01": "NDA", "02": "TO",  "03": "CQ",  "04": "INV",
    "05": "SA",  "06": "POI", "07": "POO", "08": "ADD",
}

REQUIRED_FIELDS = [
    "CLIENT_NAME", "PROJECT_NAME", "SERVICE_PACKAGE",
    "CURRENCY", "TOTAL_AMOUNT", "ADVANCE_AMOUNT",
]

OBLIGATIONS_COUNT = {
    "Full Control": 7, "Software & Field": 6, "Field Services": 5,
    "Technical Services": 3, "Remote Support": 3, "Field Support": 3,
}

BATCH_ORDER = [
    "01-nda.md", "02-technical-offer.md", "03-commercial-quote.md",
    "05-service-agreement.md", "06-po-inbound.md",
]


# ---------------------------------------------------------------------------
# Jinja2 rendering
# ---------------------------------------------------------------------------

class NotSetUndefined(Undefined):
    def __str__(self):  return f"[{self._undefined_name} — NOT SET]"
    def __bool__(self): return False
    def __iter__(self): return iter([])


def render_template(text: str, context: dict) -> str:
    env = Environment(
        loader=BaseLoader(),
        undefined=NotSetUndefined,
        keep_trailing_newline=True,
        trim_blocks=True,
        lstrip_blocks=True,
    )
    return env.from_string(text).render(**context, vars=context)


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
    return '<div class="cover-logo-fallback">MATESTAIN</div>'


# ---------------------------------------------------------------------------
# Variable loading and merging
# ---------------------------------------------------------------------------

def load_yaml_flat(path: Path) -> dict:
    """Load a YAML file. Scalars become strings; lists are preserved for Jinja2 iteration.
    Lists of plain scalars also get flattened as KEY_1/KEY_2 for backward compat."""
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    result: dict = {}
    for k, v in raw.items():
        if isinstance(v, list):
            result[str(k)] = v  # keep as list so Jinja2 can iterate
            for i, item in enumerate(v, start=1):
                if not isinstance(item, dict):
                    result[f"{k}_{i}"] = str(item) if item is not None else ""
        elif isinstance(v, bool):
            result[str(k)] = v  # keep as bool — str("False") is truthy in Jinja2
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
) -> dict:
    context: dict[str, str] = {}

    # Layer 1: MATESTAIN entity config
    if matestain_yaml:
        context.update(load_yaml_flat(matestain_yaml))

    # Layer 2: project/client data
    context.update(load_yaml_flat(project_yaml))

    # Layer 3: auto-computed values — fill only if missing OR empty string
    today = date.today()
    if not context.get("DOC_DATE"): context["DOC_DATE"] = str(today)
    if not context.get("YEAR"):     context["YEAR"]     = str(today.year)
    if not context.get("REVISION"): context["REVISION"] = "1.0"
    if not context.get("CURRENCY"): context["CURRENCY"] = "USD"

    # Layer 4: CLI overrides (highest priority)
    context.update(cli_overrides)

    return context


def compute_derived_variables(context: dict) -> dict:
    """Compute derived variables that depend on the merged context."""
    today = date.today()

    if not context.get("YEAR"):
        context["YEAR"] = str(today.year)

    if not context.get("DUE_DATE"):
        doc_date_str = context.get("DOC_DATE") or str(today)
        payment_days = context.get("PAYMENT_TERMS_DAYS", "15")
        try:
            doc_date = dateutil_parser.parse(doc_date_str).date()
            context["DUE_DATE"] = str(doc_date + timedelta(days=int(payment_days)))
        except (ValueError, TypeError):
            pass

    context["CLIENT_OBLIGATIONS_LAST"] = str(
        OBLIGATIONS_COUNT.get(context.get("SERVICE_PACKAGE", ""), 3)
    )

    _symbols = {"USD": "$", "EUR": "€", "GBP": "£"}
    context["CURRENCY_SYMBOL"] = _symbols.get(context.get("CURRENCY", "USD"), context.get("CURRENCY", ""))

    return context


def validate_required_fields(context: dict) -> None:
    for field in REQUIRED_FIELDS:
        if not context.get(field):
            print(f"Warning: required field '{field}' is empty", file=sys.stderr)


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


# ---------------------------------------------------------------------------
# Document numbering and output path
# ---------------------------------------------------------------------------

def next_seq(commercial_dir: Path, doc_short: str, client_code: str, year: str) -> str:
    """Find the next sequential number for this doc type / client / year."""
    if not commercial_dir.exists():
        return "001"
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
    template_path: Path | None = None,
) -> tuple[str, str]:
    doc_short = meta.get("doc_short") or variables.get("DOC_SHORT", "")
    if not doc_short and template_path:
        prefix = Path(template_path).stem.split("-")[0]
        doc_short = DOC_PREFIX_TO_SHORT.get(prefix, "DOC")
    if not doc_short:
        doc_short = "DOC"
    client_code = variables.get("CLIENT_CODE", "XX")
    year        = variables.get("YEAR", str(date.today().year))
    seq         = seq_override or next_seq(commercial_dir, doc_short, client_code, year)
    return f"{doc_short}-{client_code}-{year}-{seq}", doc_short


def resolve_output_path(doc_number: str, revision: str, output_dir: Path) -> Path:
    return output_dir / f"{doc_number}-v{revision}.md"


# ---------------------------------------------------------------------------
# HTML / PDF generation
# ---------------------------------------------------------------------------

def get_css_path(cli_css: str | None) -> Path:
    if cli_css:
        return Path(cli_css)
    return Path(__file__).parent / "styles.css"


def build_cover_html(meta: dict, variables: dict[str, str], logo_svg: str) -> str:
    doc_type   = meta.get("doc_type", variables.get("DOC_TYPE", "Document"))
    doc_number = variables.get("DOC_NUMBER", "—")
    doc_date   = variables.get("DOC_DATE", "—")
    revision   = variables.get("REVISION", "1.0")
    client     = variables.get("CLIENT_NAME", "—")
    project    = variables.get("PROJECT_NAME", "—")
    conf       = meta.get("confidentiality", "CONFIDENTIAL")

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


_SLOGAN = "Modernizing Automation Through Engineering — Software Trusted Across Industries & Nations"


def _build_footer_html(doc_number: str, font_uri: str) -> str:
    return (
        f'<style>@font-face{{font-family:"DM Mono";src:url("{font_uri}") format("truetype");'
        'font-weight:400;font-style:normal;}</style>'
        '<div style="width:100%;padding:0 15mm;box-sizing:border-box;display:flex;'
        'align-items:center;font-family:\'DM Mono\',monospace;font-size:8px;color:#aaa;">'
        f'<span style="flex:0 0 auto;white-space:nowrap;">{doc_number}</span>'
        f'<span style="flex:1;text-align:center;white-space:nowrap;">{_SLOGAN}</span>'
        '<span style="flex:0 0 auto;white-space:nowrap;"><span class="pageNumber"></span>'
        ' / <span class="totalPages"></span></span>'
        '</div>'
    )


def render_pdf(cover_html: str, body_html: str, output_pdf: Path, css_path: Path, doc_number: str = "") -> None:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Error: playwright not installed. Run: pip install playwright && python -m playwright install chromium", file=sys.stderr)
        sys.exit(1)

    css = css_path.read_text(encoding="utf-8") if css_path.exists() else ""
    css_dir = css_path.parent.resolve()
    css = re.sub(
        r"url\(['\"]?(?!https?://|data:|file://)([^'\")\s]+)['\"]?\)",
        lambda m: f"url('{(css_dir / m.group(1)).as_uri()}')",
        css,
    )
    full_html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<style>{css}</style></head>
<body>
{cover_html}
<div class="page-break"></div>
{body_html}
</body></html>"""

    font_uri   = (css_dir / "../../../../identity/typography/DM_Mono/DMMono-Regular.ttf").resolve().as_uri()
    footer_html = _build_footer_html(doc_number, font_uri) if doc_number else ""

    output_pdf.parent.mkdir(parents=True, exist_ok=True)
    cover_tmp = output_pdf.with_suffix(".cover_tmp.pdf")
    body_tmp  = output_pdf.with_suffix(".body_tmp.pdf")
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            pg = browser.new_page()
            pg.set_content(full_html, wait_until="networkidle")
            pg.pdf(
                path=str(cover_tmp),
                format="A4",
                margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
                print_background=True,
                page_ranges="1",
            )
            pg.pdf(
                path=str(body_tmp),
                format="A4",
                margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
                print_background=True,
                page_ranges="2-",
                display_header_footer=bool(footer_html),
                header_template="<span></span>",
                footer_template=footer_html or "<span></span>",
            )
            browser.close()
        from pypdf import PdfWriter, PdfReader
        writer = PdfWriter()
        for tmp in (cover_tmp, body_tmp):
            if tmp.exists():
                for pdf_page in PdfReader(str(tmp)).pages:
                    writer.add_page(pdf_page)
        with open(str(output_pdf), "wb") as f:
            writer.write(f)
    finally:
        cover_tmp.unlink(missing_ok=True)
        body_tmp.unlink(missing_ok=True)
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
# Document generation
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


def generate_document(
    template_path: Path,
    project_path: Path,
    matestain_yaml: Path | None,
    cli_overrides: dict[str, str],
    output_dir: Path,
    css_path: Path,
    update_refs: bool,
    md_only: bool,
    seq_override: str | None = None,
    dry_run: bool = False,
) -> str:
    """Fill and save a single document. Returns the generated doc_number."""
    variables = build_variables(project_path, matestain_yaml, cli_overrides)
    compute_derived_variables(variables)
    validate_required_fields(variables)

    raw = template_path.read_text(encoding="utf-8")

    # Extract static doc_short from raw frontmatter before Jinja2 render.
    # doc_short is always a plain string; doc_type may contain Jinja2 conditionals.
    raw_meta, _ = parse_frontmatter(raw)

    doc_number, doc_short = resolve_doc_number(
        raw_meta, variables, output_dir, seq_override, template_path
    )
    revision = variables.get("REVISION", "1.0")
    variables["DOC_NUMBER"] = doc_number

    # Full Jinja2 render — processes frontmatter + body in one pass
    rendered = render_template(raw, variables)

    # Parse clean frontmatter from rendered output (Jinja2 conditionals now resolved)
    meta, body = parse_frontmatter(rendered)
    if meta.get("doc_short"):
        doc_short = meta["doc_short"]

    not_set = re.findall(r'\[([A-Z_0-9]+) — NOT SET\]', rendered)
    if not_set:
        print(
            f"Warning: {len(set(not_set))} variable(s) not set: "
            f"{', '.join(sorted(set(not_set)))}",
            file=sys.stderr,
        )

    output_md = resolve_output_path(doc_number, revision, output_dir)

    if dry_run:
        print("=== DRY RUN — nothing written ===")
        print(f"  Template:  {template_path}")
        print(f"  Project:   {project_path}")
        print(f"  Output MD: {output_md}")
        if not md_only:
            print(f"  Output PDF: {output_dir / 'export' / output_md.with_suffix('.pdf').name}")
        print(f"  Variables ({len(variables)}):")
        for k, v in sorted(variables.items()):
            print(f"    {k} = {v!r}" if v else f"    {k} = (empty)")
        return doc_number

    output_md.parent.mkdir(parents=True, exist_ok=True)
    frontmatter = build_filled_frontmatter(meta, variables)
    output_md.write_text(frontmatter + body, encoding="utf-8")
    print(f"Generated: {output_md}")

    if update_refs and doc_short:
        update_project_refs(project_path, doc_short, doc_number, revision)

    if not md_only:
        logo_svg  = load_logo_svg(project_path)
        cover     = build_cover_html(meta, variables, logo_svg)
        md_render = mistune.create_markdown(escape=False, plugins=["table", "strikethrough"])
        body_html = md_render(body)
        pdf_path  = output_dir / "export" / output_md.with_suffix(".pdf").name
        render_pdf(cover, body_html, pdf_path, css_path=css_path, doc_number=doc_number)

    return doc_number


# ---------------------------------------------------------------------------
# Render mode (--render): convert existing filled .md to PDF
# ---------------------------------------------------------------------------

def render_md_to_pdf(md_path: Path, project_path: Path | None, css_path: Path) -> None:
    """Convert an already-filled .md document to PDF using styles.css and the branded cover."""
    raw = md_path.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(raw)

    if not meta:
        print("Error: the .md file has no frontmatter — was it generated by export.py?", file=sys.stderr)
        print("Re-generate with export.py to produce both .md and PDF in one step.", file=sys.stderr)
        sys.exit(1)

    variables = {
        "DOC_NUMBER":   meta.get("doc_number", ""),
        "DOC_DATE":     meta.get("doc_date", ""),
        "REVISION":     meta.get("revision", "1.0"),
        "CLIENT_NAME":  meta.get("client_name", ""),
        "PROJECT_NAME": meta.get("project_name", ""),
    }

    logo_svg  = load_logo_svg(project_path or md_path)
    cover     = build_cover_html(meta, variables, logo_svg)
    md_render = mistune.create_markdown(escape=False, plugins=["table", "strikethrough"])
    body_html = md_render(body)
    pdf_path  = md_path.parent / "export" / md_path.with_suffix(".pdf").name
    render_pdf(cover, body_html, pdf_path, css_path=css_path, doc_number=variables["DOC_NUMBER"])


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(
        description="MATESTAIN document export — fills template from project.yaml and saves to client repo",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate filled .md and PDF:
  export.py --template src/01-nda.md --project project.yaml

  # Generate filled .md only (skip PDF):
  export.py --template src/01-nda.md --project project.yaml --md-only

  # Generate and update refs in project.yaml:
  export.py --template src/01-nda.md --project project.yaml --update-refs

  # Generate all documents in sequence:
  export.py --all --project project.yaml --output ./output/

  # Convert an already-generated .md to PDF:
  export.py --render docs/commercial/NDA-TT-2026-001-v1.0.md

  # Preview without writing anything:
  export.py --template src/01-nda.md --project project.yaml --dry-run
        """,
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--template", metavar="TEMPLATE", help="Template .md path — fill and save")
    mode.add_argument("--render",   metavar="FILLED_MD", help="Already-filled .md path — convert to PDF only")
    mode.add_argument("--all",      action="store_true",  help="Generate all documents in sequence")

    parser.add_argument("--project",     default=None, help="Path to project.yaml")
    parser.add_argument("--matestain",   default=None, help="Path to matestain.yaml (auto-discovered if omitted)")
    parser.add_argument("--css",         default=None, help="Path to CSS file (defaults to styles.css next to export.py)")
    parser.add_argument("--output",      default=None, help="Output directory (defaults to project.yaml's directory)")
    parser.add_argument("--var",         action="append", default=[], metavar="KEY=VALUE",
                        help="Override a variable (can repeat)")
    parser.add_argument("--seq",         default=None,  help="Force sequence number, e.g. 003 (--template mode only)")
    parser.add_argument("--update-refs", action="store_true",
                        help="Write generated document numbers back to project.yaml")
    parser.add_argument("--md-only",     action="store_true", help="Output .md only; skip PDF generation")
    parser.add_argument("--dry-run",     action="store_true", help="Show what would be generated; write nothing")
    args = parser.parse_args()

    css_path = get_css_path(args.css)

    # ── RENDER MODE ──────────────────────────────────────────────────────────
    if args.render:
        md_path = Path(args.render)
        if not md_path.exists():
            print(f"Error: file not found: {md_path}", file=sys.stderr)
            sys.exit(1)
        project_path = Path(args.project) if args.project else None
        render_md_to_pdf(md_path, project_path, css_path)
        print("Done.")
        return

    # ── GENERATE / BATCH MODE ────────────────────────────────────────────────
    if not args.project:
        print("Error: --project is required", file=sys.stderr)
        sys.exit(1)

    project_path = Path(args.project)
    if not project_path.exists():
        print(f"Error: project.yaml not found: {project_path}", file=sys.stderr)
        sys.exit(1)

    output_dir     = Path(args.output) if args.output else project_path.parent
    matestain_yaml = find_matestain_yaml(args.matestain, project_path)
    if not matestain_yaml:
        print("Warning: matestain.yaml not found — MATESTAIN_* fields will be empty. "
              "Expected at company/config/matestain.yaml.", file=sys.stderr)

    cli_overrides = parse_cli_vars(args.var)

    if args.all:
        template_dir = Path(__file__).parent.parent
        for template_name in BATCH_ORDER:
            tpl = template_dir / template_name
            if not tpl.exists():
                print(f"  Skipping {template_name} (not found)")
                continue
            print(f"\n--- {template_name} ---")
            # Re-load project.yaml each iteration to pick up refs from prior docs
            generate_document(
                template_path=tpl,
                project_path=project_path,
                matestain_yaml=matestain_yaml,
                cli_overrides=cli_overrides,
                output_dir=output_dir,
                css_path=css_path,
                update_refs=True,
                md_only=args.md_only,
                dry_run=args.dry_run,
            )
        print("\nDone.")
        return

    # ── SINGLE TEMPLATE MODE ─────────────────────────────────────────────────
    template_path = Path(args.template)
    if not template_path.exists():
        print(f"Error: template not found: {template_path}", file=sys.stderr)
        sys.exit(1)

    generate_document(
        template_path=template_path,
        project_path=project_path,
        matestain_yaml=matestain_yaml,
        cli_overrides=cli_overrides,
        output_dir=output_dir,
        css_path=css_path,
        update_refs=args.update_refs,
        md_only=args.md_only,
        seq_override=args.seq,
        dry_run=args.dry_run,
    )
    print("Done.")


if __name__ == "__main__":
    main()
