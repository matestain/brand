---
doc_type: "Invoice"
doc_short: "INV"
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
| **Invoice** | {{DOC_NUMBER}} |
| **Service Agreement** | {{SA_REF}} |
| **Commercial Quote** | {{CQ_REF}} |
| **Date** | {{DOC_DATE}} |
| **Due Date** | {{DUE_DATE}} |
| **Project** | {{PROJECT_NAME}} |
| **Client** | {{CLIENT_NAME}} — {{CLIENT_CONTACT}} |
| **Currency** | {{CURRENCY}} |

</div>

# Invoice

---

## 1. Billing Details

**From:**

| | |
|---|---|
| **Entity** | {{MATESTAIN_ENTITY}} |
| **Trade Name** | MATESTAIN |
| **Address** | {{MATESTAIN_ADDRESS}} |
| **Tax ID (CUIT)** | {{MATESTAIN_TAX_ID}} |
| **Email** | {{MATESTAIN_EMAIL}} |
| **Bank** | {{MATESTAIN_BANK_NAME}} |
| **Account** | {{MATESTAIN_BANK_ACCOUNT}} |
| **SWIFT / BIC** | {{MATESTAIN_SWIFT}} |
{% if MATESTAIN_ROUTING %}
| **ACH Routing** | {{MATESTAIN_ROUTING}} |
{% endif %}

**To:**

| | |
|---|---|
| **Client** | {{CLIENT_NAME}} |
| **Address** | {{CLIENT_ADDRESS}} |
| **Tax ID / VAT** | {{CLIENT_TAX_ID}} |
| **AP Contact** | {{CLIENT_AP_CONTACT}} |
| **AP Email** | {{CLIENT_AP_EMAIL}} |
| **Client PO Number** | {{CLIENT_PO_NUMBER}} |

---

## 2. Invoice Lines

| Line | Description | Qty | Unit | Unit Price ({{CURRENCY}}) | Total ({{CURRENCY}}) |
|---|---|---|---|---|---|
| 1 | {{INVOICE_DESCRIPTION}} | 1 | — | {{INVOICE_AMOUNT}} | {{INVOICE_AMOUNT}} |
{% if TAX_AMOUNT != "0" %}
| | Tax / VAT | | | | {{TAX_AMOUNT}} |
{% endif %}
| | | | | **TOTAL DUE** | **{{CURRENCY}} {{TOTAL_DUE}}** |

---

## 3. Milestone Reference

| | |
|---|---|
| **Invoice type** | {{INVOICE_TYPE}} |
| **Milestone** | {{INVOICE_MILESTONE}} |
| **Remaining balance after this invoice** | {{CURRENCY}} {{REMAINING_BALANCE}} |
| **Total contract value** | {{CURRENCY}} {{TOTAL_AMOUNT}} |

---

## 4. Payment Instructions

**Payment method:** Wire transfer (SWIFT/IBAN)
**Currency:** {{CURRENCY}}
**Due date:** {{DUE_DATE}} (Net {{PAYMENT_TERMS_DAYS}} days from invoice date)
**Reference:** Please include invoice number **{{DOC_NUMBER}}** in the payment reference field.

**Late payment:** Overdue balances accrue interest at **{{LATE_PAYMENT_RATE}}** from the due date per Service Agreement {{SA_REF}}.

> If withholding tax is required by your jurisdiction, please gross up the payment so that MATESTAIN receives the full invoiced amount net of withholding. Contact {{MATESTAIN_EMAIL}} before remitting if withholding applies.

---

## 5. Notes

{{INVOICE_NOTES}}

---

*MATESTAIN™ · {{MATESTAIN_ENTITY}} · {{MATESTAIN_ADDRESS}}*
*{{MATESTAIN_EMAIL}} · {{MATESTAIN_WEBSITE}}*
