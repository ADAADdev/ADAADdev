# Security Policy — Innovative AI LLC / ADAAD

## Scope

This security policy applies to all code, configurations, agent definitions,
governance schemas, and infrastructure specifications in the `ADAADdev/ADAADdev`
repository and all downstream ADAAD deployments.

## Supported Versions

| Version | Supported |
|---|---|
| `main` (latest) | ✅ Active security coverage |
| `release/*` (current) | ✅ Active security coverage |
| All prior versions | ❌ No security support |

## Reporting a Vulnerability

**DO NOT open a public GitHub Issue for security vulnerabilities.**

All security vulnerabilities must be reported confidentially to:

**Email:** security@innovativeai.llc
**Subject line:** `[ADAAD SECURITY] — Brief description`
**Response SLA:** 48 hours for acknowledgment, 7 days for initial assessment

### What to Include

- Description of the vulnerability and affected component
- Reproduction steps or proof-of-concept (if safe to share)
- Potential impact assessment
- Your contact information for follow-up

## Disclosure Policy

Innovative AI LLC follows a **90-day coordinated disclosure** policy.
Upon receiving a valid report:

1. Acknowledgment within 48 hours
2. Severity classification within 7 days (using CVSS 3.1)
3. Patch development and internal testing
4. Coordinated public disclosure after patch deployment
5. Credit to reporter (unless anonymity requested)

## Security Governance

All security-relevant changes in this repository are subject to:

- Mandatory security review by a CODEOWNER
- CI/CD governance gate (secret scanning, dependency audit)
- Ledger event emission on merge
- Forensic bundle creation for any security-classified incident

## Prohibited Actions

The following constitute security policy violations regardless of intent:

- Committing credentials, API keys, or private keys to any branch
- Bypassing CI/CD governance gate checks
- Direct push to `main` without PR and review
- Agent scope escalation without policy approval and secondary sign-off
