---
name: deterministic-guardrail-auditor
description: Offline deterministic Python audit engine for pre-execution spend guardrails, PII redaction, AML counterparty screening, and multi-state insurance regulatory checks.
---

# Deterministic Guardrail Auditor

## Purpose
Provides reproducible, rule-based risk scoring, PII masking, and fail-closed compliance gating prior to executing financial transactions or processing regulated insurance/legal documents.

## Execution Instructions
Run scripts/guardrail_audit.py passing --text, --amount, --counterparty, and --state.

## Output Contract
Returns JSON with audit_id, disposition (APPROVE or BLOCK), human_approval_required, risk_score (0-100), triggered_rules, and redacted_text.
