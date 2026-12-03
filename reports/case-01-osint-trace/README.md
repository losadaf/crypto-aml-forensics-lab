# 🔍 Case 01: Indirect OFAC Sanctions Exposure & Mixer Obfuscation (OSINT Trace)

> [!IMPORTANT]
> **Auditability Notice — read this first.** This case is a **KYT detection model**, not an
> observed end-to-end fund flow. **The origin is real and verified on-chain** (transaction 1
> below, from the OFAC-designated Ronin/Lazarus exploiter). **Every subsequent hop is
> constructed** to demonstrate how a CASP's monitoring system would score and escalate such
> an exposure. Observed and modelled elements are labelled separately throughout.
>
> All regulatory assessments align with **Law 10/2010 (Spain)**, **Regulation (EU) 2023/1113
> (TFR)**, and **FATF Recommendation 15**.

---

## 1. Case Metadata

| Field | Entry |
| :--- | :--- |
| **Case ID** | `CASE-2026-001` |
| **Date of Analysis** | `2026-12-02` |
| **Analyst** | `Federico Losada Facente (GRC & AML Specialist)` |
| **Case Type** | `Modelled KYT alert — verified origin + constructed downstream hops` |
| **Exposure Direction** | `Indirect (2-hop) to the CASP — the origin transaction is direct from the OFAC-designated address` |
| **Trigger / Alert Type** | `KYT Indirect Sanctions Exposure (2-Hop) + Mixer Interaction` |
| **Blockchain / Asset** | `Ethereum (ETH)` |
| **Origin Address (OFAC SDN — Lazarus Group / Ronin Exploiter)** | [`0x098B716B8Aaf21512996dC57EB0615e2383E2f96`](https://etherscan.io/address/0x098B716B8Aaf21512996dC57EB0615e2383E2f96) |
| **Reference mixer contract** | [`0x722122dF12D4e14e13Ac3b6895a86e84145b6967`](https://etherscan.io/address/0x722122dF12D4e14e13Ac3b6895a86e84145b6967) — cited as a reference implementation of the mixer class modelled in Hops 2–3. **No transaction in this case touches it.** |
| **Target Address** | `[Simulated CASP Hot Wallet — Hypothetical Inbound Scenario]` |
| **OSINT Tools Used** | `Etherscan.io, OFAC SDN List, Breadcrumbs (Public Graph)` |

---

## 2. Executive Summary & Preliminary Risk Rating

- **Preliminary Risk Score:** 🔴 **CRITICAL (9.5 / 10)**
- **Summary of Findings:** A modelled inbound deposit to a simulated CASP hot wallet triggers a KYT alert due to **2-hop indirect exposure** to an **OFAC-designated Lazarus Group address**. The origin of the exposure is a verified on-chain event (transaction 1: 173,000 WETH, 23 March 2022). The routing through a mixing service and across unhosted wallets is **constructed** to represent how this exposure class typically presents — it is not a traced flow, and it is scored here as the monitoring system would score it.

---

## 3. Fund Flow Model

The model separates what was **observed on-chain** from what was **constructed** to
test detection logic.

```mermaid
flowchart LR
    subgraph OBSERVED["✅ OBSERVED — verified on-chain"]
        A["OFAC-designated entity\nRonin / Lazarus exploiter\n0x098B...2f96"]
    end
    subgraph MODELLED["⚠️ MODELLED — constructed scenario"]
        B["Privacy-enhancing\nmixing service"]
        C["Unidentified\nunhosted wallet"]
        D["CASP deposit address\n(simulated)"]
    end
    A -->|"Tx 1 · 173,000 WETH\n2022-03-23 · verified"| B
    B -.->|"Hop 2 · modelled"| C
    C -.->|"Hop 3 · modelled"| D
    style OBSERVED fill:#1f6feb22,stroke:#1f6feb
    style MODELLED fill:#d2992222,stroke:#d29922
```

### Transaction ledger

| # | Status | Timestamp (UTC) | From | To | Verified detail | TxHash |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | ✅ **Observed** | `2022-03-23 13:29:09` | Ronin exploiter<br/>`0x098B...2f96` | Contract creation | **173,000 WETH** released<br/>block `14,442,835` | [`0xc28fad5e...d0b7`](https://etherscan.io/tx/0xc28fad5e8d5e0ce6a2eaf67b6687be5d58113e16be590824d6cfa1a94467d0b7) |
| 2 | ⚠️ Modelled | — | Mixing service | Unhosted wallet | — | — |
| 3 | ⚠️ Modelled | — | Unhosted wallet | CASP hot wallet | — | — |

> [!NOTE]
> **Only row 1 is a real transaction.** Its facts were read directly from the chain:
> 173,000 WETH, block 14,442,835, 23 March 2022 — the date of the Ronin Bridge exploit.
> Rows 2 and 3 describe the *kind* of path this exposure class typically takes; they are
> not attributed to any real address, and no real counterparty is implied.

<!-- TODO: If a genuine downstream transaction is later traced from this origin, promote the corresponding row from Modelled to Observed with its hash and block number. -->

### Visual analysis

![Case timeline — observed vs modelled](assets/01-timeline.svg)

![Risk score decomposition](assets/02-risk-breakdown.svg)

> [!NOTE]
> Both charts are generated from the ledger above by
> [`scripts/make_charts.py`](scripts/make_charts.py). Re-running the script after any
> change to the ledger regenerates them, so a chart cannot silently disagree with its
> table.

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

- **"Direct" vs "indirect" is not a contradiction.** The exposure **to the CASP is
  indirect (2-hop)**; the **origin transaction is direct** from the OFAC-designated
  address. The score component reads *"OFAC-designated entity at origin (Lazarus)"* for
  that reason: it scores the nature of the origin, not the distance to the reporting
  institution.
- **What is data and what is scenario.** Only transaction 1 is observed. Hops 2 and 3 are a
  constructed path, not a traced one. This is stated deliberately: presenting a modelled
  flow as an observed one would itself be the kind of misstatement a compliance function
  exists to prevent.
- **Off-Chain Attribution:** Public block explorers do not provide off-chain KYC records of
  an unhosted wallet holder, so any attribution beyond the origin is inherently indirect.
- **Mixer Anonymity Set:** Mixing services break deterministic linkability between deposit
  and withdrawal unless timing, gas-price correlation, or amount-matching heuristics are
  applied. A model can *assume* a link; a real investigation must *evidence* it.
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
- [OFAC SDN List](https://sanctionssearch.ofac.treas.gov/)

---

*Part of the [Crypto AML Forensics Lab](../../README.md) · template: [KYT Forensic Investigation Report](../../templates/forensic-report-template.md) · methodology: [RBA & KYT framework](../../methodology/rba-kyt-framework.md)*
