# Crypto AML Forensics Lab

> **On-Chain Transaction Monitoring (KYT), OSINT Tracing & Risk-Based Approach (RBA) Case Studies**

![Status](https://img.shields.io/badge/Status-Active%20Lab-blue)
![Domain](https://img.shields.io/badge/Domain-AML%2FCFT%20%7C%20KYT%20%7C%20On--Chain%20OSINT-lightgrey)
![Frameworks](https://img.shields.io/badge/Frameworks-FATF%20%7C%20SEPBLAC%20%7C%20MiCA%20%7C%20TFR-green)
![License](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey)

---

> [!NOTE]
> **Methodological & Legal Disclaimer:** All investigations in this repository are conducted exclusively using **publicly available blockchain data (OSINT)**, open-source block explorers, and public sanctions lists (OFAC, EU). The methodologies mirror institutional KYT frameworks (e.g., Chainalysis, Elliptic, TRM Labs) for educational and portfolio demonstration purposes. Nothing herein constitutes legal advice or an official law enforcement filing.

---

## 🎯 Purpose & Value Proposition

Crypto-Asset Service Providers (CASPs) and FinTechs face strict **AML/CFT** obligations under **Regulation (EU) 2023/1113 (Travel Rule)** and national supervisory frameworks such as **SEPBLAC (Spain)**. Effective Financial Crime Compliance requires bridging regulatory criteria with technical on-chain literacy.

This lab documents:

- **KYT Alert Triage:** How to investigate flagged transactions, trace multi-hop exposure, and separate true illicit typology from false positives.
- **Risk-Based Approach (RBA):** Practical application of direct vs. indirect exposure scoring (sanctioned entities, mixers, cross-chain bridges, and darknet markets).
- **Audit-Ready Reporting:** Standardized forensic templates designed for **MLRO** review and **Suspicious Transaction Report (STR)** decision-making.

---

## 🧭 Forensic Investigation Workflow

```mermaid
flowchart LR
    A["1. Trigger / Alert\n(KYT Threshold / Unhosted Wallet)"] --> B["2. OSINT Data Gathering\n(Block Explorers & Sanctions Lists)"]
    B --> C["3. Typology & Hop Analysis\n(Peel Chains, Mixers, Bridges)"]
    C --> D{"4. RBA Risk Scoring\n(Direct vs. Indirect Exposure)"}
    D -->|Low / False Positive| E["Document Rationale & Close"]
    D -->|High / Severe Risk| F["Escalate to MLRO\n(EDD / Freeze / STR Filing)"]
```

---

## 🧰 OSINT & Analytical Toolkit

| Directory / File | Description | Status |
| :--- | :--- | :--- |
| [`methodology/rba-kyt-framework.md`](methodology/rba-kyt-framework.md) | Risk scoring matrix, hop-distance decay rules, and typology definitions. | 🟢 Complete |
| [`templates/forensic-report-template.md`](templates/forensic-report-template.md) | Standardized, audit-ready KYT investigation report template. | 🟢 Complete |
| [`reports/case-01-osint-trace/`](reports/case-01-osint-trace/) | Case 01: Modelled KYT alert — verified Ronin/Lazarus origin, constructed mixer path, exposure scoring. | 🟢 Complete |

---

## 📚 Regulatory Anchors

- **Regulation (EU) 2023/1113** — Transfer of Funds / Travel Rule
- **Regulation (EU) 2023/1114 (MiCA)** — CASP obligations
- **Law 10/2010** (Spain) — AML/CFT prevention
- **FATF Recommendations** — RBA and virtual asset guidance

<!-- TODO: Insertar análisis regulatorio de los anclajes normativos -->

---

## ⚠️ Ethical Boundaries

> [!WARNING]
> No case identifies natural persons. Addresses remain pseudonymous: attribution to
> individuals requires legal process that this laboratory neither has nor seeks. Any
> reference to sanctioned entities follows official public listings only.

---

## 📄 License

[CC BY 4.0](LICENSE) © 2026 Federico Losada Facente — reuse and adapt with attribution.

---

## 📬 Contact

**Federico Losada Facente** — [LinkedIn](https://linkedin.com/in/losadafacentef) · [GitHub](https://github.com/losadaf)
