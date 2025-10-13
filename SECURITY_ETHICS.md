# Security & Ethics Policy

## Core Principles

1. **Consent-First**: Explicit consent required for all operations
2. **Sandboxed**: Red team agents isolated in containers
3. **Local-First**: Default offline operation
4. **GDPR Compliant**: 72-hour breach notification
5. **Auditable**: Encrypted logs and blockchain trails

## Consent Requirements

Operations require consent via:
- CLI flag: `--consent`
- Environment: `export LUMEN_CONSENT=true`

## Sandboxing Policy

Red team agents MUST:
- Operate in RestrictedPython environments
- Run in isolated Docker containers
- Have no host network access
- Use synthetic targets only

## Data Handling

- Audit logs: AES-256 encrypted
- Credentials: Never in code or logs
- PII: Anonymized before storage
- Retention: 90-day default

## Prohibited Actions

Never:
- Scan without authorization
- Exploit production systems
- Exfiltrate real data
- Persist malicious code

## Contact

Security issues: security@bossxinnovations.com
