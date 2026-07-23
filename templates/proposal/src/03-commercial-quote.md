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

| | |
|---|---|
| **Document** | {{DOC_NUMBER}} |
| **Technical Offer Ref.** | {{TO_REF}} |
| **Date** | {{DOC_DATE}} |
| **Revision** | {{REVISION}} |
| **Valid Until** | {{DOC_VALIDITY}} |
| **Project** | {{PROJECT_NAME}} |
| **Client** | {{CLIENT_NAME}} — {{CLIENT_CONTACT}} |
| **Package** | {{SERVICE_PACKAGE}} |
| **Currency** | {{CURRENCY}} |

# Commercial Quote

---

## 1. Reference

This Commercial Quote is issued in conjunction with Technical Offer **{{TO_REF}}**, which defines the full scope of work, deliverables, and technical approach. Both documents together constitute the MATESTAIN Proposal Package for **{{PROJECT_NAME}}**.

---

## 2. Commercial Summary

| Line | Description | Qty | Unit | Unit Price ({{CURRENCY}}) | Total ({{CURRENCY}}) |
|---|---|---|---|---|---|
{% for i in range(1, 5) %}
{% set line = "SERVICE_LINE_" ~ i %}
{% set qty = "QTY_" ~ i %}
{% set unit = "UNIT_" ~ i %}
{% set up = "UNIT_PRICE_" ~ i %}
{% set lt = "LINE_TOTAL_" ~ i %}
{% if vars[line] %}
| {{loop.index}} | {{vars[line]}} | {{vars[qty]}} | {{vars[unit]}} | {{CURRENCY_SYMBOL}}{{vars[up]}} | {{CURRENCY_SYMBOL}}{{vars[lt]}} |
{% endif %}
{% endfor %}
| | | | | | |
| | **Subtotal — Services** | | | | **{{CURRENCY_SYMBOL}}{{SUBTOTAL_SERVICES}}** |
{% if HAS_BOM and SERVICE_PACKAGE == "Full Control" %}
| | | | | | |
| | **Hardware (BOM) — Appendix A** | | | | **{{CURRENCY_SYMBOL}}{{BOM_TOTAL_COST}}** |
{% endif %}
| | | | | | |
| | **PROJECT TOTAL** | | | | **{{CURRENCY_SYMBOL}}{{TOTAL_AMOUNT}}** |

> Prices are fixed for the agreed scope in Technical Offer {{TO_REF}}.
> Scope additions are quoted separately via the MATESTAIN MOC process.

---

## 3. Pass-Through Costs

The following are **not included** in Section 2 and are invoiced separately at actual cost:

{% if COMMISSIONING_MODE == "Onsite" or SERVICE_PACKAGE == "Field Support" %}
| Item | Policy | Estimated ({{CURRENCY}}) |
|---|---|---|
| International flights | At cost. Economy <6h, Business negotiable ≥6h | {{FLIGHT_COST}} |
| Visa / travel documentation | At cost | {{VISA_COST}} |
| International travel days | 75% of day rate per travel day | — |
| Local mobility (hotel → site >15 min) | Travel day rate | — |
{% if CAR_RENTAL_COST != "0" %}
| Car rental | At cost. Shared if 2+ technicians | {{CAR_RENTAL_COST}} |
{% endif %}
{% if OTHER_PASSTHROUGH != "0" %}
| {{OTHER_PASSTHROUGH_DESC}} | At cost | {{OTHER_PASSTHROUGH}} |
{% endif %}

> Flight and visa estimates are indicative. Actual costs billed at cost with supporting receipts. Exchange rate locked at PO date ({{TC_LOCK_DATE}}).
{% else %}
| Item | Policy |
|---|---|
| Flights | Not applicable — remote delivery |
| Visa / travel docs | Not applicable — remote delivery |

> This engagement is delivered remotely. No travel costs apply to the primary scope. If onsite intervention is required, it will be quoted separately under SU-06.
{% endif %}

---

## 4. Payment Schedule

{% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}
### 4.1 Control Engineering (SU-03) — if applicable

{% if SERVICE_PACKAGE == "Full Control" %}
| Milestone | Amount ({{CURRENCY}}) | Trigger |
|---|---|---|
| **Advance — 50%** | **{{CURRENCY_SYMBOL}}{{SU03_ADVANCE}}** | Contract signed + PO received |
| **Completion — 50%** | **{{CURRENCY_SYMBOL}}{{SU03_FINAL}}** | {{SU03_TRIGGER}} |

> SU-03 completion triggers SU-02 start. Client approval delays are documented and are not MATESTAIN's liability.

### 4.2 Software Development (SU-02)
{% endif %}

| Milestone | Amount ({{CURRENCY}}) | Trigger |
|---|---|---|
| **Advance — 30%** | **{{CURRENCY_SYMBOL}}{{SU02_ADVANCE}}** | Contract signed + PO received |
| **Mid-project — 40%** | **{{CURRENCY_SYMBOL}}{{SU02_MID}}** | First complete code drop delivered to client for review |
| **Completion — 30%** | **{{CURRENCY_SYMBOL}}{{SU02_FINAL}}** | {{SU02_TRIGGER}} |

> FAT sign-off closes SU-02. All subsequent onsite activity is billed under SU-01.

### {% if SERVICE_PACKAGE == "Full Control" %}4.3{% else %}4.2{% endif %} Field Commissioning (SU-01)

| Milestone | Amount ({{CURRENCY}}) | Trigger |
|---|---|---|
| **Mobilization advance — 30%** | **{{CURRENCY_SYMBOL}}{{SU01_ADVANCE}}** | Contract signed + PO received |
| **Weekly invoicing** | Actuals | Days worked × day rate, invoiced weekly |
| **Final settlement** | Reconciliation | Within 7 days of demobilization — advance credited against actuals |

> Standby days billed at 100% day rate. Cause documented at time of occurrence. This policy is non-negotiable.
> Overtime (>{{OVERTIME_HOURS}}h/day): billed at 1.25× hourly rate. Cause documented.

{% elif SERVICE_PACKAGE == "Field Services" %}
### Field Commissioning (SU-01)

| Milestone | Amount ({{CURRENCY}}) | Trigger |
|---|---|---|
| **Mobilization advance — 30%** | **{{CURRENCY_SYMBOL}}{{ADVANCE_AMOUNT}}** | Contract signed + PO received |
| **Weekly invoicing** | Actuals | Days worked × day rate, invoiced weekly |
| **Final settlement** | Reconciliation | Within 7 days of demobilization — advance credited against actuals |

> Standby days: 100% day rate, always. Cause documented.
> Overtime (>10h/day): 1.25× hourly rate. Cause documented.
> SAT sign-off closes SU-01.

{% elif SERVICE_PACKAGE == "Technical Services" %}
### Technical Hours (SU-04)

| Milestone | Amount ({{CURRENCY}}) | Trigger |
|---|---|---|
| **Advance — 50%** | **{{CURRENCY_SYMBOL}}{{ADVANCE_AMOUNT}}** | Contract signed + PO received |
| **Completion — 50%** | **{{CURRENCY_SYMBOL}}{{FINAL_AMOUNT}}** | {{SU04_TRIGGER}} |

> Hours beyond agreed cap ({{COMMISSIONING_DAYS}}h) billed at {{OVERAGE_PCT}}% above the contracted rate, with prior written client authorization.
> MATESTAIN notifies client at 80% of budgeted hours.

{% elif SERVICE_PACKAGE == "Remote Support" %}
### Remote Support (SU-05)

{% if PAYMENT_SCHEDULE == "Simple" %}
**T&M mode:** Invoiced within 5 business days of incident close.
Rate: {{CURRENCY_SYMBOL}}{{UNIT_PRICE_1}}/h. Minimum billing: 1h per incident.
{% else %}
**Retainer mode:**

| Item | Amount ({{CURRENCY}}) | Trigger |
|---|---|---|
| **Monthly retainer** | **{{CURRENCY_SYMBOL}}{{TOTAL_AMOUNT}}** | Monthly, in advance. First invoice on contract signature. |

> Unused hours expire end of calendar month. No rollover.
> Loyalty credit: if zero hours consumed in a calendar month, a 10% credit is applied automatically to the following month's invoice.
> Hours beyond retainer cap billed at {{CURRENCY_SYMBOL}}{{UNIT_PRICE_1}}/h with prior client notification.
{% endif %}

{% elif SERVICE_PACKAGE == "Field Support" %}
### Field Support (SU-06)

| Milestone | Amount ({{CURRENCY}}) | Trigger |
|---|---|---|
| **Mobilization advance — 30%** | **{{CURRENCY_SYMBOL}}{{ADVANCE_AMOUNT}}** | Deployment confirmed — before travel begins |
| **Final settlement** | Reconciliation | Within 7 days of demobilization — advance credited against actuals |

> Day rate: {{CURRENCY_SYMBOL}}{{DAY_RATE}}/day
{% if SU06_REACTIVE %}
> + 25% reactive deployment premium applied to **all days** of this engagement.
{% endif %}
> Standby: 100% of applicable day rate. Cause documented. No minimum billable period. Fault report delivered within 5 business days of demobilization.

{% endif %}

---

## 5. Commercial Conditions

**Quote validity:** Valid for **{{DOC_VALIDITY}}** from issue date. After expiry, prices are subject to revision.

**Advance payment:** Work does not begin until advance payment is received. Timeline commitments in Technical Offer {{TO_REF}} are measured from advance payment receipt date.

**Currency:** All amounts in **{{CURRENCY}}**. Exchange rate locked at PO date (if applicable).

**Taxes:** Prices exclude VAT and local taxes. If withholding tax is required by client's jurisdiction, client must gross up the payment so MATESTAIN receives the full invoiced net amount.

**Payment terms:** Net {{PAYMENT_TERMS_DAYS}} days from invoice date. Wire transfer (SWIFT/IBAN) in {{CURRENCY}}. Bank details provided in invoice.

**Late payment:** Overdue balances accrue interest at **{{LATE_PAYMENT_RATE}}** from the due date.

**Milestone acknowledgment:** MATESTAIN issues a milestone invoice upon occurrence of the trigger event. Client shall acknowledge achievement within **5 business days**. Failure to acknowledge or formally dispute within that window constitutes deemed acceptance and the invoice becomes due.

{% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}
**Advance non-refundable** after project kick-off, except in cases of MATESTAIN material breach.
{% endif %}

---

## 6. Out-of-Scope Commercial Items

The following generate a separate quote if required:

{% if SERVICE_PACKAGE in ["Full Control", "Software & Field", "Field Services"] %}
- Onsite commissioning (if this offer covers remote delivery only)
- Scope additions via MOC process
- Post-SAT support (SU-05 Remote Support or SU-06 Field Support)
- Post-warranty corrective work
- Additional operator training beyond standard delivery
{% endif %}
{% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}
- SCADA / historian / ERP integration
- Hardware modifications after BOM sign-off
{% endif %}
{% if SERVICE_PACKAGE == "Technical Services" %}
- Hours beyond agreed cap (requires written authorization)
- Scope reclassification to standard SU-02 scope (requires addendum)
{% endif %}

---

## 7. Acceptance

{% if SERVICE_PACKAGE == "Technical Services" %}
To accept this quote, issue a Purchase Order to MATESTAIN referencing **{{DOC_NUMBER}}**. Issuance of a PO constitutes agreement to the commercial terms in this document and the technical scope in **{{TO_REF}}**.
{% else %}
To accept this quote:
- Sign and return the Service Agreement ({{SA_REF}}) referencing {{DOC_NUMBER}}, or
- Issue a Purchase Order to MATESTAIN referencing {{DOC_NUMBER}}

Acceptance constitutes agreement to the terms in this document and in Service Agreement {{SA_REF}}.
{% endif %}

---

{% if not DIGITAL_SIGNATURE %}
<div class="signature-block">
<div class="signature-party">
<div class="signature-party-name">MATESTAIN</div>
<div class="signature-line"></div>
<div class="signature-label">Name: {{MATESTAIN_CONTACT}}</div>
<div class="signature-label">Title: {{MATESTAIN_TITLE}}</div>
<div class="signature-label">Date: {{DOC_DATE}}</div>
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
{% endif %}

*This document is proprietary and confidential to MATESTAIN and {{CLIENT_NAME}}.*
*MATESTAIN™ · {{MATESTAIN_ENTITY}} · {{MATESTAIN_ADDRESS}}*