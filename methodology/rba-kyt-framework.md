# Risk-Based Approach (RBA) & KYT Scoring Framework

> [!NOTE]
> **Methodological Scope:** This framework defines the analytical criteria used to evaluate on-chain transaction alerts under a Risk-Based Approach (RBA), aligned with **FATF Recommendations (Rec. 15 & 16)**, **Regulation (EU) 2023/1113 (TFR)**, and **Law 10/2010 (Spain)**.

---

## 1. Exposure Classification (Direct vs. Indirect)

To avoid false positives and calibrate investigative effort, on-chain exposure is segmented by **hop distance** and **interaction type**:

| Exposure Type | Definition | Typical KYT Treatment |
| :--- | :--- | :--- |
| **Direct Exposure (1-Hop)** | Immediate transaction between the target address and an identified illicit/high-risk entity (e.g., OFAC-sanctioned address, active mixer contract). | 🔴 **Severe / Immediate Escalation:** Triggers automatic EDD, potential asset freeze, and STR evaluation. |
| **Indirect Exposure (2–3 Hops)** | Funds originating from or passing through intermediate unhosted wallets before reaching the target. | 🟠 **High / Medium (Contextual):** Requires source-of-funds (SoF) tracing and volume proportionality analysis. |
| **Distant Exposure (4+ Hops)** | Historical taint diluted across multiple legitimate counterparties or liquidity pools. | 🟢 **Low / Noise:** Generally dismissed unless specific peel-chain or structuring patterns are detected. |

---

## 2. Typology Risk Matrix

| Risk Category | Examples / Indicators | Baseline Severity |
| :--- | :--- | :--- |
| **Sanctions & Terrorism Financing** | OFAC SDN listed addresses, sanctioned jurisdictions, designated cyber-groups (e.g., Lazarus). | 🔴 **Critical (10/10)** |
| **Obfuscation & Privacy Protocols** | Mixers (e.g., Tornado Cash), unverified cross-chain bridges used immediately post-exploit, coinjoins with illicit inputs. | 🔴 **High (8/10)** |
| **Illicit Marketplaces & Fraud** | Darknet markets, ransomware wallets, confirmed phishing/rug-pull drainers. | 🔴 **High (8.5/10)** |
| **High-Risk Exchanges (No-KYC)** | Nested services, non-compliant P2P desks, or CASPs operating without Travel Rule / AML controls. | 🟠 **Medium-High (6.5/10)** |
| **Unhosted / Self-Hosted Wallets** | Direct deposits/withdrawals > EUR 1,000 lacking cryptographic ownership verification (TFR). | 🟡 **Medium (5/10)** |

---

## 3. Alert Triage & False Positive Reduction Rules

An alert is **downgraded or closed** as a false positive only when documented evidence confirms:

1. **Dusting Attacks:** Unsolicited micro-transactions sent from flagged addresses to unrelated wallets to pollute transaction history.
2. **Coincidental Pool Mixing:** Indirect exposure resulting solely from standard DEX/AMM liquidity pool routing without behavioral links to the illicit actor.
3. **Verified Commercial Counterparty:** Confirmed attribution of an intermediate wallet to a regulated, KYC-compliant VASP/CASP.

---

## 4. Scoring Application

How the two dimensions interact: **typology sets the ceiling, hop distance sets the discount.**

```mermaid
flowchart TD
    A["Alert received"] --> B{"Typology identified?"}
    B -->|No| C["Unclassified<br/>→ Not closeable without analysis"]
    B -->|Yes| D["Baseline severity<br/>(from matrix §2)"]
    D --> E{"Hop distance"}
    E -->|1 hop| F["Apply at baseline<br/>(no discount)"]
    E -->|2–3 hops| G["Contextual score<br/>requires SoF evidence"]
    E -->|4+ hops| H["Diluted — dismissible<br/>unless patterns detected"]
    F --> I["Document and escalate"]
    G --> J{"SoF explained?"}
    J -->|Yes| K["Recalibrate downward<br/>with rationale"]
    J -->|No| I
    H --> L["Close as false positive<br/>with evidence pointer"]
    C --> I
```

<!-- TODO: Insertar regla de decaimiento numérica por salto (hop-decay) -->

> [!IMPORTANT]
> A score is not a verdict. Two identical scores can lead to different decisions if the
> evidentiary quality behind them differs — and that difference must appear in the record.

<!-- TODO: Insertar ejemplos trabajados de scoring con y sin evidencia -->

---

## 5. Limitations

- **Attribution is probabilistic.** Cluster heuristics produce false positives by design; no cluster is a fact without external corroboration.
- **Sanctions lists change after the fact.** An address clean at transaction time may be designated years later; retrospectivity must be handled explicitly.
- **Cross-chain visibility is partial.** Bridge and L2 hops break the trace, and "no data" is not "no exposure".

<!-- TODO: Insertar análisis de limitaciones por proveedor de analítica (Chainalysis, Elliptic, TRM) -->

---

## 6. Related Documents

- [`../README.md`](../README.md) — lab overview and workflow
- [`../templates/forensic-report-template.md`](../templates/forensic-report-template.md) — report structure
- [`../reports/case-01-osint-trace/`](../reports/case-01-osint-trace/) — applied case
