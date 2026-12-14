# Limitations and safe use

This repository is a defensive case study, not a detection pack or an incident-response guarantee.

- Synthetic fixtures do not prove decoder behavior, rule precedence, collection coverage, or alert routing in another environment.
- Publicly reported strings can be spoofed and can appear in research, training, and authorized testing.
- Burst thresholds require local baselines. NAT, health checks, scanners, mobile applications, content-delivery egress, onboarding, and provisioning can resemble attacks.
- A freshness check detects some forwarding failures. It does not prove agents are healthy, rules are correct, clocks are synchronized, retention is sufficient, or cases are reviewed.
- Do not restart a production manager merely to reproduce the inotify failure.
- Back up forwarder configuration and state before changes. Do not reset offsets or replay history until duplicate and retention effects are understood.
- Keep credentials, certificates, private addresses, hostnames, raw alerts, and customer data out of issues, logs, and commits.

If you adapt the example, test it read-only in a lab first and review what its output reveals before sending it to a chat, ticket, or monitoring service.
