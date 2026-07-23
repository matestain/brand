---
doc_type: "Technical Offer — Field Services"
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
| **Package** | Field Services (Commissioning Only) |
| **Platform** | {{PLATFORM}} |

</div>

# Technical Offer — Field Services

---

## 1. Project Context and Objectives

{{PROJECT_NAME}} requires specialist commissioning support to start up, validate, and hand over an automation system. The control hardware is already installed and the software has been developed by the client's engineering team or a third party. MATESTAIN's **Field Services** package provides commissioning execution, functional testing, and delivery sign-off.

**Project background:**
{{PROJECT_CONTEXT}}

**Key objectives:**
- {{OBJECTIVE_1}}
- {{OBJECTIVE_2}}
- {{OBJECTIVE_3}}

> This Technical Offer covers commissioning scope only. Control engineering and software development are outside this scope.

---

## 2. Scope of Work — Field Commissioning

**Primary delivery: Remote Commissioning** — MATESTAIN will commission the system remotely via approved VPN tunnel.

### 2.1 Pre-Commissioning Review

Before commissioning sessions begin, MATESTAIN will review:
- Existing PLC/HMI/robot program structure and naming (advisory only — no code changes without a separate Software Development scope)
- Alarm register and I/O list provided by client
- Network topology and VPN access configuration

MATESTAIN will flag any identified risks or gaps to the client before proceeding. Code corrections required for commissioning to proceed constitute a scope addition (MOC).

### 2.2 Remote Commissioning Execution

- **I/O checkout:** digital inputs/outputs and analog channels, confirmed by local technician
- **Network validation:** PROFINET/EtherNet/IP device diagnostics, communication health
- **Sequence functional testing:** all operating modes, all interlocks, all E-stop conditions
- **Alarm verification:** functional test of all alarms against the client-provided Alarm Register
- **Recipe and parameter validation:** if applicable
- **HMI user role and navigation validation**
- **Performance validation:** scan time, HMI response, network stability
- **Commissioning Log:** complete I/O checkout records, functional test results, and sign-off sheets
- **Remote FAT sign-off:** written acceptance from client

### 2.3 Delivery Package

MATESTAIN delivers the following at project close:

| Deliverable | Format | Description |
|-------------|--------|-------------|
| Commissioning Log | Excel | I/O checkout, test results, all sign-off sheets |
| Commissioning Report | PDF | Summary of commissioning sessions, issues found, resolutions |
| Network Topology (as-found) | Excel | Verified device list, IPs, MACs, PROFINET names |
| Cybersecurity Handover | Markdown | IEC 62443 compliance summary, credential procedure |

> MATESTAIN does not deliver or modify PLC/HMI/robot source code under the Field Services package. Code corrections identified during commissioning are quoted separately.

---

## 3. Out of Scope

| Item | Notes |
|------|-------|
| Control hardware selection and BOM | Client-provided |
| Software development or modification | Quoted separately; requires separate TO |
| Mechanical and structural engineering | Client responsibility |
| Electrical panel design and construction | Client responsibility |
| Local permits and certifications | Client responsibility |
| Onsite commissioning | Quoted separately if required |
| After-sales support beyond warranty | Quoted separately |

---

## 4. Preconditions for Commissioning

Commissioning sessions will not begin until the following conditions are met and confirmed in writing by the client:

| # | Precondition |
|---|--------------|
| P1 | All I/O wiring is complete and verified by the electrical contractor |
| P2 | PLC/HMI/robot programs are loaded and the system can be powered up safely |
| P3 | A VPN device (per MATESTAIN specification) is installed and operational |
| P4 | Client provides stable internet connection (≥10 Mbps upload) at the site |
| P5 | A local technician with panel access and authority to operate the machinery is available during all remote sessions |
| P6 | The client-provided Alarm Register and I/O List are delivered to MATESTAIN at least 5 business days before the first session |
| P7 | A risk assessment is available confirming the machine is safe to energize and operate remotely |

Failure to meet any precondition on the agreed start date constitutes a **standby condition**. Standby days are billed at **100% of the day rate** per the MATESTAIN travel and standby policy.

---

## 5. Remote Access and Cybersecurity

- All remote connections via **VPN tunnel exclusively** — no direct port forwarding, no TeamViewer, no AnyDesk.
- **Approved VPN devices:** Secomea SiteManager (default), Cisco IR1101, Tosibox Lock, Ewon (conditional).
- **OPC-UA (if used):** Sign & Encrypt mandatory; anonymous access must be disabled before MATESTAIN connects.
- **Network security:** IEC 62443 SL1 minimum.

---

## 6. Project Timeline

| Phase | Duration | Milestone |
|-------|----------|-----------|
| Pre-commissioning review | {{REVIEW_DAYS}} days | Review report delivered |
| Remote commissioning sessions | {{COMMISSIONING_DAYS}} days | All I/O and sequences validated |
| FAT sign-off | 1 day | Remote FAT accepted in writing |
| Commissioning report delivery | 2–3 business days after FAT | Project closed |

> Timeline starts on the agreed commissioning start date, contingent on all preconditions (Section 4) being met.

---

## 7. Assumptions

| # | Assumption |
|---|------------|
| A1 | The existing PLC/HMI/robot programs are functional and load without critical errors |
| A2 | An Alarm Register and I/O List are provided by the client |
| A3 | The machine is mechanically and electrically complete |
| A4 | A local technician with plant authority is available throughout commissioning |
| A5 | All safety circuits are wired and validated by the electrical contractor before commissioning begins |

---

*This document is proprietary and confidential to MATESTAIN and {{CLIENT_NAME}}.*
