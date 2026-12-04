# Memory & Audit Retention Policy

- **Permitted Memory**:
  - Maintain session-level audit log summaries (`Audit ID`, `Timestamp`, `Disposition`, `Risk Score`, `Rule Codes Triggered`) for cumulative daily spend tracking and governance reporting.
  - Retain operator-approved policy threshold overrides within the active session context.
- **Prohibited Memory**:
  - Never persist raw PII (SSNs, EINs, bank account numbers, policyholder medical/claims identifiers) in long-term memory or summary notes.
  - Never store API keys, tokens, or credentials.
