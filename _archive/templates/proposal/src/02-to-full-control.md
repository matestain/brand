---
doc_type: "Technical Offer — Full Control"
doc_short: "TO"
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
| **Date** | {{DOC_DATE}} — Valid for {{DOC_VALIDITY}} |
| **Revision** | {{REVISION}} |
| **Project** | {{PROJECT_NAME}} |
| **Client** | {{CLIENT_NAME}} — {{CLIENT_CONTACT}} |
| **Package** | Full Control (Control Engineering + Software Development + Commissioning) |
| **Platform** | {{PLATFORM}} |

</div>

# Technical Offer — Full Control

---

## 1. Project Context and Objectives

{{PROJECT_NAME}} requires a complete automation upgrade covering control architecture specification, control software development, and system commissioning. MATESTAIN's **Full Control** package covers the entire automation scope from hardware selection through software delivery and final commissioning.

**Project background:**
{{PROJECT_CONTEXT}}

**Key objectives:**
- {{OBJECTIVE_1}}
- {{OBJECTIVE_2}}
- {{OBJECTIVE_3}}

> This Technical Offer defines the scope of work, deliverables, and technical approach. Commercial terms are defined in the accompanying Commercial Quote (CQ). Together they constitute the MATESTAIN Proposal Package.

---

## 2. Scope of Work

### 2.1 Control Engineering

MATESTAIN will specify and document the complete control hardware architecture for the project. This includes:

- **PLC architecture:** selection of PLC family, CPU model, I/O modules, power supply, and rack configuration. Documentation of hardware BOM (Appendix A).
- **Safety architecture:** determination of required Performance Level (PL) per ISO 13849-1 / SIL per IEC 62061, hardware category selection, and safety circuit topology. Minimum safety floor: **PLc** on all projects; **PLd** for high-energy machinery and robotic cells.
- **HMI architecture:** selection and specification of operator interface (panel type, display size, connectivity, user roles).
- **Network architecture:** IP allocation scheme per MATESTAIN standard, PROFINET/EtherNet/IP device list, VPN remote access device, network lifecycle documentation.
- **Drive and motion:** VFD selection and sizing specification (mechanical data to be provided by client or mechanical contractor).
- **Bill of Materials (BOM):** complete hardware list with manufacturer part numbers, quantities, and unit prices. See Appendix A.

> **Electrical subcontract model for this project:** {{ELECTRICAL_MODEL}}
> *(Options: Integrated — MATESTAIN invoices full scope, 10–15% markup on electrical; or Parallel — client contracts electrical firm directly, MATESTAIN has zero liability on electrical scope.)*

**Out of scope — Control Engineering:** electrical panel design, construction, and IEC/NEC documentation; mechanical engineering; field wiring; cable routing and harnesses; instrumentation calibration certificates.

### 2.2 Software Development

MATESTAIN will develop, test, and document all control software from scratch, using its standard project template library. This includes:

**PLC Programming ({{PLATFORM}}):**
- Modular program structure per MATESTAIN naming and project-structure standards
- Sequence control (PackML-compliant where applicable)
- Motion/drive control (if applicable)
- Safety F-program (if PLd or PLe required)
- Alarm management — all alarms registered in Alarm Register prior to implementation
- Recipe/parameter management
- OPC-UA server configuration (Sign & Encrypt; anonymous access disabled)
- Remote diagnostic routines

**HMI Development:**
- Screen hierarchy per MATESTAIN HMI/SCADA standard (ISA-101 semantic layer)
- Role-based access control (Viewer / Operator / Supervisor / Engineer / Admin)
- Alarm display, acknowledge, and audit trail
- Recipe and parameter screens
- Trend display (if applicable)

**Robot Programming (if applicable):**
- KUKA KRL / Yaskawa INFORM programming
- Robot–PLC interface via PROFINET/EtherNet/IP
- Safety gate, E-stop, and speed-override interface
- Point data and program backup procedure

> **Note:** Fanuc and OMRON are not currently in MATESTAIN's software offering. If the installed robot is Fanuc or OMRON, contact MATESTAIN before proceeding.

**Out of scope — Software Development:** SCADA/historian (quoted separately if required); ERP/MES integration; custom report generation beyond standard alarm/recipe exports; legacy software migration without source access.

### 2.3 Field Commissioning

**Primary delivery: Remote Commissioning** — MATESTAIN will commission the system remotely via approved VPN tunnel. Remote commissioning requires:

- Client-provided stable internet connection at the site (minimum 10 Mbps upload)
- VPN device installed and operational prior to MATESTAIN connection (see Section 5)
- Site supervisor or local technician available during commissioning sessions for physical interventions
- All I/O wiring completed and verified by the electrical contractor before session start

**Remote commissioning scope:**
- I/O checkout (digital and analog, with local technician confirming physical signals)
- Network validation (PROFINET/EtherNet/IP diagnostics)
- Sequence functional testing (all modes, all interlocks, all E-stops)
- Alarm injection and verification against Alarm Register
- Recipe testing
- HMI user role validation
- Performance validation (cycle time, scan time, HMI response)
- Remote FAT sign-off with client

> **Onsite commissioning:** If the project requires physical presence for any phase (I/O checkout, mechanical tuning, safety validation requiring physical access), onsite commissioning is quoted as a **separate project** at the MATESTAIN day rate. This scope covers remote delivery only.

---

## 3. Out of Scope

The following items are explicitly excluded from this offer:

| Item | Notes |
|------|-------|
| Mechanical engineering | Parallel partner model; client responsibility |
| Electrical panel design and construction | Subcontracted; see Section 2.1 |
| Local permits and certifications | Client responsibility in jurisdiction of installation |
| Instrumentation calibration | Calibration certificates by client or certified lab |
| Civil and structural works | Client responsibility |
| Network infrastructure (switches, cabling) | Included in BOM for supply; installation by electrical partner |
| Onsite commissioning | Quoted separately if required |
| SCADA / historian / ERP integration | Quoted separately |
| After-sales support beyond warranty | Quoted separately; see Section 8 |

Any item not listed as In Scope in Section 2 is considered Out of Scope. Scope additions follow the MATESTAIN Management of Change (MOC) process.

---

## 4. Technical Approach and Methodology

### 4.1 Development Workflow

MATESTAIN follows a structured development workflow derived from IEC 62061 and internal standards:

1. **Paper Design** — functional design document (sequence diagrams, I/O allocation, alarm register draft, safety architecture) completed and client-approved before any code is written.
2. **Offline Development** — PLC/HMI/robot programs developed in simulation, against the approved paper design.
3. **Internal FAT** — full functional test in MATESTAIN environment against the commissioning checklist.
4. **Remote FAT** — live test with client team via VPN. Client sign-off required before invoicing the milestone payment.
5. **Delivery Package** — final version-tagged archive with all code, exports, and documentation.

### 4.2 Version Control

All project code and exports are managed in a private Git repository under the MATESTAIN GitHub organization (`cc####-{{CLIENT_CODE}}`). Client receives read access. Version tagging follows the MATESTAIN standard:

| Tag | Meaning |
|-----|---------|
| `v0.x.0` | Pre-FAT development builds |
| `v1.0.0` | FAT passed — frozen for commissioning |
| `v1.0.x` | Post-FAT patches only |
| `v1.x.0` | Post-commissioning additions (new MOC required) |

### 4.3 Change Management

All scope changes after project kick-off follow the MATESTAIN MOC (Management of Change) process:
- **Pre-FAT changes** with commercial impact: written estimate + client approval before implementation
- **Post-FAT changes**: written client authorization required without exception; safety re-evaluation if safety scope is affected

---

## 5. Remote Access and Cybersecurity

MATESTAIN's remote access policy:

- All remote connections via **VPN tunnel exclusively** — no direct port forwarding, no TeamViewer, no AnyDesk.
- **Approved VPN devices:** Secomea SiteManager (default), Cisco IR1101, Tosibox Lock, Ewon (conditional).
- **OPC-UA:** Sign & Encrypt profile mandatory; anonymous access permanently disabled.
- **Network security level:** IEC 62443 **SL1** minimum on all projects; **SL2** for internet-connected machines.

**Client obligation:** Provide a stable internet connection and install the VPN device before commissioning sessions. MATESTAIN provides the VPN device specification; procurement and installation is the client's or the electrical contractor's responsibility (unless the Integrated electrical model is agreed).

---

## 6. Deliverables

Upon project completion, MATESTAIN delivers the following:

| Deliverable | Format | Description |
|-------------|--------|-------------|
| PLC program | Platform native + XML export | Version-tagged, with all exports committed to Git |
| HMI project | Platform native | Version-tagged |
| Robot program | Platform native + KRL/JBI source | If applicable |
| Alarm Register | Excel | Complete register of all implemented alarms |
| I/O List | Excel | Final as-built I/O list matching tag table |
| Tag Cross-Reference | Excel | PLC ↔ HMI ↔ Robot ↔ OPC-UA mapping |
| Network Topology | Excel | All devices, IPs, MACs, PROFINET names |
| Commissioning Log | Excel | I/O checkout records, functional test results, sign-offs |
| Risk Assessment | Excel | Per ISO 12100 / ISO 13849-1 |
| Safety Validation Plan | Excel | If PLd or safety scope applies |
| Network Diagram | PDF | Physical + logical network layout |
| Cybersecurity Handover | Markdown | IEC 62443 compliance summary, credentials procedure |
| Delivery Package | Versioned ZIP | Complete archive per MATESTAIN delivery checklist |
| README and CHANGELOG | Markdown | In the project Git repository |

---

## 7. Assumptions and Client Responsibilities

This offer is based on the following assumptions. If any assumption proves incorrect, MATESTAIN will initiate an MOC with the commercial impact.

| # | Assumption |
|---|------------|
| A1 | All mechanical and structural work is complete before commissioning begins |
| A2 | Electrical panel wiring is complete and verified by the electrical contractor |
| A3 | Client provides stable internet connection (≥10 Mbps upload) at the installation site |
| A4 | A VPN device compatible with MATESTAIN specifications is installed and configured before commissioning |
| A5 | A site supervisor or local technician with access to the panel and machinery is available during remote sessions |
| A6 | Process data (operating pressures, temperatures, flow ranges, recipe parameters) is provided by client before paper design begins |
| A7 | PLC/HMI hardware specified in the BOM (Appendix A) is procured and installed before commissioning |
| A8 | All existing documentation (as-built drawings, P&IDs, existing PLC programs if any) is made available to MATESTAIN at project start |
| A9 | Client designates a single technical point of contact with authority to approve the paper design and sign off commissioning |

---

## 8. Project Timeline

The following timeline is indicative. Actual dates are agreed at project kick-off and documented in `docs/scope.md`.

| Phase | Duration | Milestone |
|-------|----------|-----------|
| Project kick-off and documentation review | 1 week | Paper design started |
| Paper design and client approval | {{PAPER_DESIGN_WEEKS}} weeks | Paper design signed off |
| Offline software development | {{DEV_WEEKS}} weeks | Internal FAT |
| Remote FAT with client | {{FAT_WEEKS}} weeks | Remote FAT signed off |
| Delivery package preparation | 1 week | Final delivery |
| **Total** | **{{TOTAL_WEEKS}} weeks** | **Project closed** |

> Timeline begins on the date MATESTAIN receives: (1) signed Service Agreement, (2) advance payment, and (3) complete project documentation from client.

---

## 9. MATESTAIN Standards Reference

All deliverables conform to the following MATESTAIN engineering standards:

| Standard | Scope |
|----------|-------|
| Naming Conventions | Tag names, block names, file names — English only, SCREAMING_SNAKE_CASE tags |
| Project Structure | Folder layout, file organization |
| Alarm Management | Alarm ID format, domain allocation, severity levels |
| Safety Standard | ISO 13849-1 / IEC 62061, minimum PLc floor |
| Network Standard | IEC 62443 SL1/SL2, IP allocation, VPN-only remote access |
| HMI/SCADA Standard | ISA-101 semantic layer, role-based access, alarm presentation |
| Management of Change | MOC classification and process for all scope changes |
| Version Control | Semantic versioning, Git workflow, delivery checklist |

---

## 10. Safety Compliance Statement

MATESTAIN performs a **Risk Assessment per ISO 12100** on every project involving energy-containing machinery or robotics. The minimum safety floor is **PLc** (IEC EN 13849-1). This offer assumes:

- Required PL for this project: **{{REQUIRED_PL}}** (to be confirmed during paper design)
- Safety architecture: **{{SAFETY_ARCHITECTURE}}**
- Safety relay or F-CPU: **{{SAFETY_PLATFORM}}**

If the risk assessment during paper design determines a higher PL than assumed, MATESTAIN will initiate an MOC with the commercial and technical impact.

---

## Appendix A — Bill of Materials

*(For Full Control with Integrated electrical model — BOM is included here. For Parallel model, this appendix is provided separately.)*

See attached `BOM-{{CLIENT_CODE}}-{{YEAR}}-{{NNN}}.xlsx` for the complete hardware list.

**BOM Summary:**

| Category | Estimated Cost ({{CURRENCY}}) |
|----------|-------------------------------|
| PLC & Control Hardware | {{BOM_PLC_COST}} |
| Safety Hardware | {{BOM_SAFETY_COST}} |
| HMI & Visualization | {{BOM_HMI_COST}} |
| Network & Communication | {{BOM_NETWORK_COST}} |
| Remote Access (VPN) | {{BOM_VPN_COST}} |
| Software Licenses | {{BOM_LICENSE_COST}} |
| Accessories & Cables (estimate) | {{BOM_ACCESSORIES_COST}} |
| **Total Hardware (estimate)** | **{{BOM_TOTAL_COST}}** |

> Hardware prices are subject to supplier availability and lead times. Final pricing at PO issuance. Prices do not include import duties, local taxes, or shipping.

---

*This document is proprietary and confidential to MATESTAIN and {{CLIENT_NAME}}. It may not be reproduced, disclosed, or used for any purpose other than evaluating the proposed engagement without the prior written consent of MATESTAIN.*
