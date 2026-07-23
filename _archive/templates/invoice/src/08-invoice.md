---
doc_type: "Invoice"
doc_short: "INV"
doc_number: "{{DOC_NUMBER}}"
doc_date: "{{DOC_DATE}}"
revision: "1.0"
client_name: "{{CLIENT_NAME}}"
project_name: "{{PROJECT_NAME}}"
confidentiality: "CONFIDENTIAL"
---

<div class="doc-info-box">

| | |
|---|---|
| **Invoice Number** | {{DOC_NUMBER}} |
| **Date** | {{DOC_DATE}} |
| **Due Date** | {{DUE_DATE}} |
| **Service Agreement** | {{SA_REF}} |
| **Commercial Quote** | {{CQ_REF}} |
| **Project** | {{PROJECT_NAME}} |

</div>

# Invoice

---

## From

| | |
|---|---|
| **Name** | {{MATESTAIN_ENTITY}} |
| **Trade Name** | MATESTAIN |
| **Address** | {{MATESTAIN_ADDRESS}} |
| **Tax ID** | {{MATESTAIN_TAX_ID}} |
| **Email** | {{MATESTAIN_EMAIL}} |
| **Website** | matestain.com |

---

## To

| | |
|---|---|
| **Client** | {{CLIENT_NAME}} |
| **Address** | {{CLIENT_ADDRESS}} |
| **Tax ID / VAT** | {{CLIENT_TAX_ID}} |
| **Attention** | {{CLIENT_AP_CONTACT}} |
| **Client PO Number** | {{CLIENT_PO_NUMBER}} |

---

## Invoice Details

| Line | Description | Amount ({{CURRENCY}}) |
|------|-------------|----------------------|
| 1 | {{INVOICE_DESCRIPTION}} | {{INVOICE_AMOUNT}} |
| | *(e.g., "Advance payment — 50% of total contract value per CQ-SY-2026-001-v1.0")* | |
| | | |
| | **Subtotal** | **{{INVOICE_AMOUNT}}** |
| | Taxes (if applicable — see note) | {{TAX_AMOUNT}} |
| | **TOTAL DUE** | **{{CURRENCY}} {{TOTAL_DUE}}** |

> **Tax note:** These services constitute engineering services exported from Argentina under the Monotributista regime / [MATESTAIN LLC export services]. The invoice amount represents the net amount due to MATESTAIN. If the client's jurisdiction requires withholding tax, client must gross up the payment so that MATESTAIN receives the full net amount specified above. MATESTAIN is not registered for VAT in the client's jurisdiction.

---

## Payment Instructions

| | |
|---|---|
| **Bank Name** | {{MATESTAIN_BANK_NAME}} |
| **Account Holder** | {{MATESTAIN_ENTITY}} |
| **Account Number / IBAN** | {{MATESTAIN_BANK_ACCOUNT}} |
| **SWIFT / BIC** | {{MATESTAIN_SWIFT}} |
| **Currency** | {{CURRENCY}} |
| **Reference** | {{DOC_NUMBER}} — {{CLIENT_NAME}} |

**Payment due date:** {{DUE_DATE}} (Net {{PAYMENT_TERMS_DAYS}} days from invoice date)

**Late payment:** Balances unpaid after the due date accrue interest at **1.5% per month** from the due date.

---

## Milestone Reference

| | |
|---|---|
| **Milestone being billed** | {{MILESTONE_LABEL}} |
| **Milestone trigger** | {{MILESTONE_TRIGGER}} |
| **Remaining balance after this invoice** | {{CURRENCY}} {{REMAINING_BALANCE}} |

---

## Notes

{{INVOICE_NOTES}}

*(Leave blank or add any project-specific notes: confirmation of milestone event, reference to acceptance email, special payment instructions, etc.)*

---

*Thank you for your business.*

*MATESTAIN — {{MATESTAIN_EMAIL}} — matestain.com*

---

*Please remit payment to the bank account above, referencing invoice number **{{DOC_NUMBER}}**.*
*For billing questions, contact **{{MATESTAIN_EMAIL}}**.*
