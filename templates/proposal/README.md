# MATESTAIN — Commercial Document Templates

Reusable, version-controlled templates for all client-facing commercial documents. All templates are in English, designed for international clients, and built for the future MATESTAIN LLC entity.

---

## Document Inventory

| File | Type | Variants | When to Use |
|------|------|----------|-------------|
| `src/01-nda.md` | NDA | 1 | Before sharing any technical or commercial information |
| `src/02-to-full-control.md` | Technical Offer | Full Control | Control Eng + Software Dev + Commissioning |
| `src/02-to-software-field.md` | Technical Offer | Software & Field | Software Dev + Commissioning (hardware by client) |
| `src/02-to-field-services.md` | Technical Offer | Field Services | Commissioning only |
| `src/03-cq-simple.md` | Commercial Quote | 50/50 | New clients, high-risk geographies, short projects |
| `src/03-cq-milestone.md` | Commercial Quote | 30/40/30 | Mid-to-large projects with a clear technical milestone |
| `src/04-generate-bom.py` | BOM generator | — | Run once to create `04-bom.xlsx`; used with Full Control |
| `src/05-sa-full-control.md` | Service Agreement | Full Control | Signs after PO received, before work starts |
| `src/05-sa-software-field.md` | Service Agreement | Software & Field | — |
| `src/05-sa-field-services.md` | Service Agreement | Field Services | — |
| `src/06-po-inbound.md` | PO (client → MATESTAIN) | 1 | Send to client after quote accepted; they return signed |
| `src/07-po-outbound.md` | PO (MATESTAIN → supplier) | 1 | When MATESTAIN procures hardware for the project |
| `../invoice/src/08-invoice.md` | Invoice | 1 | Each billing milestone |

---

## Typical Sales Cycle

```
1. NDA          → signed before any technical details shared
2. Technical Offer (TO)  → describes what MATESTAIN will deliver
3. Commercial Quote (CQ) → describes what it costs and payment schedule
4. Service Agreement (SA) → formal contract; signed after quote accepted
5. PO Inbound   → client confirms order (their PO to MATESTAIN)
6. PO Outbound  → MATESTAIN orders hardware (if applicable)
7. Invoice(s)   → per milestone (advance, mid, delivery)
```

The TO and CQ are typically sent together as a "Proposal Package."

---

## Variable Layers (priority order)

```
company/config/matestain.yaml   ← entity config (banking, address, tax ID)
project.yaml                    ← client + project data (fills 95% of placeholders)
--var KEY=VALUE flags            ← per-run overrides (prices, dates, etc.)
```

## Placeholders

All templates use `{{DOUBLE_BRACE}}` syntax. Filled by export.py from the layers above.

| Placeholder | Description | Example |
|-------------|-------------|---------|
| `{{CLIENT_NAME}}` | Legal name of client entity | `Acme Industrial LLC` |
| `{{CLIENT_ADDRESS}}` | Client registered address | `123 Main St, Damascus, Syria` |
| `{{CLIENT_CONTACT}}` | Signing authority name | `John Smith` |
| `{{CLIENT_TITLE}}` | Signing authority title | `Chief Operations Officer` |
| `{{PROJECT_NAME}}` | Short project description | `Steam Boiler Control Upgrade` |
| `{{DOC_NUMBER}}` | Document ID | `NDA-SY-2026-001` |
| `{{DOC_DATE}}` | Issue date | `2026-05-04` |
| `{{REVISION}}` | Document revision | `1.0` |
| `{{DOC_VALIDITY}}` | Quote validity period | `30 days from issue date` |
| `{{CURRENCY}}` | Currency code | `USD` |
| `{{TOTAL_AMOUNT}}` | Total commercial value | `15,000` |
| `{{ADVANCE_AMOUNT}}` | First payment | `7,500` |
| `{{MILESTONE_AMOUNT}}` | Mid-project payment (milestone variant) | `6,000` |
| `{{FINAL_AMOUNT}}` | Final payment | `7,500` or `1,500` |
| `{{MILESTONE_TRIGGER}}` | Event that triggers mid-payment | `Remote FAT accepted in writing` |
| `{{PLATFORM}}` | PLC/Robot platform | `Siemens S7-1500F (TIA Portal V20)` |
| `{{GOVERNING_LAW}}` | Jurisdiction | `Province of Buenos Aires, Argentina` or `State of Wyoming, USA` |
| `{{MATESTAIN_ENTITY}}` | Legal entity name | `Lucas Viera (trading as MATESTAIN)` |
| `{{MATESTAIN_ADDRESS}}` | MATESTAIN address | `[address]` |
| `{{MATESTAIN_TAX_ID}}` | Tax ID / CUIT / EIN | `[CUIT or EIN]` |
| `{{MATESTAIN_BANK}}` | Bank wire details | `[see internal records]` |
| `{{TO_REF}}` | Technical Offer document number | `TO-SY-2026-001-v1.0` |
| `{{CQ_REF}}` | Commercial Quote document number | `CQ-SY-2026-001-v1.0` |
| `{{NDA_REF}}` | NDA document number (if applicable) | `NDA-SY-2026-001-v1.0` |

---

## Naming Convention (filled documents)

Filled documents live in the client repo under `docs/commercial/`:

```
[DOCTYPE]-[CLIENTCODE]-[YEAR]-[NNN]-v[x.y].md
```

| DOCTYPE | Meaning |
|---------|---------|
| `NDA` | Non-Disclosure Agreement |
| `TO` | Technical Offer |
| `CQ` | Commercial Quote |
| `SA` | Service Agreement |
| `POI` | Purchase Order Inbound (client → MATESTAIN) |
| `POO` | Purchase Order Outbound (MATESTAIN → supplier) |
| `INV` | Invoice |
| `BOM` | Bill of Materials |

Examples:
- `NDA-SY-2026-001-v1.0.md`
- `TO-SY-2026-001-v1.0.md`
- `CQ-SY-2026-001-v2.0.md` (revised)

---

## Workflow — New Project

### 1. Setup (once per project)

```bash
# Copy project.yaml template into the client repo
cp brand/templates/proposal/src/project.yaml \
   cc####-client/docs/commercial/project.yaml

# Fill company/config/matestain.yaml if not done yet (banking, address, tax ID)
# Then fill cc####-client/docs/commercial/project.yaml (client + project data)
```

### 2. Generate a document

```bash
# Fill placeholders from project.yaml, auto-name, save to docs/commercial/
python brand/templates/proposal/src/_assets/export.py \
  --template brand/templates/proposal/src/01-nda.md \
  --project  cc####-client/docs/commercial/project.yaml

# Override specific fields without editing project.yaml
python brand/templates/proposal/src/_assets/export.py \
  --template brand/templates/proposal/src/03-cq-simple.md \
  --project  cc####-client/docs/commercial/project.yaml \
  --var TOTAL_AMOUNT=15000 --var ADVANCE_AMOUNT=7500 --var FINAL_AMOUNT=7500

# Also generate PDF (requires weasyprint)
python brand/templates/proposal/src/_assets/export.py \
  --template brand/templates/proposal/src/01-nda.md \
  --project  cc####-client/docs/commercial/project.yaml \
  --pdf

# Preview without writing anything
python brand/templates/proposal/src/_assets/export.py \
  --template brand/templates/proposal/src/01-nda.md \
  --project  cc####-client/docs/commercial/project.yaml \
  --dry-run
```

### 3. What the script does automatically

- Reads `company/config/matestain.yaml` → MATESTAIN entity, banking, defaults
- Reads `project.yaml` → client and project variables
- Sets `DOC_DATE` (today), `YEAR`, `REVISION` (1.0 default)
- Scans `docs/commercial/` → picks next sequential number (`001`, `002`…)
- Outputs `docs/commercial/[DOCTYPE]-[CODE]-[YEAR]-[NNN]-v1.0.md`
- Updates `[DOCTYPE]_REF` in `project.yaml` so the next document auto-fills the cross-reference
- PDFs go to `docs/commercial/export/` (add to `.gitignore`)

Dependencies: `pip install weasyprint mistune pyyaml`

---

## Legal Notes

1. **Governing law**: Use `Province of Buenos Aires, Argentina` while operating as Monotributista. Switch to `State of Wyoming, USA` once the LLC is formed. The `{{GOVERNING_LAW}}` placeholder handles this.
2. **Export compliance clause**: Included in NDA and SA by default. Protects MATESTAIN without naming specific countries or sanctions regimes.
3. **IP**: MATESTAIN retains ownership of base templates (T-STD-XXX, T-MOD-XXX). The client owns the project-specific configuration delivered for their machine.
4. **Currency**: USD for all international clients. No ARS invoicing for export services.
5. **NCA with Automatica Services LLC**: The NCA restricts *identical services* (field commissioning, mechanical/electrical installation, machine startup) for their client portfolio. Software, SaaS, and digital services are not restricted. Review `company/legal.md` before engaging any potential Automatica client.

---

_Part of the MATESTAIN organization — see `.github/CLAUDE.md` for org-wide context and `brand/CLAUDE.md` for brand file standards._
