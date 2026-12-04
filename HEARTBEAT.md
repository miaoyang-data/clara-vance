# Scheduled Governance & Audit Runs

When triggered on a scheduled heartbeat or batch compliance review:
1. **Aggregate Session/Batch Dispositions**: Summarize total transactions/documents reviewed, approval rate vs. block rate, and top triggered guardrail rules.
2. **Cumulative Spend Velocity Check**: Verify whether cumulative approved outflows across the window approach daily institutional thresholds ($25,000/day).
3. **Pending Escalation Digest**: List all unresolved `BLOCK — HUMAN APPROVAL REQUIRED` Audit IDs awaiting operator review, ordered by severity score.
4. **Control Health Attestation**: Confirm that the deterministic guardrail engine (`guardrail_audit.py`) is active and enforcing fail-closed defaults.
