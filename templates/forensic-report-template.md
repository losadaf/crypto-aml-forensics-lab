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

## 4. Exposure Assessment

| Dimension | Assessment | Evidence pointer |
| :--- | :--- | :--- |
| **Typology** | `[from RBA matrix §2]` | `[—]` |
| **Hop distance** | `[1 / 2–3 / 4+]` | `[—]` |
| **Direct exposure** | `[% of funds]` | `[—]` |
| **Indirect exposure** | `[% of funds]` | `[—]` |
| **Adjusted score** | `[0–10]` | `[see methodology]` |

<!-- TODO: Insertar tabla de cálculo con porcentajes de exposición -->

---

## 5. Investigative Steps Performed

| # | Step | Tool / Source | Outcome |
| :--- | :--- | :--- | :--- |
| 1 | `[—]` | `[—]` | `[—]` |

<!-- TODO: Insertar secuencia de investigación de referencia -->

---

## 6. False Positive Consideration

<!-- TODO: Insertar análisis de las 3 reglas de descarte (dusting, pool mixing, verified counterparty) -->

> [!NOTE]
> A case closed as false positive must state **which** rule applies and **what evidence**
> supports it. "No se encontró nada" is not a closing rationale.

---

## 7. Limitations

- Data sources used and their coverage
- Cross-chain or L2 blind spots
- Attribution confidence level

<!-- TODO: Insertar limitaciones específicas del caso -->

---

## 8. Recommended Action

| Option | Criteria met | Selected |
| :--- | :--- | :--- |
| **Close — false positive** | §6 rule satisfied | `[ ]` |
| **Monitor** | Low / medium exposure | `[ ]` |
| **EDD — enhanced due diligence** | Indirect or unverified exposure | `[ ]` |
| **Escalate to MLRO** | High / critical exposure | `[ ]` |
| **STR / Comunicación por Indicio** | Suspicion of illicit origin | `[ ]` |

---

## 9. Approval & Sign-Off

| Role | Name | Date | Signature |
| :--- | :--- | :--- | :--- |
| Analyst | `[—]` | `[—]` | `[—]` |
| MLRO / Compliance Officer | `[—]` | `[—]` | `[—]` |

---

## 10. References

<!-- TODO: Insertar referencias públicas consultadas -->

---

*Part of the [Crypto AML Forensics Lab](../README.md) · methodology: [RBA & KYT framework](../methodology/rba-kyt-framework.md)*
