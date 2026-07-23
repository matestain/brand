---
doc_type: "Technical Offer — Software & Field"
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
| **Package** | Software & Field (Software Development + Commissioning) |
| **Platform** | {{PLATFORM}} |

</div>

# Technical Offer — Software & Field

---

## 1. Project Context and Objectives

{{PROJECT_NAME}} requires automation software development and system commissioning. The control hardware architecture is already specified or will be provided by the client or client's engineering team. MATESTAIN's **Software & Field** package covers PLC/HMI/robot software development from scratch and full commissioning through remote sign-off.

**Project background:**
{{PROJECT_CONTEXT}}

**Key objectives:**
- {{OBJECTIVE_1}}
- {{OBJECTIVE_2}}
- {{OBJECTIVE_3}}

> This Technical Offer defines the scope of work, deliverables, and technical approach. Commercial terms are defined in the accompanying Commercial Quote (CQ).

---

## 2. Scope of Work

### 2.1 Software Development

MATESTAIN will develop, test, and document all control software from scratch using its standard project template library.

**PLC Programming ({{PLATFORM}}):**
- Modular program structure per MATESTAIN naming and project-structure standards
- Sequence control (PackML-compliant where applicable)
- Motion/drive control (if applicable per project scope)
- Safety F-program (if PLd safety scope is confirmed in paper design)
- Alarm management — all alarms registered in Alarm Register prior to implementation
- Recipe/parameter management
- OPC-UA server configuration (Sign & Encrypt; anonymous access disabled)
- Remote diagnostic routines

**HMI Development:**
- Screen hierarchy per MATESTAIN HMI/SCADA standard (ISA-101 semantic layer)
- Role-based access control (Viewer / Operator / Supervisor / Engineer / Admin)
- Alarm display, acknowledge, and audit trail
- Recipe and parameter screens
- Trend display (if project scope includes ≥L2 HMI)

**Robot Programming (if applicable):**
- KUKA KRL / Yaskawa INFORM programming
- Robot–PLC interface via PROFINET/EtherNet/IP
- Safety gate, E-stop, and speed-override interface
- Point data and program backup procedure

> **Hardware precondition:** Control hardware (PLC, HMI, drives, safety relays or F-CPU) must be fully procured, installed, and wired before commissioning can begin. MATESTAIN accepts the hardware specification provided by the client's engineering team. If hardware changes are required after paper design sign-off, an MOC will be initiated.

**Out of scope — Software Development:** SCADA/historian; ERP/MES integration; legacy software migration without source access; any hardware procurement.

### 2.2 Field Commissioning

**Primary delivery: Remote Commissioning** — MATESTAIN will commission the system remotely via approved VPN tunnel.

**Remote commissioning scope:**
- I/O checkout (digital and analog, with local technician confirming physical signals)
- Network validation (PROFINET/EtherNet/IP diagnostics)
- Sequence functional testing (all modes, all interlocks, all E-stops)
- Alarm injection and verification against Alarm Register
- Recipe testing and validation
- HMI user role validation
- Performance validation (cycle time, scan time, HMI response)
- Remote FAT sign-off with client

> **Onsite commissioning:** If physical presence is required for any phase, onsite commissioning is quoted as a **separate project** at the MATESTAIN day rate. This Technical Offer covers remote delivery only.

---

## 3. Out of Scope

| Item | Notes |
|------|-------|
| Control hardware selection and BOM | Hardware is client-provided or client-specified |
| Mechanical and structural engineering | Client responsibility |
| Electrical panel design and construction | Client or electrical partner responsibility |
| Local permits and certifications | Client responsibility |
| Instrumentation calibration | Client or certified lab |
| Network infrastructure installation | Client or electrical partner |
| Onsite commissioning | Quoted separately if required |
| SCADA / historian / ERP integration | Quoted separately |
| After-sales support beyond warranty | Quoted separately |

---

## 4. Technical Approach and Methodology

### 4.1 Development Workflow

1. **Paper Design** — functional design document (sequence diagrams, I/O allocation, alarm register draft, safety architecture review) completed and client-approved before any code is written.
2. **Offline Development** — PLC/HMI/robot programs developed in simulation.
3. **Internal FAT** — functional test against the commissioning checklist.
4. **Remote FAT** — live test with client team via VPN. Client sign-off required before invoicing the milestone payment.
5. **Delivery Package** — version-tagged archive with all code, exports, and documentation.

### 4.2 Version Control

Private Git repository under MATESTAIN GitHub (`cc####-{{CLIENT_CODE}}`). Client receives read access.

| Tag | Meaning |
|-----|---------|
| `v0.x.0` | Pre-FAT development |
| `v1.0.0` | FAT passed |
| `v1.0.x` | Post-FAT patches |
| `v1.x.0` | Post-commissioning additions (MOC required) |

### 4.3 Change Management

All scope changes follow the MATESTAIN MOC process. Post-FAT changes require written client authorization without exception.

---

## 5. Remote Access and Cybersecurity

- All remote connections via **VPN tunnel exclusively**.
- **Approved VPN devices:** Secomea SiteManager (default), Cisco IR1101, Tosibox Lock, Ewon (conditional).
- **OPC-UA:** Sign & Encrypt mandatory; anonymous access permanently disabled.
- **Network security level:** IEC 62443 **SL1** minimum; **SL2** for internet-connected machines.

**Client obligation:** Provide stable internet (≥10 Mbps upload) and install VPN device before commissioning sessions begin.

---

## 6. Deliverables

| Deliverable | Format | Description |
|-------------|--------|-------------|
| PLC program | Platform native + XML/L5X export | Version-tagged, committed to Git |
| HMI project | Platform native | Version-tagged |
| Robot program | Platform native + source | If applicable |
| Alarm Register | Excel | Complete alarm register |
| I/O List | Excel | As-built I/O list matching tag table |
| Tag Cross-Reference | Excel | PLC ↔ HMI ↔ Robot ↔ OPC-UA mapping |
| Network Topology | Excel | All devices, IPs, MACs |
| Commissioning Log | Excel | I/O checkout, test results, sign-offs |
| Cybersecurity Handover | Markdown | IEC 62443 compliance summary |
| Delivery Package | Versioned ZIP | Complete archive |
| README and CHANGELOG | Markdown | In project Git repository |

---

## 7. Assumptions and Client Responsibilities

| # | Assumption |
|---|------------|
| A1 | Control hardware (PLC, HMI, drives, safety) is fully procured, installed, and wired before commissioning |
| A2 | Electrical wiring is complete and verified |
| A3 | Client provides stable internet (≥10 Mbps upload) at the installation site |
| A4 | A VPN device is installed before commissioning sessions begin |
| A5 | A local technician with panel access is available during remote sessions |
| A6 | Process data (operating ranges, recipe parameters) is provided before paper design begins |
| A7 | All existing documentation (as-built drawings, P&IDs) is provided at project start |
| A8 | Client designates a single technical point of contact with sign-off authority |

---

## 8. Project Timeline

| Phase | Duration | Milestone |
|-------|----------|-----------|
| Project kick-off and documentation review | 1 week | Paper design started |
| Paper design and client approval | {{PAPER_DESIGN_WEEKS}} weeks | Paper design signed off |
| Offline software development | {{DEV_WEEKS}} weeks | Internal FAT |
| Remote FAT with client | {{FAT_WEEKS}} weeks | Remote FAT signed off |
| Delivery package preparation | 1 week | Final delivery |
| **Total** | **{{TOTAL_WEEKS}} weeks** | **Project closed** |

> Timeline starts on receipt of signed Service Agreement + advance payment + complete documentation from client.

---

## 9. Safety Compliance Statement

MATESTAIN performs a Risk Assessment per ISO 12100 on all projects involving energy-containing machinery. Minimum safety floor: **PLc**.

- Required PL for this project: **{{REQUIRED_PL}}**
- Safety architecture: **{{SAFETY_ARCHITECTURE}}**
- Safety relay or F-CPU (already installed by client): **{{SAFETY_PLATFORM}}**

---

*This document is proprietary and confidential to MATESTAIN and {{CLIENT_NAME}}.*
