---
doc_type: "Commercial Quote"
doc_short: "CQ"
doc_number: "{{DOC_NUMBER}}"
doc_date: "{{DOC_DATE}}"
revision: "{{REVISION}}"
client_name: "{{CLIENT_NAME}}"
project_name: "{{PROJECT_NAME}}"
confidentiality: "CONFIDENTIAL"
---

<div class="doc-info-box">

| | |
|---|---|
| **Document** | {{DOC_NUMBER}} |
| **Technical Offer Ref.** | {{TO_REF}} |
| **Date** | {{DOC_DATE}} |
| **Revision** | {{REVISION}} |
| **Valid Until** | {{DOC_VALIDITY}} |
| **Project** | {{PROJECT_NAME}} |
| **Client** | {{CLIENT_NAME}} — {{CLIENT_CONTACT}} |
| **Currency** | {{CURRENCY}} |

</div>

# Commercial Quote

---

## 1. Reference

This Commercial Quote is issued in conjunction with Technical Offer **{{TO_REF}}**, which defines the full scope of work, deliverables, and technical approach. Both documents together constitute the MATESTAIN Proposal Package for **{{PROJECT_NAME}}**.

---

## 2. Commercial Summary

| Line | Description | Qty | Unit | Unit Price ({{CURRENCY}}) | Total ({{CURRENCY}}) |
|------|-------------|-----|------|--------------------------|---------------------|
| 1 | {{SERVICE_LINE_1}} | {{QTY_1}} | {{UNIT_1}} | {{UNIT_PRICE_1}} | {{LINE_TOTAL_1}} |
| 2 | {{SERVICE_LINE_2}} | {{QTY_2}} | {{UNIT_2}} | {{UNIT_PRICE_2}} | {{LINE_TOTAL_2}} |
| 3 | {{SERVICE_LINE_3}} | {{QTY_3}} | {{UNIT_3}} | {{UNIT_PRICE_3}} | {{LINE_TOTAL_3}} |
| | | | | | |
| | **Subtotal — Services** | | | | **{{SUBTOTAL_SERVICES}}** |
| | | | | | |
| | **Hardware (BOM) — if applicable** | | | | **{{BOM_TOTAL_COST}}** |
| | | | | | |
| | **PROJECT TOTAL** | | | | **{{CURRENCY}} {{TOTAL_AMOUNT}}** |

> **Prices are fixed** for the agreed scope of work in Technical Offer {{TO_REF}}. Scope additions are quoted separately via the MATESTAIN MOC process.

---

## 3. Expenses — Separate Line Items

The following items are NOT included in the commercial summary above and will be invoiced at actual cost:

| Item | Policy |
|------|--------|
| International flights | Actual cost, economy class, booked by MATESTAIN |
| Visa and travel documentation | Actual cost |
| International travel days | 75% of day rate per travel day |
| Local mobility (hotel → site > 20 min) | Day rate per travel day |

> **For this project (Remote delivery):** Travel and standby charges are **not applicable** in the primary scope. If onsite commissioning is required, it will be quoted as a separate project.

---

## 4. Payment Schedule — Simple (50% / 50%)

| Milestone | Amount ({{CURRENCY}}) | Trigger |
|-----------|----------------------|---------|
| **Advance** | **{{ADVANCE_AMOUNT}}** | Upon signature of Service Agreement or receipt of client PO |
| **Final** | **{{FINAL_AMOUNT}}** | Upon Remote FAT accepted in writing by client |
| **Total** | **{{TOTAL_AMOUNT}}** | |

**Payment method:** Wire transfer (SWIFT/IBAN) in {{CURRENCY}}. Bank details provided in invoice.
**Payment terms:** Net 15 days from invoice date.
**Late payment:** Overdue balances accrue interest at 1.5% per month from the due date.

---

## 5. Commercial Conditions

**Quote validity:** This quote is valid for **{{DOC_VALIDITY}}** from the issue date. After expiry, prices are subject to revision.

**Advance payment:** Work does not begin until the advance payment is received. Timeline commitments in the Technical Offer are measured from the advance payment receipt date.

**Currency:** All amounts are in {{CURRENCY}} (United States Dollars). MATESTAIN does not accept ARS for international projects.

**Taxes:** Prices exclude VAT and any local taxes in the client's jurisdiction. Client is responsible for any withholding taxes required by their local law. If withholding tax applies, client must gross up the invoice amount so that MATESTAIN receives the full invoiced amount net of withholding.

**Hardware prices (if applicable):** Subject to supplier availability and lead times at PO issuance. Final hardware pricing confirmed at the time the client's Purchase Order is received.

---

## 6. Out-of-Scope Commercial Items

The following will generate a separate quote if required:

- Onsite commissioning (travel, standby, accommodation)
- Scope additions after project kick-off (MOC process)
- Post-warranty support and maintenance
- SCADA / historian integration
- Additional operator training beyond standard delivery
- Hardware supply modifications after PO issuance

---

## 7. Acceptance

To accept this quote, the client may:
- Sign and return the Service Agreement ({{SA_REF}} or the version issued with this package), or
- Issue a formal Purchase Order to MATESTAIN referencing this Commercial Quote number ({{DOC_NUMBER}})

Acceptance of this quote constitutes agreement to the terms in this document and in the Service Agreement.

---

<div class="signature-block">
<div class="signature-party">
<div class="signature-party-name">MATESTAIN</div>
<div class="signature-line"></div>
<div class="signature-label">Name: {{MATESTAIN_CONTACT}}</div>
<div class="signature-label">Title: {{MATESTAIN_TITLE}}</div>
<div class="signature-label">Date: ________________________</div>
</div>
<div class="signature-party">
<div class="signature-party-name">{{CLIENT_NAME}} — Acceptance</div>
<div class="signature-line"></div>
<div class="signature-label">Name: ________________________</div>
<div class="signature-label">Title: ________________________</div>
<div class="signature-label">Date: ________________________</div>
</div>
</div>

---

*This document is proprietary and confidential to MATESTAIN and {{CLIENT_NAME}}. It may not be disclosed to third parties without prior written consent.*
