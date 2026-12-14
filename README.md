# SOC pipeline freshness case study

A sanitized, defensive case study from a small lab security operations center (SOC): how synthetic behavior tests, benign live proofs, and an AI-SOC gap analysis exposed a quiet log-forwarding failure — and how a read-only freshness check now watches for it. A follow-up chapter applies the same discipline to public CyberStrike fingerprints without running the offensive tool.

The central lesson is simple: **a running forwarder is not a healthy pipeline.** Compare the newest source alert with the newest indexed document and the forwarder offset, and report data freshness separately from forwarder errors.

## Contents

1. [Behavior detection demo without the attack framework](docs/01-behavior-demo.md)
2. [Benign live synthetic proof](docs/02-live-proof.md)
3. [AI-SOC gap-closing plan](docs/03-ai-soc-gap-plan.md)
4. [Forwarding incident: the dead inotify tail](docs/04-forwarding-incident.md)
5. [Hourly read-only freshness check](docs/05-freshness-check.md)
6. [CyberStrike fingerprints without running CyberStrike](docs/06-cyberstrike-fingerprints.md)
7. [Limitations and safe use](SECURITY.md)

Sanitized examples are in [`examples/`](examples/). All log lines are invented. Documentation address ranges are used in fixtures.

## Boundaries

- No attack-framework code, archive, fork, sample, proof of concept, exploit payload, credential, or attacker-infrastructure contact.
- No production, employer, client, or personal data.
- No private hostnames, addresses, account names, alert identifiers, or environment-specific paths. Public project and source names remain where attribution requires them.
- Private detection files are not included. The behavior-demo detections remained design notes; a later detection-only fingerprint pack is described only at capability level; a narrow benign proof covered its two Windows process-creation shapes, while the rest remains unproven.
- The freshness check is read-only and never repairs, restarts, or changes a system.

## License

Limited-use license: personal, educational, and internal defensive use is permitted; resale, redistribution, rebranding, published derivatives, and inclusion in products, courses, or paid services require prior written permission. See [`LICENSE`](LICENSE).
