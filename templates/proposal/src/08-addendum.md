---
doc_type: "Contract Addendum"
doc_short: "ADD"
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
| **Amends** | {{SA_REF}} |
| **Technical Offer** | {{TO_REF}} |
| **Commercial Quote** | {{CQ_REF}} |
| **Date** | {{DOC_DATE}} |
| **Revision** | {{REVISION}} |
| **Project** | {{PROJECT_NAME}} |
| **Addendum Type** | {{ADDENDUM_TYPE}} |

# Contract Addendum

---

## 1. Parties

This Addendum is entered into as of **{{DOC_DATE}}** between:

**MATESTAIN:** {{MATESTAIN_ENTITY}}, operating under the trade name MATESTAIN, {{MATESTAIN_ADDRESS}}

**Client:** {{CLIENT_NAME}}, {{CLIENT_ADDRESS}}, represented by {{CLIENT_CONTACT}}, {{CLIENT_TITLE}}

---

## 2. Reference Agreement

This Addendum amends Service Agreement **{{SA_REF}}** (the "Agreement"), dated {{SA_DATE}}, for project **{{PROJECT_NAME}}**. All terms of the Agreement not expressly modified by this Addendum remain in full force and effect.

---

## 3. Addendum Type and Reason

**Type:** {{ADDENDUM_TYPE}}

**Reason:**
{{ADDENDUM_REASON}}

---

## 4. Changes

### 4.1 Scope Changes

{% if ADDENDUM_TYPE == "Scope Addition" %}
The following work is added to the agreed scope:

| # | Description | SU | Commercial Impact |
|---|---|---|---|
| 1 | {{ADD_SCOPE_1}} | {{ADD_SU_1}} | {{ADD_IMPACT_1}} |
| 2 | {{ADD_SCOPE_2}} | {{ADD_SU_2}} | {{ADD_IMPACT_2}} |

{% elif ADDENDUM_TYPE == "Unit Removal" %}
**Unit removed:** {{ADD_UNIT_REMOVED}}

**Work completed at time of removal:**
{{ADD_COMPLETION_STATUS}}

**Invoice for partial completion:**

| Description | Amount ({{CURRENCY}}) |
|---|---|
| Work completed to date — {{ADD_UNIT_REMOVED}} | {{ADD_PARTIAL_INVOICE}} |

**Client responsibilities as a result of this removal:**
{{ADD_CLIENT_NEW_OBLIGATIONS}}

**Timeline impact:**
{{ADD_TIMELINE_IMPACT}}

This timeline impact and its consequences are documented and signed by both Parties. It is not MATESTAIN's liability.

{% elif ADDENDUM_TYPE == "Model Switch" %}
**Electrical model change:** Parallel → Integrated

The electrical scope previously contracted directly between Client and the electrical firm is now absorbed into MATESTAIN's scope. MATESTAIN will subcontract the electrical work to {{SUPPLIER_NAME}}.

**Additional scope:**
{{ADD_SCOPE_1}}

**Commercial terms for electrical scope:**

| Description | Amount ({{CURRENCY}}) |
|---|---|
| Electrical subcontract cost | {{ADD_ELECTRICAL_COST}} |
| MATESTAIN margin ({{ADD_ELECTRICAL_MARGIN}}%) | {{ADD_ELECTRICAL_MARGIN_AMT}} |
| **Total addition** | **{{ADD_TOTAL_ADDITION}}** |

**Payment schedule for electrical scope:**
Per separate quotation {{ADD_ELECTRICAL_CQ_REF}}, issued with this Addendum.

{% elif ADDENDUM_TYPE in ["Commercial Change", "Timeline Extension"] %}
**Previous terms:**
{{ADD_PREVIOUS_TERMS}}

**Revised terms:**
{{ADD_REVISED_TERMS}}

{% else %}
{{ADD_CHANGE_DESCRIPTION}}
{% endif %}

---

## 5. Revised Commercial Summary

{% if ADD_TOTAL_ADDITION or ADD_TOTAL_REDUCTION %}
| | Amount ({{CURRENCY}}) |
|---|---|
| Original contract value | {{TOTAL_AMOUNT}} |
{% if ADD_TOTAL_ADDITION %}
| Addition — this Addendum | +{{ADD_TOTAL_ADDITION}} |
{% endif %}
{% if ADD_TOTAL_REDUCTION %}
| Reduction — this Addendum | -{{ADD_TOTAL_REDUCTION}} |
{% endif %}
| **Revised contract value** | **{{ADD_REVISED_TOTAL}}** |
{% else %}
No change to contract value.
{% endif %}

---

## 6. Effect on Timeline

{% if ADD_TIMELINE_IMPACT %}
{{ADD_TIMELINE_IMPACT}}

**Revised project end date:** {{ADD_REVISED_END_DATE}}
{% else %}
No change to project timeline.
{% endif %}

---

## 7. Confirmation

All other terms and conditions of Service Agreement **{{SA_REF}}** remain unchanged and in full force. This Addendum is incorporated into and forms part of the Agreement from the date of signature below.

---

## 8. Signatures

<div class="signature-block">
<div class="signature-party">
<div class="signature-party-name">MATESTAIN</div>
<div class="signature-line"></div>
<div class="signature-label">Name: {{MATESTAIN_CONTACT}}</div>
<div class="signature-label">Title: {{MATESTAIN_TITLE}}</div>
<div class="signature-label">Date: ________________________</div>
</div>
<div class="signature-party">
<div class="signature-party-name">{{CLIENT_NAME}}</div>
<div class="signature-line"></div>
<div class="signature-label">Name: {{CLIENT_CONTACT}}</div>
<div class="signature-label">Title: {{CLIENT_TITLE}}</div>
<div class="signature-label">Date: ________________________</div>
</div>
</div>

---

*This Addendum is proprietary and confidential to MATESTAIN and {{CLIENT_NAME}}.*
*MATESTAIN™ · {{MATESTAIN_ENTITY}} · {{MATESTAIN_ADDRESS}}*