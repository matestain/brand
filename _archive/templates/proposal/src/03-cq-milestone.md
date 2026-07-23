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

> **Prices are fixed** for the agreed scope in Technical Offer {{TO_REF}}. Scope additions are quoted separately via the MATESTAIN MOC process.

---

## 3. Expenses — Separate Line Items

The following are NOT included above and invoiced at actual cost:

| Item | Policy |
|------|--------|
| International flights | Actual cost, economy class |
| Visa and travel documentation | Actual cost |
| International travel days | 75% of day rate per travel day |
| Local mobility (hotel → site > 20 min) | Day rate per travel day |

> **For this project (Remote delivery):** Travel charges are **not applicable** in the primary scope. Onsite commissioning, if required, is quoted as a separate project.

---

## 4. Payment Schedule — Milestone (30% / 40% / 30%)

| Milestone | Amount ({{CURRENCY}}) | Trigger |
|-----------|----------------------|---------|
| **Advance — 30%** | **{{ADVANCE_AMOUNT}}** | Upon signature of Service Agreement or receipt of client PO |
| **Milestone — 40%** | **{{MILESTONE_AMOUNT}}** | {{MILESTONE_TRIGGER}} |
| **Final — 30%** | **{{FINAL_AMOUNT}}** | Upon formal delivery acceptance (signed Commissioning Log or FAT sign-off) |
| **Total** | **{{TOTAL_AMOUNT}}** | |

> **Default milestone trigger:** `{{MILESTONE_TRIGGER}}`
> *(Example: "Remote FAT accepted in writing by client" — or "Paper design approved by client" for longer projects)*

**Payment method:** Wire transfer (SWIFT/IBAN) in {{CURRENCY}}. Bank details in invoice.
**Payment terms:** Net 15 days from invoice date.
**Late payment:** Overdue balances accrue interest at 1.5% per month from the due date.

---

## 5. Commercial Conditions

**Quote validity:** Valid for **{{DOC_VALIDITY}}** from issue date.

**Advance payment:** Work does not begin until advance payment is received. Timeline in the Technical Offer is measured from advance payment receipt.

**Milestone invoice:** Issued by MATESTAIN upon occurrence of the milestone event. Client shall acknowledge milestone achievement within **5 business days**. Failure to acknowledge or formally dispute within that window constitutes deemed acceptance, and the milestone invoice becomes due.

**Currency:** All amounts in {{CURRENCY}} (United States Dollars). No ARS for international projects.

**Taxes:** Prices exclude VAT and any local taxes. Withholding tax (if required by client's jurisdiction): client must gross up the payment so MATESTAIN receives the full net invoiced amount.

**Hardware prices (if applicable):** Subject to supplier availability at PO issuance.

---

## 6. Out-of-Scope Commercial Items

The following generate a separate quote if required:

- Onsite commissioning (travel, standby, accommodation)
- Scope additions (MOC process)
- Post-warranty support
- SCADA / historian integration
- Additional operator training
- Hardware modifications after PO issuance

---

## 7. Acceptance

To accept this quote:
- Sign and return the Service Agreement referencing {{DOC_NUMBER}}, or
- Issue a Purchase Order to MATESTAIN referencing {{DOC_NUMBER}}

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

*This document is proprietary and confidential to MATESTAIN and {{CLIENT_NAME}}.*
