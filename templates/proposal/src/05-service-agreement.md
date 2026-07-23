---
doc_type: "Service Agreement"
doc_short: "SA"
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
| **Technical Offer** | {{TO_REF}} |
| **Commercial Quote** | {{CQ_REF}} |
| **NDA** | {{NDA_REF}} |
| **Date** | {{DOC_DATE}} |
| **Revision** | {{REVISION}} |
| **Project** | {{PROJECT_NAME}} |
| **Package** | {{SERVICE_PACKAGE}} |

# Service Agreement — {{SERVICE_PACKAGE}}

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

Each individually a "Party" and collectively the "Parties."

---

## 2. Definitions

| Term | Meaning |
|---|---|
| "Agreement" | This Service Agreement together with Technical Offer {{TO_REF}}, Commercial Quote {{CQ_REF}}, and any applicable NDA |
| "Services" | The services described in Technical Offer {{TO_REF}} and summarized in Section 3 of this Agreement |
| "Deliverables" | All items listed in the Deliverables section of Technical Offer {{TO_REF}} |
{% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}
| "FAT" | Factory Acceptance Test — remote functional validation session with the client, closing SU-02 |
| "SAT" | Site Acceptance Test — onsite or remote handover sign-off, closing SU-01 |
| "Paper Design" | Functional design document approved by client before software development begins |
| "MOC" | Management of Change — MATESTAIN process for evaluating and approving scope changes |
{% elif SERVICE_PACKAGE == "Field Services" %}
| "SAT" | Site Acceptance Test — handover sign-off document closing SU-01 |
| "MOC" | Management of Change — MATESTAIN process for evaluating scope changes |
{% elif SERVICE_PACKAGE == "Technical Services" %}
| "Deliverable" | The specific output defined in Section 3 and Technical Offer {{TO_REF}} |
{% elif SERVICE_PACKAGE == "Remote Support" %}
| "Incident" | A discrete support request initiated by client via agreed channel |
| "Retainer Period" | One calendar month of retainer service |
{% elif SERVICE_PACKAGE == "Field Support" %}
| "Deployment" | An onsite intervention by MATESTAIN personnel at client's facility |
| "Fault Report" | Written document delivered within 5 business days of demobilization |
{% endif %}
| "MATESTAIN IP" | All base program templates, reusable function blocks, libraries, architectural patterns, coding standards, and tooling owned by MATESTAIN |
| "Confidential Information" | As defined in NDA {{NDA_REF}}, or Section 9 of this Agreement if no NDA is in force |
| "Day Rate" | MATESTAIN's applicable regional day rate per Commercial Quote {{CQ_REF}} |

---

## 3. Services

MATESTAIN agrees to provide the Services as described in Technical Offer **{{TO_REF}}**, incorporated by reference. The Services include:

{% if SERVICE_PACKAGE == "Full Control" %}
- **Control Engineering (SU-03):** hardware architecture specification,
  safety architecture (minimum **{{REQUIRED_PL}}**), BOM preparation,
  and network design
- **Software Development (SU-02):** PLC{% if HAS_ROBOT %}, robot,{% endif %}
  and HMI programming per MATESTAIN engineering standards, from scratch
  using MATESTAIN base program templates
- **Field Commissioning (SU-01):** system startup, functional testing,
  and SAT sign-off via
  {% if COMMISSIONING_MODE == "Remote" %}approved VPN connection
  {% else %}onsite deployment to {{REGION}}{% endif %}

{% elif SERVICE_PACKAGE == "Software & Field" %}
- **Software Development (SU-02):** PLC{% if HAS_ROBOT %}, robot,{% endif %}
  and HMI programming per MATESTAIN engineering standards, from scratch
  using MATESTAIN base program templates. Hardware is provided by Client.
- **Field Commissioning (SU-01):** system startup, functional testing,
  and SAT sign-off via
  {% if COMMISSIONING_MODE == "Remote" %}approved VPN connection
  {% else %}onsite deployment to {{REGION}}{% endif %}

{% elif SERVICE_PACKAGE == "Field Services" %}
- **Field Commissioning (SU-01):** system startup, functional testing,
  and SAT sign-off via
  {% if COMMISSIONING_MODE == "Remote" %}approved VPN connection
  {% else %}onsite deployment to {{REGION}}{% endif %}.
  Control hardware and software are provided by Client.
  MATESTAIN accepts the existing program as-found and takes no liability
  for defects in software not developed by MATESTAIN.

{% elif SERVICE_PACKAGE == "Technical Services" %}
- **Technical Hours — T&M (SU-04):** {{OBJECTIVE_1}}.
  No MATESTAIN base program templates or standard machine-type IP are
  applied under this scope.
  Maximum hours: {{COMMISSIONING_DAYS}}h.
  Acceptance criteria: {{SU04_TRIGGER}}.

{% elif SERVICE_PACKAGE == "Remote Support" %}
- **Remote Support (SU-05):** remote diagnostic and programming assistance
  for the system(s) identified in Technical Offer {{TO_REF}}, delivered
  exclusively via approved VPN connection.
  Service mode: {% if PAYMENT_SCHEDULE == "Simple" %}T&M
  {% else %}retainer ({{RETAINER_HOURS_MONTHLY}}h/month){% endif %}.

{% elif SERVICE_PACKAGE == "Field Support" %}
- **Field Support (SU-06):** reactive onsite intervention for fault
  investigation and system restoration at client's facility in {{REGION}}.
  Day rate: {{DAY_RATE}} {{CURRENCY}}/day
  {% if SU06_REACTIVE %}+ 25% reactive deployment premium (all days){% endif %}.

{% endif %}

{% if COMMISSIONING_MODE == "Remote" and SERVICE_PACKAGE != "Field Support" %}
Services are performed remotely unless otherwise stated in {{TO_REF}}.
{% else %}
Services are performed at client's facility unless otherwise stated in {{TO_REF}}.
{% endif %}

---

## 4. MATESTAIN Obligations

MATESTAIN shall:

1. perform the Services with reasonable skill and care consistent with
   professional industry standards;
2. comply with all applicable MATESTAIN engineering standards referenced
   in Technical Offer {{TO_REF}};
{% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}
3. maintain all project code and documentation in a private Git repository
   accessible to Client (read access);
4. complete and obtain Client sign-off on the Paper Design before
   commencing software development;
{% endif %}
{% if SERVICE_PACKAGE in ["Full Control", "Software & Field",
    "Field Services"] %}
5. document all standby days with cause attribution at time of occurrence;
6. document all overtime hours (>10h/day) with cause attribution;
{% endif %}
7. notify Client promptly of any matter that could materially affect
   timeline, scope, or cost;
8. handle all Client information in accordance with the confidentiality
   obligations in Section 9.

---

## 5. Client Obligations

Client shall:

{% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}
1. provide all required documentation — P&IDs, as-built drawings, existing
   programs (if any), process data — before paper design begins;
2. designate a single technical point of contact with authority to approve
   the Paper Design and sign off FAT and SAT;
3. review and respond to MATESTAIN deliverables within **10 business days**
   of delivery; failure to respond within this window constitutes deemed
   acceptance for non-safety-critical deliverables;
{% endif %}
{% if SERVICE_PACKAGE in ["Full Control", "Software & Field",
    "Field Services"] %}
4. ensure all preconditions listed in Section 4 of Technical Offer {{TO_REF}}
   are met before commissioning begins;
{% if COMMISSIONING_MODE == "Remote" %}
5. provide a stable internet connection (≥10 Mbps upload) and install an
   approved VPN device at the installation site before commissioning sessions;
6. ensure a local technician with physical panel access and operational
   authority is available during all remote commissioning sessions;
{% else %}
5. ensure site access, safety briefing, and required PPE induction are
   arranged before MATESTAIN mobilization;
6. ensure a site supervisor with panel access and operational authority is
   present throughout onsite commissioning;
{% endif %}
7. deliver Alarm Register and I/O List to MATESTAIN at least **5 business
   days** before the first commissioning session;
{% endif %}
{% if SERVICE_PACKAGE == "Remote Support" %}
1. maintain an approved VPN device in operational condition at the covered
   site(s) throughout the retainer period;
2. initiate support requests via the agreed channel (email to
   {{MATESTAIN_EMAIL}});
3. provide accurate fault descriptions and, where available, structured
   fault data (alarm logs, operator reports) at time of request;
{% endif %}
{% if SERVICE_PACKAGE == "Field Support" %}
1. provide accurate fault description and all available structured fault
   data (alarm logs, downtime records, operator observations) before
   MATESTAIN confirms deployment;
2. ensure site access, safety briefing, and required PPE induction are
   arranged before MATESTAIN arrival;
3. ensure a site contact with operational authority is available throughout
   the deployment;
{% endif %}
{% if SERVICE_PACKAGE == "Technical Services" %}
1. provide all documentation required for the engagement as specified in
   Technical Offer {{TO_REF}};
2. designate a technical point of contact with acceptance authority;
3. review and accept the deliverable within **5 business days** of delivery;
{% endif %}
{{CLIENT_OBLIGATIONS_LAST}}. make payments in accordance with Section 6
   of this Agreement.

---

## 6. Pricing and Payment

Commercial terms are defined in Commercial Quote **{{CQ_REF}}**, incorporated by reference.

{% if SERVICE_PACKAGE == "Full Control" %}
**SU-03 — Control Engineering:**

| Milestone | Amount ({{CURRENCY}}) | Trigger |
|---|---|---|
| Advance — 50% | {{SU03_ADVANCE}} | Signature of this Agreement or receipt of client PO |
| Completion — 50% | {{SU03_FINAL}} | {{SU03_TRIGGER}} |

SU-03 completion is a prerequisite for SU-02 start. Timeline delays caused
by client approval are documented and are not MATESTAIN's liability.

**SU-02 — Software Development:**

| Milestone | Amount ({{CURRENCY}}) | Trigger |
|---|---|---|
| Advance — 30% | {{SU02_ADVANCE}} | Signature of this Agreement or receipt of client PO |
| Mid-project — 40% | {{SU02_MID}} | First complete code drop delivered to client for review |
| Completion — 30% | {{SU02_FINAL}} | {{SU02_TRIGGER}} |

FAT sign-off closes SU-02. All subsequent onsite activity is billed under SU-01.

**SU-01 — Field Commissioning:**

| Milestone | Amount ({{CURRENCY}}) | Trigger |
|---|---|---|
| Mobilization advance — 30% | {{SU01_ADVANCE}} | Signature of this Agreement or receipt of client PO |
| Weekly invoicing | Actuals | Days worked × day rate, invoiced weekly |
| Final settlement | Reconciliation | Within 7 days of demobilization |

{% elif SERVICE_PACKAGE == "Software & Field" %}
**SU-02 — Software Development:**

| Milestone | Amount ({{CURRENCY}}) | Trigger |
|---|---|---|
| Advance — 30% | {{SU02_ADVANCE}} | Signature of this Agreement or receipt of client PO |
| Mid-project — 40% | {{SU02_MID}} | First complete code drop delivered to client for review |
| Completion — 30% | {{SU02_FINAL}} | {{SU02_TRIGGER}} |

FAT sign-off closes SU-02. All subsequent onsite activity is billed under SU-01.

**SU-01 — Field Commissioning:**

| Milestone | Amount ({{CURRENCY}}) | Trigger |
|---|---|---|
| Mobilization advance — 30% | {{SU01_ADVANCE}} | Signature of this Agreement or receipt of client PO |
| Weekly invoicing | Actuals | Days worked × day rate, invoiced weekly |
| Final settlement | Reconciliation | Within 7 days of demobilization |

{% elif SERVICE_PACKAGE == "Field Services" %}
**SU-01 — Field Commissioning:**

| Milestone | Amount ({{CURRENCY}}) | Trigger |
|---|---|---|
| Mobilization advance — 30% | {{ADVANCE_AMOUNT}} | Signature of this Agreement or receipt of client PO |
| Weekly invoicing | Actuals | Days worked × day rate, invoiced weekly |
| Final settlement | Reconciliation | Within 7 days of demobilization |

{% elif SERVICE_PACKAGE == "Technical Services" %}
**SU-04 — Technical Hours:**

| Milestone | Amount ({{CURRENCY}}) | Trigger |
|---|---|---|
| Advance — 50% | {{ADVANCE_AMOUNT}} | Signature of this Agreement or receipt of client PO |
| Completion — 50% | {{FINAL_AMOUNT}} | {{SU04_TRIGGER}} |

{% elif SERVICE_PACKAGE == "Remote Support" %}
**SU-05 — Remote Support:**

{% if PAYMENT_SCHEDULE == "Simple" %}
T&M: invoiced within 5 business days of incident close.
Rate: {{CURRENCY}} {{UNIT_PRICE_1}}/h. Minimum: 1h per incident.
{% else %}
| Item | Amount ({{CURRENCY}}) | Trigger |
|---|---|---|
| Monthly retainer | {{TOTAL_AMOUNT}} | Monthly in advance. First invoice on signature. |

Unused hours expire end of calendar month. Loyalty credit: 10% applied automatically to next invoice if zero hours were consumed in prior month.
{% endif %}

{% elif SERVICE_PACKAGE == "Field Support" %}
**SU-06 — Field Support:**

| Milestone | Amount ({{CURRENCY}}) | Trigger |
|---|---|---|
| Mobilization advance — 30% | {{ADVANCE_AMOUNT}} | Deployment confirmed — before travel begins |
| Final settlement | Reconciliation | Within 7 days of demobilization |

{% endif %}

**Standby policy{% if SERVICE_PACKAGE in ["Full Control", "Software & Field", "Field Services", "Field Support"] %} (SU-01 / SU-06){% endif %}:**
Standby days caused by client or third-party delays are billed at **100% of the applicable day rate**. Cause is documented at time of occurrence. Standby days that push the engagement beyond the agreed end date are billed as an extension at client's cost — this is not MATESTAIN's liability.

**Overtime policy{% if SERVICE_PACKAGE in ["Full Control", "Software & Field", "Field Services", "Field Support"] %} (SU-01 / SU-06){% endif %}:**
Hours beyond 10h in a single day are billed at **1.25× the applicable hourly rate**. Cause documented. Technician is compensated at flat hourly rate (freelancer model) — the overtime premium accrues to MATESTAIN.

**Payment terms:** Net {{PAYMENT_TERMS_DAYS}} days from invoice date. Wire transfer (SWIFT/IBAN) in {{CURRENCY}}.

**Late payment:** Overdue balances accrue interest at **{{LATE_PAYMENT_RATE}}** from the due date.

**Taxes:** Client is responsible for any withholding taxes required by their jurisdiction. If applicable, client must gross up the payment so MATESTAIN receives the full invoiced net amount.

{% if SERVICE_PACKAGE != "Remote Support" %}
**Advance is non-refundable** after project kick-off, except in cases of MATESTAIN material breach.
{% endif %}

---

## 7. Change Management

{% if SERVICE_PACKAGE in ["Full Control", "Software & Field", "Field Services"] %}
All changes to the agreed scope follow the MATESTAIN MOC process:

- **Pre-FAT changes — engineering only:** implemented with updated documentation.
- **Pre-FAT changes — commercial impact:** MATESTAIN issues a written estimate.
  Client written approval required before implementation. No work performed
  on the change until approved.
- **Post-FAT / post-SAT changes:** written client authorization required
  without exception.
{% if HAS_SAFETY %}
  Safety re-evaluation performed before implementation if safety scope
  is affected.
{% endif %}
- **Unit removal mid-project:** partial completion invoiced at percentage
  of milestone achieved at time of removal. Client assumes responsibility
  for providing equivalent inputs to dependent downstream units. Timeline
  impact documented and signed — not MATESTAIN's liability.

No verbal change authorizations accepted. MATESTAIN reserves the right to pause work on unapproved changes.

{% elif SERVICE_PACKAGE == "Technical Services" %}
If the engagement evolves beyond the agreed scope or hour cap, MATESTAIN will notify Client and issue a written estimate before proceeding. No additional hours are worked without written client authorization.

If the work evolves into standard SU-02 scope, a contract addendum is required to reclassify the engagement before work continues.

{% elif SERVICE_PACKAGE in ["Remote Support", "Field Support"] %}
Scope additions beyond the agreed service definition require a separate engagement under the appropriate service unit. MATESTAIN will notify Client if a request falls outside the agreed scope before proceeding.
{% endif %}

---

## 8. Intellectual Property

{% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}
**MATESTAIN retains** full copyright and ownership of all MATESTAIN IP — base program templates, reusable function blocks, libraries, architectural patterns, coding standards, and tooling. MATESTAIN IP is licensed — not sold.

**Upon receipt of final payment**, Client receives a **{{LICENSE_TIER}} tier** license to operate the delivered program on the specific machine identified in this Agreement:

{% if LICENSE_TIER == "Operate" %}
**Operate tier:** Compiled/protected program and HMI delivered. Client operators may use the system. No source code access. No modification rights. The license is perpetual and non-transferable.
{% elif LICENSE_TIER == "Maintain" %}
**Maintain tier:** Source code and documentation delivered. Client automation department may modify the delivered program for operational maintenance of this specific machine. The right to redistribute, sublicense, transfer, or use the delivered program as the basis for new development on other machines is not included. The license is perpetual and non-transferable.
{% elif LICENSE_TIER == "Develop" %}
**Develop tier:** Full source code and template structure delivered under a separate Development License Agreement ({{ADD_REF}}). Requires explicit written approval from MATESTAIN. The license is perpetual and non-transferable to the extent defined in the Development License Agreement.
{% endif %}

**New machine type templates** developed for this project become exclusively MATESTAIN IP. The client receives the delivered program under the license terms above. The template itself is not part of the deliverable.

**Client IP:** Project-specific configuration, I/O mapping, and application logic developed exclusively for Client's machine under this Agreement ("Client IP") becomes Client's property upon receipt of final payment, subject to the license terms above.

{% elif SERVICE_PACKAGE == "Field Services" %}
MATESTAIN does not acquire rights to Client's existing PLC/HMI/robot programs. The Commissioning Log and Commissioning Report delivered under this Agreement
are Client's property upon final payment. MATESTAIN retains its proprietary tooling, methodologies, and commissioning frameworks.

{% elif SERVICE_PACKAGE == "Technical Services" %}
No MATESTAIN base program templates or standard machine-type IP are applied under SU-04. The deliverable defined in Section 3 becomes Client's property upon final payment. MATESTAIN retains its general engineering knowledge, methodologies, and tooling.

{% elif SERVICE_PACKAGE in ["Remote Support", "Field Support"] %}
MATESTAIN retains all rights to its proprietary tooling, diagnostic methodologies, and engineering standards applied in delivering the Services. Deliverables (incident reports, fault reports) become Client's property upon payment of the applicable invoice.
{% endif %}

Neither Party may use the other's intellectual property for any purpose beyond the scope of this Agreement without prior written consent.

---

## 9. Confidentiality

{% if NDA_REF %}
The terms of Non-Disclosure Agreement **{{NDA_REF}}** govern the treatment of Confidential Information between the Parties and are incorporated by reference into this Agreement.
{% else %}
In the absence of a separate NDA, each Party agrees to:

1. hold all Confidential Information of the other Party in strict confidence;
2. not disclose Confidential Information to any third party without prior
   written consent;
3. use Confidential Information solely for the purpose of this Agreement;
4. apply the same degree of care as it applies to its own confidential
   information of similar sensitivity, but no less than reasonable care.

These obligations survive termination of this Agreement for **three (3) years**.

Confidential Information includes, without limitation: source code, PLC and robot programs, HMI projects, automation architectures, network configurations, pricing, and any MATESTAIN IP disclosed in the course of the engagement.
{% endif %}

---

## 10. Limitation of Liability

MATESTAIN's total liability to Client under or in connection with this Agreement — whether in contract, tort (including negligence), or otherwise — shall not exceed the **total fees paid by Client to MATESTAIN under this Agreement** in the twelve (12) months preceding the event giving rise to the claim.

MATESTAIN shall not be liable for any:
- loss of revenue, profit, or anticipated savings;
- loss of data or damage to systems caused by third-party software or
  hardware faults;
- indirect, incidental, special, or consequential damages of any kind;
- losses arising from Client's failure to meet its obligations in Section 5;
{% if SERVICE_PACKAGE == "Field Services" %}
- defects in the existing control software or hardware not developed by
  MATESTAIN;
{% endif %}
{% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}
- losses arising from operation of the delivered program outside the
  parameters defined in the Paper Design;
{% endif %}
- losses arising from unauthorized modifications to MATESTAIN deliverables
  by parties other than MATESTAIN.

This limitation does not apply to liability for death or personal injury
caused by MATESTAIN's gross negligence or willful misconduct.

---

## 11. Warranties

{% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}
**Software warranty:** MATESTAIN warrants that the Deliverables will perform materially in accordance with Technical Offer {{TO_REF}} for ** {{WARRANTY_MONTHS}} months** from FAT acceptance ("Warranty Period"). During the Warranty Period, MATESTAIN will correct documented defects via remote support at no additional charge.

**Warranty exclusions:** Defects caused by:
- modifications to Deliverables by parties other than MATESTAIN;
- hardware failures, power disturbances, or other external factors;
- operation outside parameters defined in the Paper Design;
- scope changes not performed by MATESTAIN.

{% elif SERVICE_PACKAGE == "Field Services" %}
**Commissioning warranty:** MATESTAIN warrants that commissioning services will be performed with professional skill and care. MATESTAIN provides no warranty on the existing control software or hardware, which are Client's or a third party's responsibility.

{% elif SERVICE_PACKAGE == "Technical Services" %}
**Deliverable warranty:** MATESTAIN warrants that the deliverable defined in Section 3 will meet the acceptance criteria stated in Technical Offer {{TO_REF}}. If the deliverable does not meet the acceptance criteria upon first delivery, MATESTAIN will correct it at no additional charge within a reasonable timeframe agreed with Client.

{% elif SERVICE_PACKAGE == "Remote Support" %}
**Service warranty:** MATESTAIN warrants that remote support services will be performed with professional skill and care. MATESTAIN provides no guarantee of specific resolution times. Preferred scheduling priority for SU-06 is not an SLA and does not guarantee availability or response windows.

{% elif SERVICE_PACKAGE == "Field Support" %}
**Service warranty:** MATESTAIN warrants that field support services will be performed with professional skill and care. MATESTAIN provides no warranty on root causes attributable to hardware failures, third-party software, or conditions outside the scope of the delivered fault report.

{% endif %}

**No implied warranties:** Except as stated above, MATESTAIN provides the Services and Deliverables on an "as-is" basis and expressly disclaims all implied warranties.

---

## 12. Export Compliance

Each Party represents and warrants that it is not subject to any sanctions, export control laws, or trade restrictions that would prohibit it from entering into or performing this Agreement, and will comply with all applicable export control laws and regulations in connection with any information, technology, or services exchanged under this Agreement.

---

## 13. Force Majeure

Neither Party shall be liable for delays or failures in performance resulting from events beyond its reasonable control, including natural disasters, pandemics, war, civil unrest, government actions, or internet outages not attributable to the affected Party.

The affected Party shall notify the other promptly and take reasonable steps to mitigate the impact. If a force majeure event continues for more than **sixty (60) days**, either Party may terminate this Agreement by written notice without penalty, subject to pro-rata payment for work completed to the date of termination.

---

## 14. Termination

**Termination for convenience:** Either Party may terminate this Agreement upon **thirty (30) days** written notice. MATESTAIN shall invoice for all work completed and reasonable costs incurred to the termination date.
{% if SERVICE_PACKAGE != "Remote Support" %}
The advance payment is non-refundable once project kick-off has occurred.
{% endif %}

**Termination for cause:** Either Party may terminate immediately upon written notice if the other Party materially breaches this Agreement and fails to cure the breach within **fifteen (15) business days** of written notice of the breach.

Upon termination, Client shall receive all Deliverables completed to date. MATESTAIN shall retain ownership of all work in progress until all outstanding invoices are settled in full.

---

## 15. Governing Law and Dispute Resolution

This Agreement shall be governed by and construed in accordance with the laws of **{{GOVERNING_LAW}}**, without regard to its conflict of laws principles.

Any dispute arising out of or in connection with this Agreement that the Parties cannot resolve through good-faith negotiation within **thirty (30) days** of written notice shall be finally settled by binding arbitration under the **{{ARBITRATION_RULES}}**, by one arbitrator appointed in accordance with said Rules. The seat of arbitration shall be **{{ARBITRATION_SEAT}}**. The language of the arbitration shall be **{{ARBITRATION_LANGUAGE}}**.

---

## 16. General Provisions

1. **Entire Agreement.** This Agreement, together with Technical Offer
   {{TO_REF}}, Commercial Quote {{CQ_REF}}, and NDA {{NDA_REF}} (if
   applicable), constitutes the entire agreement between the Parties and
   supersedes all prior agreements relating to its subject matter.
2. **Amendments.** Any amendment must be in writing and signed by
   authorized representatives of both Parties.
3. **Severability.** If any provision is held invalid or unenforceable,
   the remaining provisions continue in full force.
4. **Waiver.** No failure or delay in exercising any right under this
   Agreement operates as a waiver of that right.
5. **Notices.** Notices shall be in writing and sent by email to the
   addresses provided by each Party at project kick-off. Email is deemed
   received on the next business day.
6. **Counterparts.** This Agreement may be signed in counterparts.
   Electronic signatures are valid and binding.
7. **Independent Contractor.** MATESTAIN is an independent contractor.
   Nothing in this Agreement creates an employment, partnership, or agency
   relationship between the Parties.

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
*MATESTAIN™ · {{MATESTAIN_ENTITY}} · {{MATESTAIN_ADDRESS}}*