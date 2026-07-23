# MATESTAIN — Invoice Template

Reusable invoice template for milestone billing on Layer 1 Engineering Services projects.

---

## File

`src/08-invoice.md` — Markdown invoice template. Fill placeholders and export to PDF.

---

## When to Issue an Invoice

Per the Service Agreement (SA) and Commercial Quote (CQ), invoices are issued at each payment milestone:

- **Advance invoice** — upon contract signature (or PO receipt)
- **Milestone invoice** — upon the agreed trigger event (e.g., Remote FAT accepted in writing)
- **Final invoice** — upon project delivery and client sign-off

---

## Numbering

```
INV-[CLIENTCODE]-[YEAR]-[NNN]
```

Examples:
- `INV-SY-2026-001` — first invoice to client SY in 2026
- `INV-SY-2026-002` — second invoice (milestone)

---

## Export to PDF

```bash
python ../proposal/src/_assets/export.py \
  --input src/08-invoice.md \
  --output export/INV-SY-2026-001.pdf \
  --var DOC_NUMBER="INV-SY-2026-001" \
  --var DOC_DATE="2026-05-04" \
  --var CLIENT_NAME="Acme Industrial LLC" \
  --var INVOICE_DESCRIPTION="Advance payment — 50% of total per CQ-SY-2026-001" \
  --var INVOICE_AMOUNT="7,500" \
  --var DUE_DATE="2026-05-19"
```

---

_See `brand/templates/proposal/README.md` for the full placeholder reference and workflow._
