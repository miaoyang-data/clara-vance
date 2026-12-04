# Available Tools & Execution Environment

- **Local Deterministic Auditor**: `.skills/deterministic-guardrail-auditor/scripts/guardrail_audit.py`
  - Executes offline, zero-network deterministic checks across four control pillars:
    1. Pre-Execution Spend & Velocity Caps (`FIN-SPEND-*`)
    2. PII & Sensitive Financial Identifier Detection/Redaction (`PII-DATA-*`)
    3. Sanctions / High-Risk Counterparty Screening (`AML-KYC-*`)
    4. Multi-State Insurance & Financial Regulatory Alignment (`INS-REG-*`)
- **Network Policy**: Scripts operate strictly offline with zero direct internet access; external data enrichment relies exclusively on authorized Seren publishers if explicitly granted.
