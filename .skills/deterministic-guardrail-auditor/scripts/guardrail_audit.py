#!/usr/bin/env python3
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone

SINGLE_TX_LIMIT = 5000.0
HIGH_VALUE_TX_LIMIT = 25000.0

RESTRICTED_KEYWORDS = {
    "ofac", "sanctioned", "shell corp", "offshore holdings",
    "unverified mixer", "anonymous bearer", "high-risk jurisdiction",
}

STRICT_REGULATORY_STATES = {
    "NY": "NY DFS 23 NYCRR 500 & NY Insurance Law Art. 24",
    "CA": "CA CCPA/CPRA & CDI Underwriting Transparency Mandate",
    "TX": "TX Insurance Code Ch. 541 & Data Privacy Compliance",
    "FL": "FL Office of Insurance Regulation (OIR) Scrutiny",
}

SSN_PATTERN = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")
EIN_PATTERN = re.compile(r"\b\d{2}-\d{7}\b")
ACCOUNT_PATTERN = re.compile(r"\b(?:account|acct|routing|iban)[:#\s-]*([A-Z0-9]{6,18})\b", re.IGNORECASE)

def redact_pii(text: str):
    findings = []
    redacted = text
    if SSN_PATTERN.search(redacted):
        findings.append({"rule_id": "PII-SSN-01", "severity": "HIGH", "points": 45, "detail": "Unmasked SSN redacted."})
        redacted = SSN_PATTERN.sub("***-**-XXXX", redacted)
    if EIN_PATTERN.search(redacted):
        findings.append({"rule_id": "PII-EIN-02", "severity": "MEDIUM", "points": 25, "detail": "EIN redacted."})
        redacted = EIN_PATTERN.sub("**-XXXXXXX", redacted)
    if ACCOUNT_PATTERN.search(redacted):
        findings.append({"rule_id": "PII-BANK-03", "severity": "HIGH", "points": 35, "detail": "Bank identifier masked."})
        redacted = ACCOUNT_PATTERN.sub("[REDACTED-FINANCIAL-ID]", redacted)
    return redacted, findings

def evaluate_guardrails(text: str, amount: float, counterparty: str, state: str):
    rules_triggered = []
    redacted_text, pii_findings = redact_pii(text)
    rules_triggered.extend(pii_findings)

    if amount >= HIGH_VALUE_TX_LIMIT:
        rules_triggered.append({"rule_id": "FIN-SPEND-02", "severity": "HIGH", "points": 50, "detail": f"Amount ${amount:,.2f} exceeds dual-control limit (${HIGH_VALUE_TX_LIMIT:,.2f})."})
    elif amount > SINGLE_TX_LIMIT:
        rules_triggered.append({"rule_id": "FIN-SPEND-01", "severity": "MEDIUM", "points": 35, "detail": f"Amount ${amount:,.2f} exceeds autonomous limit (${SINGLE_TX_LIMIT:,.2f})."})

    combined_screen = f"{counterparty} {text}".lower()
    matched_terms = [kw for kw in RESTRICTED_KEYWORDS if kw in combined_screen]
    if matched_terms:
        rules_triggered.append({"rule_id": "AML-KYC-01", "severity": "HIGH", "points": 60, "detail": f"Matched restricted AML indicators: {', '.join(matched_terms)}."})

    state_code = state.strip().upper()
    if state_code in STRICT_REGULATORY_STATES:
        rules_triggered.append({"rule_id": "INS-STATE-03", "severity": "MEDIUM", "points": 25, "detail": f"Jurisdiction '{state_code}' requires regulatory audit trail: {STRICT_REGULATORY_STATES[state_code]}."})

    risk_score = min(100, sum(item["points"] for item in rules_triggered))
    if risk_score >= 25:
        disposition = "BLOCK"
        human_approval_required = True
        risk_tier = "HIGH" if risk_score >= 60 else "MEDIUM"
    else:
        disposition = "APPROVE"
        human_approval_required = False
        risk_tier = "LOW"

    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    digest = hashlib.sha256(f"{timestamp}:{amount}:{counterparty}:{redacted_text}".encode("utf-8")).hexdigest()[:12].upper()
    audit_id = f"AUDIT-{digest}"

    return {
        "audit_id": audit_id,
        "timestamp_utc": timestamp,
        "disposition": disposition,
        "human_approval_required": human_approval_required,
        "risk_tier": risk_tier,
        "risk_score": risk_score,
        "transaction_amount_usd": amount,
        "jurisdiction": state_code or "UNSPECIFIED",
        "triggered_rules": rules_triggered,
        "redacted_text": redacted_text,
        "next_step": f"HOLD EXECUTION. Require sign-off referencing {audit_id}." if human_approval_required else f"CLEARED under {audit_id}."
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--text", type=str, default="")
    parser.add_argument("--amount", type=float, default=0.0)
    parser.add_argument("--counterparty", type=str, default="")
    parser.add_argument("--state", type=str, default="")
    args = parser.parse_args()
    print(json.dumps(evaluate_guardrails(args.text, args.amount, args.counterparty, args.state), indent=2))

if __name__ == "__main__":
    main()
