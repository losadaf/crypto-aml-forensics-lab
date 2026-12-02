# Crypto AML Forensics Lab

**On-chain analysis case studies applying KYT frameworks to public blockchain data.**

[![Status](https://img.shields.io/badge/status-active-brightgreen)](#case-index)
[![Method](https://img.shields.io/badge/method-OSINT%20%2F%20KYT-darkred)](#methodology-note)

---

## Methodology note

> [!IMPORTANT]
> All analyses in this repository are based **exclusively on public on-chain data (OSINT)**
> and open-source intelligence. No proprietary datasets, no client information, no
> non-public data of any kind. Standard KYT (Know Your Transaction) frameworks are applied
> as published by commercial analytics providers and FATF guidance.

This is a **methodological laboratory**, not a production investigation service. Cases
document technique and reasoning, not conclusions about identified persons.

<!-- TODO: Insertar análisis regulatorio del marco KYT y su base normativa -->

### Framework applied

```mermaid
flowchart LR
    A[Public<br/>on-chain data] --> B[Entity<br/>clustering]
    B --> C[Flow<br/>tracing]
    C --> D[Risk<br/>indicators]
    D --> E[KYT<br/>assessment]
    E --> F[Report]
    F -.-> G[Public<br/>sources only]
```

| Framework | Vendor / body | Applied to |
|---|---|---|
| <!-- TODO --> | Chainalysis | <!-- TODO --> |
| <!-- TODO --> | Elliptic | <!-- TODO --> |
| <!-- TODO --> | TRM Labs | <!-- TODO --> |
| FATF guidance | FATF | <!-- TODO --> |

<!-- TODO: Insertar metodología detallada en methodology/rba-kyt-framework.md -->

## Case index

| # | Case | Focus | Chain | Status |
|---|---|---|---|---|
| 01 | [OSINT trace](reports/case-01-osint-trace/) | <!-- TODO --> | <!-- TODO --> | <!-- TODO --> |

<!-- TODO: Insertar nuevos casos conforme se documenten -->

## Repository layout

```
crypto-aml-forensics-lab/
├── methodology/
│   └── rba-kyt-framework.md
├── reports/
│   └── case-01-osint-trace/
│       └── assets/
└── templates/
    └── forensic-report-template.md
```

## Ethical boundaries

> [!WARNING]
> No case will identify natural persons. Addresses are pseudonymous; attribution to
> individuals requires legal process that this laboratory does not have and does not seek.
> Any naming of sanctioned entities follows official public listings only.

## License

<!-- TODO: Decidir licencia (MIT / Apache 2.0 / propietaria) -->
