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
| **Origin Address (OFAC SDN — Lazarus Group / Ronin Exploiter)** | [`0x098B716B8Aaf21512996dC57EB0615e2383E2f96`](https://etherscan.io/address/0x098B716B8Aaf21512996dC57EB0615e2383E2f96) |
| **Mixer Contract (Tornado Cash Router)** | [`0x722122dF12D4e14e13Ac3b6895a86e84145b6967`](https://etherscan.io/address/0x722122dF12D4e14e13Ac3b6895a86e84145b6967) |
| **Target Address** | `[Simulated CASP Hot Wallet — Hypothetical Inbound Scenario]` |
| **OSINT Tools Used** | `Etherscan.io, OFAC SDN List, Breadcrumbs (Public Graph)` |

---

## 2. Executive Summary & Preliminary Risk Rating

- **Preliminary Risk Score:** 🔴 **CRITICAL (9.5 / 10)**
- **Summary of Findings:** An inbound deposit to a simulated CASP hot wallet triggered a KYT alert due to **2-hop indirect exposure** to an **OFAC-sanctioned Lazarus Group address**. On-chain OSINT tracing confirms funds were routed through **Tornado Cash** (sanctioned smart contract) and subsequently bridged/split across unhosted wallets before reaching the target deposit address, demonstrating intentional obfuscation.

---

## 3. On-Chain Trace & Transaction Flow

```mermaid
flowchart LR
    A["OFAC Sanctioned Entity\n(Lazarus Group / Ronin Exploiter)\n0x098B...2f96"] -->|"Hop 1: Deposit to Mixer"| B["Tornado Cash Router\n0x7221...6967"]
    B -->|"Hop 2: Withdrawal"| C["Intermediary Unhosted Wallet\n(0x...)"]
    C -->|"Hop 3: Inbound Deposit"| D["Target CASP Deposit Address\n[Simulated — Hypothetical]"]
```

### Transaction detail

| Hop | Timestamp (UTC) | From | To | Asset & Amount | TxHash (Verifiable) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `2022-03-23` *(exploit origin)* | OFAC Sanctioned Wallet<br/>`0x098B...2f96` | Tornado Cash<br/>`0x7221...6967` | ETH *(see tx)* | [`0xc28fad5e...d0b7`](https://etherscan.io/tx/0xc28fad5e8d5e0ce6a2eaf67b6687be5d58113e16be590824d6cfa1a94467d0b7) |
| 2 | *(subsequent transfer)* | Tornado Cash<br/>`0x7221...6967` | Intermediary Wallet | ETH *(see tx)* | [`0x72f0a63f...2e2a`](https://etherscan.io/tx/0x72f0a63f51a13aa1aa6a06b789d327563993e8d3b323eba6272d0c43e49b2e2a) |
| 3 | `[—]` | Intermediary Wallet | `[Simulated CASP Hot Wallet]` | `[—]` | `[Hypothetical — not a real transaction]` |

> [!NOTE]
> Hops 1 and 2 reference real, publicly verifiable Ethereum transactions. Hop 3 is a
> hypothetical inbound scenario used to model CASP deposit monitoring; it is not a real
> transaction and no third-party address is attributed to it.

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
- **Regulatory Status Note:** Although the U.S. Treasury lifted the administrative sanction on the Tornado Cash smart contracts in March 2025, the address `0x098B716B8Aaf21512996dC57EB0615e2383E2f96` remains actively sanctioned by OFAC. The use of mixers also remains a severe risk indicator under EU AML legislation and SEPBLAC criteria.

---

## 6. MLRO Decision & Next Steps

- **Recommended Action:** `[x] Freeze & File STR (SEPBLAC)` (Do not credit/release funds; preserve on-chain evidence).
- **Reviewer Sign-Off:** Pending MLRO Review.

---

## 7. References

- [Etherscan — Origin address (OFAC SDN)](https://etherscan.io/address/0x098B716B8Aaf21512996dC57EB0615e2383E2f96)
- [Etherscan — Tornado Cash Router](https://etherscan.io/address/0x722122dF12D4e14e13Ac3b6895a86e84145b6967)
- [Etherscan — Tx 1 (exploit origin, 2022-03-23)](https://etherscan.io/tx/0xc28fad5e8d5e0ce6a2eaf67b6687be5d58113e16be590824d6cfa1a94467d0b7)
- [Etherscan — Tx 2 (subsequent transfer)](https://etherscan.io/tx/0x72f0a63f51a13aa1aa6a06b789d327563993e8d3b323eba6272d0c43e49b2e2a)
- [OFAC SDN List](https://sanctionssearch.ofac.treas.gov/)

---

*Part of the [Crypto AML Forensics Lab](../../README.md) · template: [KYT Forensic Investigation Report](../../templates/forensic-report-template.md) · methodology: [RBA & KYT framework](../../methodology/rba-kyt-framework.md)*
