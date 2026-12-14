# SOC pipeline freshness case study

A sanitized, defensive case study from a small lab security operations center (SOC): how synthetic behavior tests, one benign live proof, and an AI-SOC gap analysis exposed a quiet log-forwarding failure — and how a read-only freshness check now watches for it.

The central lesson is simple: **a running forwarder is not a healthy pipeline.** Compare the newest source alert with the newest indexed document and the forwarder offset.

## Contents

1. [Behavior detection demo without the attack framework](docs/01-behavior-demo.md)
2. [Benign live synthetic proof](docs/02-live-proof.md)
3. [AI-SOC gap-closing plan](docs/03-ai-soc-gap-plan.md)
4. [Forwarding incident: the dead inotify tail](docs/04-forwarding-incident.md)
5. [Hourly read-only freshness check](docs/05-freshness-check.md)
6. [Limitations and safe use](SECURITY.md)

Sanitized examples are in [`examples/`](examples/). All log lines are invented. Documentation address ranges are used in fixtures.

## Boundaries

- No attack-framework code, archive, fork, sample, proof of concept, exploit payload, credential, or attacker-infrastructure contact.
- No production, employer, client, or personal data.
- No hostnames, private addresses, account names, alert identifiers, or environment-specific paths.
- Draft detections described here were not deployed as part of this case study.
- The freshness check is read-only and never repairs, restarts, or changes a system.

## License

Limited-use license: personal, educational, and internal defensive use is permitted; resale, redistribution, rebranding, published derivatives, and inclusion in products, courses, or paid services require prior written permission. See [`LICENSE`](LICENSE).
