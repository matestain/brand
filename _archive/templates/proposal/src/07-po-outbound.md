---
doc_type: "Purchase Order"
doc_short: "POO"
doc_number: "{{DOC_NUMBER}}"
doc_date: "{{DOC_DATE}}"
revision: "{{REVISION}}"
client_name: "{{SUPPLIER_NAME}}"
project_name: "{{PROJECT_NAME}}"
confidentiality: "INTERNAL"
---

<div class="doc-info-box">

| | |
|---|---|
| **PO Number** | {{DOC_NUMBER}} |
| **Date** | {{DOC_DATE}} |
| **Project Reference** | {{PROJECT_REF}} |
| **Client** | {{CLIENT_CODE}} — {{PROJECT_NAME}} |
| **To (Supplier)** | {{SUPPLIER_NAME}} |
| **Supplier Contact** | {{SUPPLIER_CONTACT}} |

</div>

# Purchase Order

---

## 1. Buyer Details

| | |
|---|---|
| **Buyer** | {{MATESTAIN_ENTITY}} |
| **Trade Name** | MATESTAIN |
| **Address** | {{MATESTAIN_ADDRESS}} |
| **Tax ID** | {{MATESTAIN_TAX_ID}} |
| **Contact** | {{MATESTAIN_CONTACT}} |
| **Email** | {{MATESTAIN_EMAIL}} |

---

## 2. Supplier Details

| | |
|---|---|
| **Supplier** | {{SUPPLIER_NAME}} |
| **Address** | {{SUPPLIER_ADDRESS}} |
| **Tax ID / VAT** | {{SUPPLIER_TAX_ID}} |
| **Contact** | {{SUPPLIER_CONTACT}} |
| **Email** | {{SUPPLIER_EMAIL}} |

---

## 3. Order Line Items

| Line | Part Number | Description | Manufacturer | Qty | Unit | Unit Price ({{CURRENCY}}) | Total ({{CURRENCY}}) |
|------|-------------|-------------|--------------|-----|------|--------------------------|---------------------|
| 1 | {{PART_1}} | {{DESC_1}} | {{MFR_1}} | {{QTY_1}} | {{UNIT_1}} | {{UP_1}} | {{TOTAL_1}} |
| 2 | {{PART_2}} | {{DESC_2}} | {{MFR_2}} | {{QTY_2}} | {{UNIT_2}} | {{UP_2}} | {{TOTAL_2}} |
| 3 | {{PART_3}} | {{DESC_3}} | {{MFR_3}} | {{QTY_3}} | {{UNIT_3}} | {{UP_3}} | {{TOTAL_3}} |
| 4 | {{PART_4}} | {{DESC_4}} | {{MFR_4}} | {{QTY_4}} | {{UNIT_4}} | {{UP_4}} | {{TOTAL_4}} |
| 5 | {{PART_5}} | {{DESC_5}} | {{MFR_5}} | {{QTY_5}} | {{UNIT_5}} | {{UP_5}} | {{TOTAL_5}} |
| | | | | | | **Subtotal** | **{{PO_SUBTOTAL}}** |
| | | | | | | **Shipping** | **{{SHIPPING_COST}}** |
| | | | | | | **PO Total** | **{{CURRENCY}} {{PO_TOTAL}}** |

*(Add rows as needed. Reference BOM: `BOM-{{CLIENT_CODE}}-{{YEAR}}-{{NNN}}.xlsx`)*

---

## 4. Delivery

| | |
|---|---|
| **Delivery Address** | {{DELIVERY_ADDRESS}} |
| **Required Delivery Date** | {{REQUIRED_DELIVERY_DATE}} |
| **Incoterms** | {{INCOTERMS}} *(e.g., EXW, DDP, CIF)* |
| **Shipping Instructions** | {{SHIPPING_INSTRUCTIONS}} |

---

## 5. Payment Terms

| | |
|---|---|
| **Payment Terms** | {{PAYMENT_TERMS}} *(e.g., Net 30, 50% advance / 50% on delivery)* |
| **Currency** | {{CURRENCY}} |
| **Payment Method** | Wire transfer |
| **Invoice to** | {{MATESTAIN_EMAIL}} |

---

## 6. Special Requirements

- Part numbers must match exactly as specified in Line Items above. Substitutions require written approval from MATESTAIN before dispatch.
- All items must be accompanied by manufacturer's packing slips and certificates of conformity where applicable.
- Software licenses (if any) must be delivered electronically to **{{MATESTAIN_EMAIL}}** with license keys and activation instructions.
- Hardware items for international delivery: supply commercial invoice and packing list in English with HS codes. Export classification / EAR99 or ECCN must be indicated.

---

## 7. Acceptance

This Purchase Order is binding upon receipt of written confirmation from the Supplier. Supplier shall confirm acceptance within **3 business days**, including:
- Confirmation of part numbers and quantities
- Confirmed delivery date
- Invoice amount

Any discrepancy must be communicated before accepting this PO.

---

<div class="signature-block">
<div class="signature-party">
<div class="signature-party-name">MATESTAIN — Buyer</div>
<div class="signature-line"></div>
<div class="signature-label">Name: {{MATESTAIN_CONTACT}}</div>
<div class="signature-label">Title: {{MATESTAIN_TITLE}}</div>
<div class="signature-label">Date: ________________________</div>
</div>
<div class="signature-party">
<div class="signature-party-name">{{SUPPLIER_NAME}} — Acceptance</div>
<div class="signature-line"></div>
<div class="signature-label">Name: ________________________</div>
<div class="signature-label">Date: ________________________</div>
<div class="signature-label">Confirmed Delivery: ________________________</div>
</div>
</div>

---

*MATESTAIN | {{MATESTAIN_ADDRESS}} | {{MATESTAIN_EMAIL}}*
*PO issued for internal project: {{PROJECT_REF}}*
