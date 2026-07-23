---
doc_type: "Service Agreement — Full Control"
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
| **Package** | Full Control |

</div>

# Service Agreement — Full Control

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
| "Services" | The control engineering, software development, and commissioning services described in the Technical Offer ({{TO_REF}}) |
| "Deliverables" | All items listed in Section 6 of Technical Offer {{TO_REF}} |
| "FAT" | Factory Acceptance Test — the remote functional validation session with the client |
| "Scope" | The agreed work defined in Technical Offer {{TO_REF}} |
| "MOC" | Management of Change — the MATESTAIN process for evaluating and approving scope changes |
| "Day Rate" | MATESTAIN's standard daily rate for field commissioning, as specified in Commercial Quote {{CQ_REF}} |

---

## 3. Services

MATESTAIN agrees to provide the Services as described in Technical Offer **{{TO_REF}}**, which is incorporated by reference into this Agreement and forms an integral part of it. The Services include:

- **Control Engineering:** hardware architecture specification, safety architecture, BOM preparation, and network design
- **Software Development:** PLC, HMI, and robot programming (as applicable) per the MATESTAIN engineering standards
- **Remote Commissioning:** system startup, functional testing, and FAT sign-off via approved VPN connection

Services are performed remotely unless otherwise stated in {{TO_REF}}.

---

## 4. MATESTAIN Obligations

MATESTAIN shall:

1. perform the Services with reasonable skill and care consistent with professional industry standards;
2. comply with all applicable MATESTAIN engineering standards referenced in Technical Offer {{TO_REF}};
3. maintain all project code and documentation in a private Git repository accessible to the Client;
4. provide progress updates as reasonably requested by Client;
5. notify Client promptly of any matter that could materially affect the timeline, scope, or cost;
6. handle all Client information in accordance with applicable confidentiality obligations.

---

## 5. Client Obligations

Client shall:

1. provide MATESTAIN with timely access to all documentation required for the Services (P&IDs, as-built drawings, existing programs, process data);
2. designate a single technical point of contact with authority to approve the paper design and sign the FAT;
3. ensure all preconditions listed in Technical Offer {{TO_REF}} (Section 7 — Assumptions) are met before commissioning begins;
4. provide a stable internet connection (≥10 Mbps upload) and install an approved VPN device at the installation site;
5. ensure a local technician with physical access to the equipment is available during all remote commissioning sessions;
6. review and respond to MATESTAIN deliverables (paper design, FAT sign-off request) within **10 business days** of delivery;
7. make payments in accordance with Section 6 of this Agreement.

---

## 6. Pricing and Payment

Commercial terms are defined in Commercial Quote **{{CQ_REF}}**, incorporated by reference.

**Payment Schedule:**

| Milestone | Amount ({{CURRENCY}}) | Trigger |
|-----------|----------------------|---------|
| **Advance** | **{{ADVANCE_AMOUNT}}** | Signature of this Agreement or receipt of client PO |
| **[Milestone — if applicable]** | **{{MILESTONE_AMOUNT}}** | {{MILESTONE_TRIGGER}} |
| **Final** | **{{FINAL_AMOUNT}}** | FAT accepted in writing by Client |

**Payment terms:** Net 15 days from invoice date. Wire transfer (SWIFT/IBAN) in {{CURRENCY}}.

**Late payment:** Overdue balances accrue interest at 1.5% per month.

**Taxes:** Client is responsible for any withholding taxes required by their jurisdiction. If applicable, client must gross up the payment so MATESTAIN receives the full invoiced net amount.

**Advance is non-refundable** after project kick-off, except in cases of MATESTAIN material breach.

---

## 7. Change Management

All changes to the agreed Scope — whether technical or commercial — follow the MATESTAIN MOC (Management of Change) process:

- **Pre-FAT changes (Engineering only):** MATESTAIN implements with updated documentation.
- **Pre-FAT changes (commercial impact):** MATESTAIN issues a written estimate. Client written approval required before implementation. No work is performed on the change until approved.
- **Post-FAT changes:** Written authorization from Client is required without exception. If safety scope is affected, a safety re-evaluation is performed before implementation. A PO amendment may be required.

No verbal change authorizations will be accepted. MATESTAIN reserves the right to pause work on changes not yet approved.

---

## 8. Intellectual Property

**MATESTAIN retains** all rights to its proprietary base program templates, common modules, standard libraries, tooling, and MATESTAIN engineering standards (collectively, "MATESTAIN IP"). MATESTAIN IP is licensed — not sold — to Client for use in the specific machine covered by this Agreement.

**Client owns** the project-specific configuration, I/O mapping, and application logic developed exclusively for Client's machine under this Agreement ("Client IP"), upon receipt of the final payment.

Neither Party may use the other's intellectual property for any purpose beyond the scope of this Agreement without prior written consent.

---

## 9. Confidentiality

If a Non-Disclosure Agreement has been signed between the Parties ({{NDA_REF}}), the terms of that agreement govern. If no NDA is in force, each Party agrees to hold the other's Confidential Information (as defined in Section 3 of the standard MATESTAIN NDA) in strict confidence for the duration of this Agreement and for three (3) years thereafter.

---

## 10. Limitation of Liability

**MATESTAIN's total liability** to Client under or in connection with this Agreement, whether arising in contract, tort (including negligence), or otherwise, shall not exceed the **total fees paid by Client to MATESTAIN under this Agreement** in the twelve (12) months preceding the event giving rise to the claim.

MATESTAIN shall not be liable for any:
- loss of revenue, profit, or anticipated savings;
- loss of data or damage to systems caused by third-party software or hardware faults;
- indirect, incidental, special, or consequential damages of any kind;
- losses arising from Client's failure to meet obligations in Section 5.

This limitation does not apply to liability for death or personal injury caused by MATESTAIN's gross negligence or willful misconduct.

---

## 11. Warranties

**Software warranty:** MATESTAIN warrants that the Deliverables will perform materially in accordance with the Technical Offer for **twelve (12) months** from the date of FAT acceptance ("Warranty Period"). During the Warranty Period, MATESTAIN will correct documented defects at no additional charge via remote support.

**Warranty exclusions:** Defects caused by:
- modifications to the Deliverables by parties other than MATESTAIN;
- hardware failures, power disturbances, or other external factors;
- operation outside the parameters defined in the paper design;
- scope changes not performed by MATESTAIN.

**No implied warranties:** Except as stated above, MATESTAIN provides the Services and Deliverables on an "as-is" basis and expressly disclaims all implied warranties.

---

## 12. Export Compliance

Each Party represents and warrants that it is not subject to any sanctions, export control laws, or trade restrictions that would prohibit it from entering into or performing this Agreement. The Parties agree to comply with all applicable export control laws and regulations in connection with any information, technology, or services exchanged under this Agreement.

---

## 13. Force Majeure

Neither Party shall be liable for delays or failures in performance resulting from events beyond its reasonable control, including natural disasters, pandemics, war, civil unrest, government actions, or internet outages not attributable to the affected Party. The affected Party shall notify the other promptly and take reasonable steps to mitigate the impact. If a force majeure event continues for more than **sixty (60) days**, either Party may terminate this Agreement by written notice without penalty, subject to pro-rata payment for work completed.

---

## 14. Termination

**Termination for convenience:** Either Party may terminate this Agreement upon **thirty (30) days** written notice. MATESTAIN shall invoice for all work completed and reasonable costs incurred to the termination date. The advance payment is non-refundable once project kick-off has occurred.

**Termination for cause:** Either Party may terminate immediately upon written notice if the other Party materially breaches this Agreement and fails to cure the breach within **fifteen (15) business days** of written notice of the breach.

Upon termination, Client shall receive all Deliverables completed to date. MATESTAIN shall retain ownership of all work in progress until outstanding invoices are settled.

---

## 15. Governing Law and Dispute Resolution

This Agreement shall be governed by and construed in accordance with the laws of **{{GOVERNING_LAW}}**, without regard to its conflict of laws principles.

Disputes not resolved by good-faith negotiation within **thirty (30) days** of written notice shall be submitted to binding arbitration under the ICC Rules of Arbitration, by one arbitrator. Seat: **[Arbitration Seat — to be agreed]**. Language: **English**.

---

## 16. General Provisions

1. **Entire Agreement.** This Agreement, together with Technical Offer {{TO_REF}}, Commercial Quote {{CQ_REF}}, and any applicable NDA, constitutes the entire agreement between the Parties and supersedes all prior agreements.
2. **Amendments.** Any amendment must be in writing and signed by authorized representatives of both Parties.
3. **Severability.** If any provision is held invalid, the remaining provisions remain in full force.
4. **Waiver.** No waiver of any right under this Agreement shall be effective unless in writing.
5. **Notices.** Notices shall be in writing and sent by email to the addresses provided by each Party at project kick-off. Email is deemed received on the next business day.
6. **Counterparts.** This Agreement may be signed in counterparts. Electronic signatures are valid and binding.
7. **Independent Contractor.** MATESTAIN is an independent contractor. Nothing in this Agreement creates an employment, partnership, or agency relationship.

---

## 17. Signatures

IN WITNESS WHEREOF, the Parties have executed this Service Agreement as of the date first written above.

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
