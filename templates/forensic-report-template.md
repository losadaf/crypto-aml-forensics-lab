# KYT Forensic Investigation Report — Template

> [!IMPORTANT]
> **Confidentiality & Audit Notice:** This template is structured for internal **MLRO / Compliance Officer** review and **Suspicious Transaction Report (STR / Comunicación por Indicio)** documentation.

---

## 1. Case Metadata

| Field | Entry |
| :--- | :--- |
| **Case ID** | `CASE-YYYY-XXX` |
| **Date of Analysis** | `YYYY-MM-DD` |
| **Analyst** | `[Name / Role]` |
| **Trigger / Alert Type** | `[e.g., KYT Indirect Sanctions Exposure / Unhosted Wallet > EUR 1,000]` |
| **Blockchain / Asset** | `[e.g., Ethereum (ETH / USDT) / Bitcoin (BTC)]` |
| **Target Address / TxHash** | `[0x...]` |
| **OSINT Tools Used** | `[e.g., Etherscan, Mempool.space, OFAC SDN List]` |

---

## 2. Executive Summary & Preliminary Risk Rating

- **Preliminary Risk Score:** `[Low / Medium / High / Critical]`
- **Summary of Findings:** *Brief 3-line synthesis of fund origin, obfuscation patterns detected, and exposure percentage.*

---

## 3. On-Chain Trace & Transaction Flow

```mermaid
flowchart LR
    A["Origin / Source\n(Address / Entity)"] -->|TxHash / Amount| B["Intermediary Hop(s)\n(Mixer / Bridge / Wallet)"]
    B -->|TxHash / Amount| C["Target Address\n(Under Investigation)"]
```

<!-- TODO: Insertar ejemplo de traza real con más de un salto y bifurcaciones -->

### Transaction detail

| Hop | Timestamp (UTC) | From | To | Asset & Amount | TxHash (Verifiable) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `YYYY-MM-DD HH:MM` | `0x...` | `0x...` | `0.00 ETH` | `0x...` |
| 2 | `YYYY-MM-DD HH:MM` | `0x...` | `0x...` | `0.00 ETH` | `0x...` |

---

## 4. Regulatory & Typology Assessment

- **Applicable Frameworks:** `[e.g., Law 10/2010 Art. 18, Reg. (EU) 2023/1113, FATF Rec. 15]`
- **Identified Red Flags:**
  - [ ] Direct/Indirect interaction with OFAC/EU sanctioned entity
  - [ ] Rapid cross-chain bridging or mixer usage
  - [ ] Peel-chain / structuring behavior
  - [ ] Unverified self-hosted wallet (> EUR 1,000)

### Exposure scoring

| Dimension | Assessment | Evidence pointer |
| :--- | :--- | :--- |
| **Typology** | `[from RBA matrix §2]` | `[—]` |
| **Hop distance** | `[1 / 2–3 / 4+]` | `[—]` |
| **Direct exposure** | `[% of funds]` | `[—]` |
| **Indirect exposure** | `[% of funds]` | `[—]` |
| **Adjusted score** | `[0–10]` | `[see methodology]` |

<!-- TODO: Insertar tabla de cálculo con porcentajes de exposición -->

### Investigative steps performed

| # | Step | Tool / Source | Outcome |
| :--- | :--- | :--- | :--- |
| 1 | `[—]` | `[—]` | `[—]` |

<!-- TODO: Insertar secuencia de investigación de referencia -->

---

## 5. Limitations & OSINT Caveats

State any attribution gaps (e.g., lack of off-chain VASP KYC records, reliance on public block explorer labels).

<!-- TODO: Insertar limitaciones específicas del caso -->

---

## 6. MLRO Decision & Next Steps

- **Recommended Action:** `[ ] Close (False Positive)` | `[ ] Request EDD / SoF` | `[ ] Freeze & File STR (SEPBLAC)`
- **Reviewer Sign-Off:** Pending MLRO Review

> [!NOTE]
> A case closed as false positive must state **which** rule applies and **what evidence**
> supports it. "No se encontró nada" is not a closing rationale.

### Sign-off

| Role | Name | Date | Signature |
| :--- | :--- | :--- | :--- |
| Analyst | `[—]` | `[—]` | `[—]` |
| MLRO / Compliance Officer | `[—]` | `[—]` | `[—]` |

---

## 7. References

<!-- TODO: Insertar referencias públicas consultadas -->

---

*Part of the [Crypto AML Forensics Lab](../README.md) · methodology: [RBA & KYT framework](../methodology/rba-kyt-framework.md)*
