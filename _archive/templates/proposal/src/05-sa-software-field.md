---
doc_type: "Service Agreement — Software & Field"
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
| **Package** | Software & Field |

</div>

# Service Agreement — Software & Field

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

## 2. Definitions

| Term | Meaning |
|------|---------|
| "Services" | Software development and commissioning services described in Technical Offer ({{TO_REF}}) |
| "Deliverables" | All items listed in Section 6 of Technical Offer {{TO_REF}} |
| "FAT" | Remote functional validation session with the client |
| "MOC" | Management of Change process for scope changes |

---

## 3. Services

MATESTAIN agrees to provide the Services as described in Technical Offer **{{TO_REF}}**, incorporated by reference. The Services include:

- **Software Development:** PLC, HMI, and robot programming per MATESTAIN engineering standards
- **Remote Commissioning:** system startup, functional testing, and FAT sign-off via approved VPN

Hardware is provided by Client. MATESTAIN accepts Client's hardware specification and takes no liability for hardware design, selection, or procurement.

---

## 4. MATESTAIN Obligations

MATESTAIN shall:

1. perform Services with reasonable skill and care;
2. comply with MATESTAIN engineering standards referenced in Technical Offer {{TO_REF}};
3. maintain all project code in a private Git repository accessible to Client;
4. notify Client promptly of any matter that could materially affect timeline, scope, or cost;
5. handle Client information in accordance with applicable confidentiality obligations.

---

## 5. Client Obligations

Client shall:

1. provide all required documentation (P&IDs, as-built drawings, process data) before paper design begins;
2. ensure control hardware is fully procured, installed, and wired before commissioning;
3. designate a single technical point of contact with sign-off authority;
4. provide stable internet (≥10 Mbps upload) and install an approved VPN device;
5. ensure a local technician with physical panel access is available during all remote sessions;
6. respond to MATESTAIN deliverables within **10 business days**;
7. make payments per Section 6.

---

## 6. Pricing and Payment

Per Commercial Quote **{{CQ_REF}}**, incorporated by reference.

| Milestone | Amount ({{CURRENCY}}) | Trigger |
|-----------|----------------------|---------|
| **Advance** | **{{ADVANCE_AMOUNT}}** | Signature of this Agreement or receipt of client PO |
| **[Milestone — if applicable]** | **{{MILESTONE_AMOUNT}}** | {{MILESTONE_TRIGGER}} |
| **Final** | **{{FINAL_AMOUNT}}** | FAT accepted in writing by Client |

**Payment terms:** Net 15 days from invoice date, wire transfer in {{CURRENCY}}.
**Late payment:** 1.5% per month on overdue balances.
**Advance:** Non-refundable after project kick-off.

---

## 7. Change Management

All scope changes follow the MATESTAIN MOC process. Post-FAT changes require written client authorization without exception.

---

## 8. Intellectual Property

MATESTAIN retains all rights to its proprietary base templates and common modules ("MATESTAIN IP"), licensed to Client for use in the specific machine under this Agreement.

Client owns the project-specific application logic developed exclusively for Client's machine ("Client IP"), upon receipt of final payment.

---

## 9. Confidentiality

If an NDA has been signed ({{NDA_REF}}), those terms govern. Otherwise, each Party agrees to maintain strict confidentiality of the other's information for the duration of this Agreement and three (3) years thereafter.

---

## 10. Limitation of Liability

MATESTAIN's total liability shall not exceed the **total fees paid by Client under this Agreement** in the twelve (12) months preceding the claim. MATESTAIN is not liable for indirect, consequential, or loss-of-profit damages. MATESTAIN accepts no liability for hardware failures, third-party software faults, or defects resulting from operation outside the paper design parameters.

---

## 11. Warranties

Software warranty: Deliverables will perform materially as described in {{TO_REF}} for **twelve (12) months** from FAT acceptance. MATESTAIN will correct documented defects via remote support at no charge. Exclusions: modifications by third parties, hardware failures, operation outside design parameters.

---

## 12. Export Compliance

Both Parties represent they are not subject to sanctions or export restrictions that would prohibit performance of this Agreement, and will comply with all applicable export control laws.

---

## 13. Force Majeure

Neither Party is liable for delays caused by events beyond its reasonable control. If such an event continues for sixty (60) days, either Party may terminate with written notice; MATESTAIN shall invoice pro-rata for work completed.

---

## 14. Termination

**Convenience:** Either Party may terminate on thirty (30) days written notice. MATESTAIN invoices for work completed. Advance is non-refundable once kick-off occurred.

**Cause:** Either Party may terminate immediately if the other materially breaches and fails to cure within fifteen (15) business days of written notice.

---

## 15. Governing Law and Dispute Resolution

Governed by the laws of **{{GOVERNING_LAW}}**. Disputes resolved by ICC arbitration (one arbitrator, English language, seat: [to be agreed]) if not resolved in 30 days.

---

## 16. General Provisions

Entire agreement (with {{TO_REF}}, {{CQ_REF}}, any NDA). Written amendments only. Independent contractor relationship. Electronic signatures valid.

---

## 17. Signatures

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
