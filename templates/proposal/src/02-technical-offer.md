---
doc_type: "Technical Offer{% if SERVICE_PACKAGE == 'Full Control' %} — Full Control
{%- elif SERVICE_PACKAGE == 'Software & Field' %} — Software & Field
{%- elif SERVICE_PACKAGE == 'Field Services' %} — Field Services
{%- elif SERVICE_PACKAGE == 'Technical Services' %} — Technical Services
{%- elif SERVICE_PACKAGE == 'Remote Support' %} — Remote Support
{%- elif SERVICE_PACKAGE == 'Field Support' %} — Field Support
{%- endif %}"
doc_short: "TO"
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
| **Date** | {{DOC_DATE}} — Valid for {{DOC_VALIDITY}} |
| **Revision** | {{REVISION}} |
| **Project** | {{PROJECT_NAME}} |
| **Client** | {{CLIENT_NAME}} — {{CLIENT_CONTACT}} |
| **Package** | {{SERVICE_PACKAGE}} |
| **Platform** | {{PLATFORM}} |
{% if SERVICE_PACKAGE in ["Full Control", "Software & Field", "Field Services"] %}
| **Commissioning Mode** | {{COMMISSIONING_MODE}} |
{% endif %}

# Technical Offer — {{SERVICE_PACKAGE}}

---

{% if SERVICE_PACKAGE in ["Full Control", "Software & Field", "Field Services"] %}

## 1. Project Context and Objectives

{{PROJECT_CONTEXT}}

**Key objectives:**
- {{OBJECTIVE_1}}
- {{OBJECTIVE_2}}
- {{OBJECTIVE_3}}

> This Technical Offer defines the scope of work, deliverables, and technical approach for **{{SERVICE_PACKAGE}}**.
> Commercial terms are defined in the accompanying Commercial Quote ({{CQ_REF}}). Together they constitute the MATESTAIN Proposal Package for **{{PROJECT_NAME}}**.

---

## 2. Scope of Work

{% if SERVICE_PACKAGE == "Full Control" %}
### 2.1 Control Engineering (SU-03)

MATESTAIN will specify and document the complete control hardware architecture.

**Deliverables:**
- Control architecture document (hardware selection rationale)
- Bill of Materials — PLC, VFD, safety relays/F-CPU, HMI, networking hardware
- I/O list and network topology diagram
- Interface specification for electrical subcontractor
- Hardware handover package for software development phase

**MATESTAIN scope:**
- PLC platform selection ({{PLATFORM}})
- Safety architecture — minimum **{{REQUIRED_PL}}** per ISO 13849-1 / IEC 62061
- Variable Frequency Drive selection and specification
- HMI / SCADA platform recommendation
- Industrial network design (PROFINET / EtherNet/IP / Modbus TCP)

**Electrical partner model for this project: {{ELECTRICAL_MODEL}}**
{% if ELECTRICAL_MODEL == "Integrated" %}
MATESTAIN invoices the full scope including electrical panel work.
The electrical partner is a MATESTAIN subcontractor. MATESTAIN margin on electrical scope: 10–15%. See Appendix A for BOM.
{% else %}
Client contracts the electrical firm directly. MATESTAIN and the electrical firm have separate scopes and invoices. MATESTAIN has zero liability on electrical scope.
{% endif %}

**Out of scope — Control Engineering:** electrical panel layout, busbar sizing, cable routing, circuit breaker curves, load calculations, power factor, full E+E documentation (IEC/NEC/local norms), physical panel construction and testing.

{% endif %}

{% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}
### {% if SERVICE_PACKAGE == "Full Control" %}2.2{% else %}2.1{% endif %} Software Development (SU-02)

MATESTAIN will develop, test, and document all control software from scratch using its standard project template library.

**PLC Programming ({{PLATFORM}}):**
- Modular program structure per MATESTAIN naming and project-structure standards
- Sequence control (PackML-compliant where applicable)
- Motion/drive control (if applicable per project scope)
{% if HAS_SAFETY %}
- Safety F-program — minimum **{{REQUIRED_PL}}** confirmed in paper design
{% endif %}
- Alarm management — all alarms registered in Alarm Register prior to implementation
- Recipe/parameter management
- OPC-UA server configuration (Sign & Encrypt; anonymous access disabled)
- Remote diagnostic routines

**HMI Development:**
- Screen hierarchy per MATESTAIN HMI/SCADA standard (ISA-101 semantic layer)
- Role-based access control (Viewer / Operator / Supervisor / Engineer / Admin)
- Alarm display, acknowledge, and audit trail
- Recipe and parameter screens

{% if HAS_ROBOT %}
**Robot Programming ({{PLATFORM}}):**
- KUKA KRL / Yaskawa INFORM programming
- Robot–PLC interface via PROFINET/EtherNet/IP
- Safety gate, E-stop, and speed-override interface
- Point data and program backup procedure

> ABB, Fanuc and OMRON are not part of the current MATESTAIN offering. If the installed robot is one of the previous, contact MATESTAIN before proceeding.
{% endif %}

**Software delivery license:** Client receives the **{{LICENSE_TIER}} tier** license upon final payment — see Section 8 (Intellectual Property) and Service Agreement {{SA_REF}} for full license terms.

**Out of scope — Software Development:** SCADA/historian; ERP/MES integration; legacy software migration without source access; hardware procurement.

{% endif %}

### {% if SERVICE_PACKAGE == "Full Control" %}2.3{% elif SERVICE_PACKAGE == "Software & Field" %}2.2{% else %}2.1{% endif %} Field Commissioning (SU-01)

{% if COMMISSIONING_MODE == "Remote" %}
**Delivery mode: Remote** — MATESTAIN commissions the system remotely via approved VPN tunnel.

**Remote commissioning scope:**
- I/O checkout — digital and analog channels, confirmed by local technician
- Network validation — PROFINET/EtherNet/IP diagnostics, communication health
- Sequence functional testing — all operating modes, interlocks, E-stop conditions
- Alarm injection and verification against Alarm Register
- Recipe and parameter validation
- HMI user role and navigation validation
- Performance validation — scan time, HMI response, network stability
- Remote SAT sign-off — written acceptance from client site representative

{% else %}
**Delivery mode: Onsite** — MATESTAIN deploys to {{REGION}} for onsite commissioning. Travel, accommodation, and standby conditions per Commercial Quote {{CQ_REF}} and MATESTAIN travel policy.

**Onsite commissioning scope:**
- I/O verification and loop checks
- Sequential startup — safe state → manual mode → automatic mode
- Integration with upstream/downstream systems
- Operator and maintenance training
- Punch list management and close-out
- SAT sign-off — written acceptance from authorized client site representative
{% endif %}

**Post-commissioning supervision:**
{% if SUPERVISION_INCLUDED %}
Included in this scope: **{{SUPERVISION_WEEKS}} week(s)** of post-commissioning production supervision. Beyond {{SUPERVISION_WEEKS}} week(s) requires a new PO or contract addendum at the standard day rate.
{% else %}
Post-commissioning supervision is not included in this scope. If required, it will be quoted separately at the standard day rate.
{% endif %}

---

## 3. Out of Scope

| Item | Notes |
|---|---|
| Mechanical design, fabrication, or installation | Client or mechanical partner responsibility |
{% if SERVICE_PACKAGE == "Full Control" and ELECTRICAL_MODEL == "Parallel" %}
| Electrical panel design and construction | Client contracts electrical firm directly |
{% elif SERVICE_PACKAGE in ["Software & Field", "Field Services"] %}
| Electrical panel design and construction | Client responsibility |
{% endif %}
| Civil or structural engineering | Client responsibility |
| Local permits and certifications | Client responsibility |
| Instrumentation calibration certificates | Client or certified lab |
{% if SERVICE_PACKAGE == "Field Services" %}
| Software development or modification | Quoted separately under SU-02 |
| Control hardware specification | Quoted separately under SU-03 |
{% endif %}
{% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}
| SCADA / historian / ERP integration | Quoted separately |
| Legacy software migration without source access | Quoted separately |
{% endif %}
| Post-SAT support beyond warranty period | Quoted separately — SU-05 or SU-06 |
| Fanuc and OMRON platforms | Not current MATESTAIN offering |

Any item not listed as In Scope in Section 2 is considered Out of Scope.
Scope additions follow the MATESTAIN Management of Change (MOC) process.

---

## 4. Preconditions

Commissioning will not begin until the following conditions are confirmed in writing by the client. Failure to meet any precondition on the agreed start date
constitutes a **standby condition**, billed at **100% of the day rate**.

| # | Precondition |
|---|---|
{% if SERVICE_PACKAGE in ["Software & Field", "Field Services"] %}
| P1 | All I/O wiring is complete and verified by the electrical contractor |
| P2 | PLC/HMI/robot programs are loaded and the system can be powered up safely |
{% endif %}
{% if COMMISSIONING_MODE == "Remote" %}
| P3 | A VPN device (per MATESTAIN specification) is installed and operational |
| P4 | Client provides stable internet connection (≥10 Mbps upload) at the site |
| P5 | A local technician with panel access and authority to operate the machinery is available during all remote sessions |
| P6 | Client-provided Alarm Register and I/O List delivered to MATESTAIN at least 5 business days before first session |
{% else %}
| P3 | Site is accessible and safe for MATESTAIN personnel |
| P4 | All mechanical and structural work is complete |
| P5 | A site supervisor with panel access and operational authority is available throughout commissioning |
| P6 | Alarm Register and I/O List delivered to MATESTAIN at least 5 business days before mobilization |
{% endif %}
| P7 | Risk assessment confirming the machine is safe to energize and operate is available |
{% if SERVICE_PACKAGE == "Full Control" %}
| P8 | Control hardware per BOM (Appendix A) is fully procured and installed |
{% endif %}

---

{% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}
## 5. Technical Approach

### 5.1 Development Workflow

1. **Paper Design** — functional design document (sequence diagrams, I/O
   allocation, alarm register draft{% if HAS_SAFETY %}, safety architecture{% endif %})
   completed and client-approved before any code is written.
2. **Offline Development** — PLC/HMI{% if HAS_ROBOT %}/robot{% endif %} programs
   developed in simulation against the approved paper design.
3. **Internal FAT** — full functional test against the commissioning checklist.
4. **Remote FAT** — live test with client via VPN. Client sign-off required
   before milestone payment is invoiced.
5. **Delivery Package** — version-tagged archive with all code, exports,
   and documentation.

### 5.2 Version Control

All project code and exports are maintained in a private Git repository under the MATESTAIN GitHub organization (`{{REPO}}`). Client receives read access.

| Tag | Meaning |
|---|---|
| `v0.x.0` | Pre-FAT development builds |
| `v1.0.0` | FAT passed — frozen for commissioning |
| `v1.0.x` | Post-FAT patches only |
| `v1.x.0` | Post-commissioning additions (MOC required) |

### 5.3 Change Management

All scope changes after project kick-off follow the MATESTAIN MOC process:

- **Pre-FAT changes (engineering only):** Implemented with updated documentation.
- **Pre-FAT changes (commercial impact):** Written estimate issued. Client written
  approval required before implementation. No work performed until approved.
- **Post-FAT changes:** Written client authorization required without exception.
  {% if HAS_SAFETY %}Safety re-evaluation performed if safety scope is affected.{% endif %}

No verbal change authorizations accepted. MATESTAIN reserves the right to pause work on unapproved changes.

{% endif %}

---

## {% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}6{% else %}5{% endif %}. Remote Access and Cybersecurity

{% if COMMISSIONING_MODE == "Remote" %}
- All remote connections via **VPN tunnel exclusively** — no direct port
  forwarding, no TeamViewer, no AnyDesk, no exceptions.
- **Approved VPN devices:** Secomea SiteManager (default), Cisco IR1101,
  Tosibox Lock, Ewon (conditional — contact MATESTAIN before procurement).
- **OPC-UA (if used):** Sign & Encrypt profile mandatory; anonymous access
  permanently disabled before MATESTAIN connects.
- **Network security level:** IEC 62443 **SL1** minimum on all projects;
  **SL2** for internet-connected machines.

**Client obligation:** Provide stable internet (≥10 Mbps upload) and install the VPN device before commissioning sessions begin. MATESTAIN provides the VPN
device specification; procurement and installation are the client's or electrical contractor's responsibility {% if ELECTRICAL_MODEL == "Integrated" %}(unless included in the Integrated electrical scope).
{% endif %}
{% else %}
Remote access for post-commissioning support (if contracted under SU-05) is always via VPN tunnel exclusively. IEC 62443 SL1 minimum. OPC-UA anonymous access permanently disabled.
{% endif %}

---

## {% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}7{% else %}6{% endif %}. Deliverables

Upon project completion, MATESTAIN delivers the following:

{% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}
**Software deliverables:**

| Deliverable | Format | Notes |
|---|---|---|
| PLC program | Platform native + XML/L5X export | Version-tagged, committed to Git |
| HMI project | Platform native | Version-tagged |
{% if HAS_ROBOT %}
| Robot program | Platform native + KRL/JBI source | Version-tagged |
{% endif %}
| Alarm Register | Excel | Complete register of all implemented alarms |
| I/O List | Excel | Final as-built list matching PLC tag table |
| Tag Cross-Reference | Excel | PLC ↔ HMI{% if HAS_ROBOT %} ↔ Robot{% endif %} ↔ OPC-UA mapping |
| Network Topology | Excel | All devices, IPs, MACs, PROFINET/EtherNet/IP names |
{% if HAS_SAFETY %}
| Risk Assessment | Excel | Per ISO 12100 / ISO 13849-1 |
| Safety Validation Plan | Excel | PLc/PLd verification record |
{% endif %}
| Cybersecurity Handover | Markdown | IEC 62443 compliance summary, credentials procedure |
| README and CHANGELOG | Markdown | In project Git repository |
| Delivery Package | Versioned ZIP | Complete archive per MATESTAIN delivery checklist |
{% endif %}

**Commissioning deliverables:**

| Deliverable | Format | Notes |
|---|---|---|
| Commissioning Log | Excel | I/O checkout records, functional test results, all sign-off sheets |
| Commissioning Report | PDF | Summary of sessions, issues found, resolutions |
| Network Topology (as-found) | Excel | Verified device list, IPs, MACs |
| Cybersecurity Handover | Markdown | IEC 62443 compliance summary, credential procedure |

{% if SERVICE_PACKAGE == "Full Control" and HAS_BOM %}
**Hardware deliverable:**

| Deliverable | Format | Notes |
|---|---|---|
| Bill of Materials | Excel | Final as-ordered BOM with part numbers and prices |
{% endif %}

---

## {% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}8{% else %}7{% endif %}. Intellectual Property

MATESTAIN retains full copyright and ownership of all base program templates, reusable function blocks, libraries, architectural patterns, and coding standards ("MATESTAIN IP").

Upon receipt of final payment, client receives a **{{LICENSE_TIER}} tier** license:

{% if LICENSE_TIER == "Operate" %}
**Operate:** Compiled/protected program and HMI delivered. Client operators may use the system. No source code access. No modification rights.
{% elif LICENSE_TIER == "Maintain" %}
**Maintain:** Source code and documentation delivered. Client automation department may modify for operational maintenance of this specific machine.
Right to redistribute, sublicense, or use as the basis for new development is not included.
{% elif LICENSE_TIER == "Develop" %}
**Develop:** Full source code and template structure delivered under a separate Development License Agreement. Requires explicit written approval from MATESTAIN and a separate development license fee.
{% endif %}

The license is perpetual, non-transferable, and limited to the specific machine or asset identified in this document. New machine type templates developed for
this project become exclusively MATESTAIN IP.

NDA terms per {{NDA_REF}} (if applicable) govern confidentiality of all source code and deliverables.

---

## {% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}9{% else %}8{% endif %}. Assumptions and Client Responsibilities

This offer is based on the following assumptions. If any assumption proves incorrect, MATESTAIN will initiate an MOC with the commercial impact.

| # | Assumption |
|---|---|
{% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}
| A1 | Process data (operating ranges, recipe parameters) provided before paper design begins |
| A2 | All existing documentation (as-built drawings, P&IDs) provided at project start |
| A3 | Client designates a single technical point of contact with sign-off authority |
{% endif %}
{% if SERVICE_PACKAGE in ["Software & Field", "Field Services"] %}
| A4 | Control hardware is fully procured, installed, and wired before commissioning |
| A5 | Electrical wiring is complete and verified by the electrical contractor |
{% endif %}
{% if COMMISSIONING_MODE == "Remote" %}
| A6 | Client provides stable internet (≥10 Mbps upload) at the installation site |
| A7 | VPN device compatible with MATESTAIN specifications is installed before commissioning |
| A8 | Local technician with physical panel access is available during all remote sessions |
{% else %}
| A6 | All mechanical and structural work is complete before MATESTAIN mobilization |
| A7 | Site access, safety briefing, and required PPE induction are arranged by client |
{% endif %}
{% if SERVICE_PACKAGE == "Field Services" %}
| A9 | Existing PLC/HMI/robot programs are functional and load without critical errors |
| A10 | Alarm Register and I/O List are provided by the client |
{% endif %}

---

## {% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}10{% else %}9{% endif %}. Project Timeline

| Phase | Duration | Milestone |
|---|---|---|
{% if SERVICE_PACKAGE == "Full Control" %}
| Control Engineering | {{PAPER_DESIGN_WEEKS}} weeks | Architecture doc + BOM signed off by client |
{% endif %}
{% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}
| Paper Design and client approval | {{PAPER_DESIGN_WEEKS}} weeks | Paper design signed off |
| Offline software development | {{DEV_WEEKS}} weeks | Internal FAT complete |
| Remote FAT with client | {{FAT_WEEKS}} weeks | FAT signed off — SU-02 closed |
{% endif %}
{% if SERVICE_PACKAGE == "Field Services" %}
| Pre-commissioning review | {{REVIEW_DAYS}} days | Review report delivered |
{% endif %}
| Field Commissioning | {{COMMISSIONING_DAYS}} days | All sequences validated |
| Post-commissioning supervision | {{SUPERVISION_WEEKS}} week(s) | Included in scope |
| SAT sign-off | — | SAT signed — SU-01 closed |
| **Total** | **{{TOTAL_WEEKS}} weeks** | **Project closed** |

> Timeline starts on receipt of: (1) signed Service Agreement or client PO, (2) advance payment, (3) complete project documentation from client.

---

{% if HAS_SAFETY %}
## {% if SERVICE_PACKAGE in ["Full Control", "Software & Field"] %}11{% else %}10{% endif %}. Safety Compliance Statement

MATESTAIN performs a Risk Assessment per ISO 12100 on every project involving energy-containing machinery or robotics. The **PLc safety floor** applies to all MATESTAIN engagements without exception.

- Required Performance Level for this project: **{{REQUIRED_PL}}**
- Safety architecture: **{{SAFETY_ARCHITECTURE}}**
- Safety platform: **{{SAFETY_PLATFORM}}**

If the risk assessment during paper design determines a higher PL than stated above, MATESTAIN will initiate an MOC with the commercial and technical impact.

{% endif %}

{% if SERVICE_PACKAGE == "Full Control" and HAS_BOM %}
---

## Appendix A — Bill of Materials

See attached `BOM-{{CLIENT_CODE}}-{{YEAR}}-{{NNN}}.xlsx` for the complete hardware list.

**BOM Summary:**

| Category | Estimated Cost ({{CURRENCY}}) |
|---|---|
| PLC & Control Hardware | {{BOM_PLC_COST}} |
| Safety Hardware | {{BOM_SAFETY_COST}} |
| HMI & Visualization | {{BOM_HMI_COST}} |
| Network & Communication | {{BOM_NETWORK_COST}} |
| Remote Access (VPN) | {{BOM_VPN_COST}} |
| Software Licenses | {{BOM_LICENSE_COST}} |
| Accessories & Cables (estimate) | {{BOM_ACCESSORIES_COST}} |
| **Total Hardware (estimate)** | **{{BOM_TOTAL_COST}}** |

> Hardware prices subject to supplier availability and lead times at PO issuance.
> Prices exclude import duties, local taxes, and shipping.

{% endif %}

{% elif SERVICE_PACKAGE in ["Technical Services", "Remote Support", "Field Support"] %}

## 1. Engagement Context and Objectives

{{PROJECT_CONTEXT}}

**Engagement objectives:**
- {{OBJECTIVE_1}}
- {{OBJECTIVE_2}}
- {{OBJECTIVE_3}}

> This Technical Offer defines the scope, deliverables, and acceptance criteria for this engagement.
> Commercial terms are defined in the accompanying Commercial Quote ({{CQ_REF}}).

---

{% if SERVICE_PACKAGE == "Technical Services" %}
## 2. Scope of Work — Technical Hours (SU-04)

This engagement is delivered under MATESTAIN's **Technical Hours (T&M)** unit. No MATESTAIN base program templates or standard machine-type IP are applied under this scope.

**Platform / system:**
{{PLATFORM}}

**Acceptance criteria:**
{{SU04_ACEPTANCE_CRITERIA}}

**Maximum hours budgeted:** {{COMMISSIONING_DAYS}}h
*(Overage beyond this cap requires written client authorization. MATESTAIN will notify client when 80% of budgeted hours are consumed.)*

---

## 3. Out of Scope

{% for d in OUT_OF_SCOPE_ITEMS %}
* {{d}}
{% endfor %}

Any work that involves MATESTAIN base program templates, standard machine types, or deliverables that fall within SU-01, SU-02, or SU-03 scope. If this engagement evolves into standard scope, a contract addendum is required before work continues.

---

## 4. Client Responsabilities

Work begins only after all prerequisites below are met.

{% for d in CLIENT_PREREQUISITES %}
* {{d}}
{% endfor %}

---

## 5. Deliverables

| Deliverable | Format | Notes |
|---|---|---|
{% for d in SU04_DELIVERABLES %}
| {{d.description}} | {{d.format}} | {{d.notes}} |
{% endfor %}

---

## 6. Timeline

| Phase | Duration | Milestone |
|---|---|---|
| Engagement execution | {{COMMISSIONING_DAYS}}h (estimated) | Deliverable complete |
| Client acceptance | Per agreed criteria | SU-04 closed |

> Timeline starts on receipt of signed Service Agreement or client's PO and advance payment.
> Client prerequisites must be delivered before work begins.
> MATESTAIN targets delivery within 2 weeks of receiving all prerequisites

{% elif SERVICE_PACKAGE == "Remote Support" %}
## 2. Scope of Work — Remote Support (SU-05)

MATESTAIN provides remote technical support for the system(s) identified below via approved VPN connection.

**System(s) covered:**
{{PLATFORM}}

**Service mode:** {{PAYMENT_SCHEDULE}}
{% if PAYMENT_SCHEDULE == "Simple" %}
*(T&M — billed per incident at hourly rate)*
{% else %}
*(Retainer — {{COMMISSIONING_DAYS}}h/month included)*
{% endif %}

**Scope:**
- Remote diagnostics and fault investigation
- Parameter adjustments within the delivered program scope
- Alarm analysis and guidance to on-site maintenance personnel
- Software fault investigation and correction

**Out of scope:** New feature development, scope additions to the original program (requires SU-02), onsite intervention (requires SU-06), support for systems not listed above.

**Remote access:** VPN only. Approved devices per Section 4.

---

## 3. Deliverables

| Deliverable | Format | Notes |
|---|---|---|
| Incident Report | PDF | Per incident — summary, root cause, action taken |
| Monthly Usage Summary | PDF | Retainer only — hours consumed, incidents logged |

---

## 4. Remote Access and Cybersecurity

- VPN tunnel exclusively — no direct port forwarding, no exceptions.
- **Approved VPN devices:** Secomea SiteManager (default), Cisco IR1101,
  Tosibox Lock, Ewon (conditional).
- OPC-UA: Sign & Encrypt mandatory; anonymous access disabled.
- IEC 62443 SL1 minimum.

---

## 5. SU-06 Priority Access

An active SU-05 retainer grants preferred scheduling priority for SU-06 Field Support deployments. This is not a service level agreement — preferred priority does not guarantee a specific response time or availability date. MATESTAIN is a solo operation and cannot commit to guaranteed response windows.

{% elif SERVICE_PACKAGE == "Field Support" %}
## 2. Scope of Work — Field Support (SU-06)

MATESTAIN deploys onsite for reactive fault investigation and system restoration.

**System(s) covered:**
{{PLATFORM}}

**Deployment region:** {{REGION}}

**Day rate:** Regional rate ({{DAY_RATE}} {{CURRENCY}}/day)
{% if SU06_REACTIVE %}
+ **25% reactive deployment premium** applied to all days of this engagement.
{% endif %}

**Scope:**
- Onsite fault diagnosis and root cause identification
- Corrective action and system restoration
- Fault report delivered within 5 business days of demobilization

**Out of scope:** New feature development, systematic software rework (requires SU-02 re-engagement), mechanical or electrical panel work.

**No minimum billable period.** Engagement ends when the fault is resolved and client confirms system is operational.

---

## 3. Fault Information

The quality and completeness of fault information provided by the client at time of call directly affects diagnosis speed and engagement duration. Clients operating condition monitoring tools (Plantwise or equivalent) with structured fault data — alarm logs, downtime records, operator observations — typically achieve faster resolution.

**Reported symptoms:**
{{PROJECT_CONTEXT}}

---

## 4. Deliverables

| Deliverable | Format | Notes |
|---|---|---|
| Fault Report | PDF | Root cause, corrective action, recurrence prevention recommendations |
| Updated Commissioning Log (if applicable) | Excel | If I/O or sequence changes were made |

---

## 5. Timeline

Deployment timing per agreement with client. Mobilization advance (30% of estimated total) due before travel begins.

| Phase | Duration | Milestone |
|---|---|---|
| Mobilization | Per agreement | Advance received, travel booked |
| Onsite intervention | Until fault resolved | System operational confirmed by client |
| Fault report delivery | Within 5 business days | SU-06 closed |

{% endif %}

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

*This document is proprietary and confidential to MATESTAIN and {{CLIENT_NAME}}.
It may not be reproduced, disclosed, or used for any purpose other than evaluating the proposed engagement without prior written consent of MATESTAIN.*

*MATESTAIN™ · {{MATESTAIN_ENTITY}} · {{MATESTAIN_ADDRESS}}*