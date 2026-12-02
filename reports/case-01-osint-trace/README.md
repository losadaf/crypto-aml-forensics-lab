# 🔍 Case 01: Indirect OFAC Sanctions Exposure & Mixer Obfuscation (OSINT Trace)

> [!IMPORTANT]
> **Auditability Notice:** This case study analyzes a real, publicly documented on-chain obfuscation typology using **OSINT** (Etherscan and OFAC SDN public records). All regulatory assessments align with **Law 10/2010 (Spain)**, **Regulation (EU) 2023/1113 (TFR)**, and **FATF Recommendation 15**.

---

## 1. Case Metadata

| Field | Entry |
| :--- | :--- |
| **Case ID** | `CASE-2026-001` |
| **Date of Analysis** | `2026-12-02` |
| **Analyst** | `Federico Losada Facente (GRC & AML Specialist)` |
| **Trigger / Alert Type** | `KYT Indirect Sanctions Exposure (2-Hop) + Mixer Interaction` |
| **Blockchain / Asset** | `Ethereum (ETH)` |
| **Target Address (Simulated CASP Deposit)** | `[VERIFICAR_EN_ETHERSCAN: 0x...]` |
| **OSINT Tools Used** | `Etherscan.io, OFAC SDN List, Breadcrumbs (Public Graph)` |

---

## 2. Executive Summary & Preliminary Risk Rating

- **Preliminary Risk Score:** 🔴 **CRITICAL (9.5 / 10)**
- **Summary of Findings:** An inbound deposit to a simulated CASP hot wallet triggered a KYT alert due to **2-hop indirect exposure** to an **OFAC-sanctioned Lazarus Group address**. On-chain OSINT tracing confirms funds were routed through **Tornado Cash** (sanctioned smart contract) and subsequently bridged/split across unhosted wallets before reaching the target deposit address, demonstrating intentional obfuscation.

---

## 3. On-Chain Trace & Transaction Flow

```mermaid
flowchart LR
    A["OFAC Sanctioned Entity\n(Lazarus Group / Exploit Wallet)"] -->|"Hop 1: Deposit to Mixer\n[TxHash]"| B["Tornado Cash Router\n(OFAC Sanctioned Contract)"]
    B -->|"Hop 2: Withdrawal\n[TxHash]"| C["Intermediary Unhosted Wallet\n(0x...)"]
    C -->|"Hop 3: Inbound Deposit\n[TxHash]"| D["Target CASP Deposit Address\n(Alert Triggered)"]
```

### Transaction detail

| Hop | Timestamp (UTC) | From | To | Asset & Amount | TxHash (Verifiable) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `[YYYY-MM-DD HH:MM]` | OFAC Sanctioned Wallet | Tornado Cash | `[Amount ETH]` | `[VERIFICAR_EN_ETHERSCAN]` |
| 2 | `[YYYY-MM-DD HH:MM]` | Tornado Cash | Intermediary Wallet | `[Amount ETH]` | `[VERIFICAR_EN_ETHERSCAN]` |
| 3 | `[YYYY-MM-DD HH:MM]` | Intermediary Wallet | Target Deposit | `[Amount ETH]` | `[VERIFICAR_EN_ETHERSCAN]` |

---

## 4. Regulatory & Typology Assessment

- **Applicable Frameworks:**
  - **OFAC & EU Sanctions:** Zero-tolerance exposure to designated cyber-threat actors and sanctioned mixing protocols.
  - **Law 10/2010 (Art. 18) & SEPBLAC:** Mandatory Suspicious Transaction Report (STR / Comunicación por Indicio) upon detecting deliberate obfuscation of illicit proceeds.
  - **Regulation (EU) 2023/1113 (TFR):** Unhosted wallet transfer exceeding EUR 1,000 requiring ownership verification and enhanced due diligence (EDD).
- **Identified Red Flags:**
  - [x] Indirect interaction (2-hop) with OFAC-sanctioned entity
  - [x] Use of privacy-enhancing / mixer protocol (Tornado Cash)
  - [x] Unverified self-hosted wallet (> EUR 1,000)
  - [ ] Dusting attack / false positive indicators (Ruled out due to material volume)

---

## 5. Limitations & OSINT Caveats

- **Off-Chain Attribution:** Public block explorers do not provide off-chain KYC records of the intermediary wallet holder.
- **Mixer Anonymity Set:** Tornado Cash breaks deterministic linkability between deposit and withdrawal unless timing, gas-price correlation, or amount-matching heuristics are applied.

---

## 6. MLRO Decision & Next Steps

- **Recommended Action:** `[x] Freeze & File STR (SEPBLAC)` (Do not credit/release funds; preserve on-chain evidence).
- **Reviewer Sign-Off:** Pending MLRO Review.

---

## 7. References

<!-- TODO: Insertar enlaces públicos verificables (Etherscan, OFAC SDN) cuando se fijen direcciones y hashes reales -->

---

*Part of the [Crypto AML Forensics Lab](../../README.md) · template: [KYT Forensic Investigation Report](../../templates/forensic-report-template.md) · methodology: [RBA & KYT framework](../../methodology/rba-kyt-framework.md)*
