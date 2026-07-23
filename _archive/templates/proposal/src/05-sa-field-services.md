---
doc_type: "Service Agreement — Field Services"
doc_short: "SA"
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
| **Technical Offer** | {{TO_REF}} |
| **Commercial Quote** | {{CQ_REF}} |
| **NDA (if applicable)** | {{NDA_REF}} |
| **Date** | {{DOC_DATE}} |
| **Revision** | {{REVISION}} |
| **Project** | {{PROJECT_NAME}} |
| **Package** | Field Services (Commissioning Only) |

</div>

# Service Agreement — Field Services

---

## 1. Parties

This Service Agreement ("Agreement") is entered into as of **{{DOC_DATE}}** between:

**Service Provider:**
{{MATESTAIN_ENTITY}}, operating under the trade name **MATESTAIN**
{{MATESTAIN_ADDRESS}}
("MATESTAIN")

**Client:**
{{CLIENT_NAME}}
{{CLIENT_ADDRESS}}
represented by {{CLIENT_CONTACT}}, {{CLIENT_TITLE}}
("Client")

---

## 2. Services

MATESTAIN agrees to provide remote commissioning services as described in Technical Offer **{{TO_REF}}**, incorporated by reference. Commissioning covers system startup, functional testing, and FAT sign-off via VPN. Software development is not part of this Agreement.

---

## 3. Client Obligations

Client shall:

1. ensure all preconditions listed in Section 4 of Technical Offer {{TO_REF}} are met before commissioning begins;
2. provide stable internet (≥10 Mbps upload) and install an approved VPN device;
3. provide a local technician with physical panel access during all remote sessions;
4. deliver Alarm Register, I/O List, and existing program files at least **5 business days** before the first session;
5. designate a technical point of contact with FAT sign-off authority;
6. make payments per Section 4.

---

## 4. Pricing and Payment

Per Commercial Quote **{{CQ_REF}}**, incorporated by reference.

| Milestone | Amount ({{CURRENCY}}) | Trigger |
|-----------|----------------------|---------|
| **Advance** | **{{ADVANCE_AMOUNT}}** | Signature of this Agreement or receipt of client PO |
| **Final** | **{{FINAL_AMOUNT}}** | FAT accepted in writing by Client |

**Payment terms:** Net 15 days from invoice date, wire transfer in {{CURRENCY}}.
**Late payment:** 1.5% per month on overdue balances.

**Standby policy:** If commissioning sessions cannot proceed due to client-side unreadiness (failed preconditions), standby days are billed at **100% of the day rate** per {{CQ_REF}}. The commissioning start date and standby rate are defined in {{CQ_REF}}.

---

## 5. Intellectual Property

MATESTAIN does not acquire rights to Client's existing PLC/HMI/robot programs. The Commissioning Log and Commissioning Report delivered under this Agreement are the Client's property upon final payment. MATESTAIN retains its proprietary tooling and methodologies.

---

## 6. Limitation of Liability

MATESTAIN's total liability shall not exceed the **total fees paid under this Agreement**. MATESTAIN accepts no liability for defects in the existing PLC/HMI/robot software (not developed by MATESTAIN), hardware failures, or for losses arising from Client's failure to meet preconditions in Technical Offer {{TO_REF}}.

---

## 7. Warranties

MATESTAIN warrants that the commissioning services will be performed with professional skill and care. MATESTAIN provides no warranty on the existing control software or hardware, which are the client's or third party's responsibility.

---

## 8. Export Compliance

Both Parties represent they are not subject to sanctions or export restrictions that would prohibit performance under this Agreement, and will comply with all applicable export control laws.

---

## 9. Force Majeure, Termination, Governing Law

**Force Majeure:** Neither Party liable for delays beyond its reasonable control. If event continues 60 days, either Party may terminate; MATESTAIN invoices pro-rata.

**Termination for convenience:** 30 days written notice. Advance non-refundable after kick-off.

**Governing law:** {{GOVERNING_LAW}}. Disputes: ICC arbitration (one arbitrator, English, seat: [to be agreed]).

**Entire agreement:** This Agreement together with {{TO_REF}} and {{CQ_REF}}. Amendments in writing. Electronic signatures valid. Independent contractor.

---

## 10. Signatures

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

*This document is proprietary and confidential to MATESTAIN and {{CLIENT_NAME}}.*
