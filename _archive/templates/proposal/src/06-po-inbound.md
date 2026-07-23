---
doc_type: "Purchase Order Request"
doc_short: "POI"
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
| **Commercial Quote Ref.** | {{CQ_REF}} |
| **Service Agreement Ref.** | {{SA_REF}} |
| **Date** | {{DOC_DATE}} |
| **Project** | {{PROJECT_NAME}} |
| **To** | {{CLIENT_NAME}} — {{CLIENT_CONTACT}} |

</div>

# Purchase Order Request

---

## Instructions to Client

This form is provided by MATESTAIN to confirm your acceptance of Commercial Quote **{{CQ_REF}}** and to formalize the engagement for **{{PROJECT_NAME}}**.

Please complete Section 2 with your organization's Purchase Order details and return the signed document to MATESTAIN at **{{MATESTAIN_EMAIL}}**. Alternatively, you may issue your own Purchase Order referencing the Commercial Quote number ({{CQ_REF}}) and Service Agreement ({{SA_REF}}), provided it contains all the information requested below.

Work on this project begins upon receipt of this completed form AND the advance payment specified in {{CQ_REF}}.

---

## 1. MATESTAIN Billing Details

| | |
|---|---|
| **Payee** | {{MATESTAIN_ENTITY}} |
| **Trade Name** | MATESTAIN |
| **Address** | {{MATESTAIN_ADDRESS}} |
| **Tax ID** | {{MATESTAIN_TAX_ID}} |
| **Email** | {{MATESTAIN_EMAIL}} |
| **Bank** | {{MATESTAIN_BANK_NAME}} |
| **Account** | {{MATESTAIN_BANK_ACCOUNT}} |
| **SWIFT / BIC** | {{MATESTAIN_SWIFT}} |
| **Currency** | {{CURRENCY}} |

---

## 2. Client Purchase Order Details

*To be completed by Client:*

| Field | Client to Complete |
|-------|--------------------|
| **Client PO Number** | |
| **Client Legal Name** | {{CLIENT_NAME}} |
| **Client Address** | {{CLIENT_ADDRESS}} |
| **Client Tax ID / VAT** | |
| **Authorized Signatory Name** | |
| **Authorized Signatory Title** | |
| **Accounts Payable Contact** | |
| **Accounts Payable Email** | |
| **Payment Method** | Wire Transfer (SWIFT) |
| **Client's Bank Reference** | |

---

## 3. Order Summary

| | |
|---|---|
| **Project** | {{PROJECT_NAME}} |
| **Commercial Quote** | {{CQ_REF}} |
| **Service Agreement** | {{SA_REF}} |
| **Service Package** | {{SERVICE_PACKAGE}} |
| **Platform** | {{PLATFORM}} |
| **Total Order Value** | {{CURRENCY}} {{TOTAL_AMOUNT}} |
| **Payment Schedule** | Per {{CQ_REF}} |

**Advance payment due on signature:**

> **{{CURRENCY}} {{ADVANCE_AMOUNT}}**
> *Advance must be received before project kick-off. Wire transfer details in Section 1.*

---

## 4. Payment Schedule

| Milestone | Amount ({{CURRENCY}}) | Due |
|-----------|----------------------|-----|
| **Advance** | **{{ADVANCE_AMOUNT}}** | On signature / PO acceptance |
| **{{MILESTONE_LABEL}}** | **{{MILESTONE_AMOUNT}}** | {{MILESTONE_TRIGGER}} |
| **Final** | **{{FINAL_AMOUNT}}** | Upon FAT acceptance / delivery sign-off |
| **Total** | **{{TOTAL_AMOUNT}}** | |

*(Delete milestone row if using the 50/50 simple payment schedule)*

---

## 5. Special Instructions or Conditions

*Client may add any procurement-specific instructions here (internal approval reference, cost center, delivery confirmation requirements, etc.):*

> _______________________________________________
> _______________________________________________
> _______________________________________________

---

## 6. Client Acceptance Signature

By signing below, Client confirms acceptance of Commercial Quote **{{CQ_REF}}** and Service Agreement **{{SA_REF}}**, and authorizes MATESTAIN to proceed with the Services.

<div class="signature-block">
<div class="signature-party">
<div class="signature-party-name">{{CLIENT_NAME}} — Purchasing</div>
<div class="signature-line"></div>
<div class="signature-label">Name: ________________________</div>
<div class="signature-label">Title: ________________________</div>
<div class="signature-label">Date: ________________________</div>
<div class="signature-label">Client PO No.: ________________________</div>
</div>
</div>

---

*Return signed copy to: **{{MATESTAIN_EMAIL}}***
*MATESTAIN will acknowledge receipt within 2 business days and issue the advance invoice.*

---

*MATESTAIN | {{MATESTAIN_ADDRESS}} | {{MATESTAIN_EMAIL}}*
