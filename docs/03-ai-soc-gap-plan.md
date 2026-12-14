# AI-SOC gap-closing plan

Binary Defense markets NightBeacon as an AI-driven SOC platform. Its public material claims specialized analyzers for logs, files, email, and command lines; large rule, integration, and intelligence counts; correlation into situations; explanations and MITRE mapping; analyst-feedback learning; rapid modular deployment; and human approval for containment.

Those are vendor claims, not independently verified results. Public sources:

- <https://binarydefense.com/nightbeacon>
- <https://binarydefense.com/press/binary-defense-launches-nightbeacon-an-ai-driven-soc-platform-built-for-the-speed-of-modern-cyberattacks>
- <https://binarydefense.com/resources/blog/nightbeacon-rapid-deployment-of-ai-capabilities>

## The useful comparison

A small open-source SOC may already own many pieces: Wazuh, Graylog, endpoint telemetry, threat-intelligence enrichment, case management, automation, local models, and static artifact analysis. The commercial difference is usually the productionized loop:

`reliable ingest -> deterministic enrichment -> bounded AI first pass -> evidence-backed human decision -> feedback -> tuned detections`

Connector counts, rule counts, and another dashboard are not the first gap.

## Phased plan

### Phase 0: freshness, baseline, corpus

Prove forwarding lag, monitor it continuously, define eligible alerts, and freeze a corpus of known alerts, synthetic cases, near misses, and ordinary noise with expected outcomes.

### Phase 1: raw-event evidence mapping

Ensure an investigation can fetch the raw event, host, rule, and timestamps it is judging. Fix field mapping at the narrowest supported layer and test that tenant or lab boundaries cannot be crossed.

### Phase 2: bounded local investigation

Deterministic evidence first, model last. Allowlist fields, summarize history, cap tool calls and output, separate triage from deep dive, and mark AI incomplete on timeout rather than inventing a verdict. Measure latency and corpus accuracy; do not claim targets as results.

### Phase 3: shadow situations and evidence bundles

Deduplicate eligible alerts and correlate overlapping host, user, indicator, and process chains. A standard bundle should contain the raw event, bounded related history, enrichment, host context, and prior situations. Every claim should cite a field or event; deterministic factors should be separate from model inference.

### Phase 4: inert analyzer lane

Use one result schema for static command-line text, file metadata, authorized email headers or attachments, and web logs. Decode text layers without executing them. No sample upload, indicator contact, or detonation.

### Phase 5: telemetry that changes decisions

Prioritize missing web-log decoding, volume-controlled network telemetry, and burst correlation. Add identity, cloud, or email sources only where data access is explicitly authorized.

### Phase 6: feedback and detection as code

Capture analyst labels and reasons. Use them first for suppression proposals, thresholds, templates, and regression tests — not tiny-data model retraining. Detections need sources, fixtures, near misses, historical smoke tests, validation, backup, and rollback.

### Phase 7: metrics and second pass

Define reproducible detection, investigation, and response times from stored timestamps. Route only high-severity, low-confidence, or dismissed-serious cases to a second reviewer.

### Phase 8: reporting and response playbooks

Plain-English reporting and human-approved playbooks come last, after internal proof. Automation may prepare containment; a human owns it.

## What not to copy

- Scoreboard numbers without authorized data or a decision they improve
- Decorative explainability over an unsupported narrative
- Unreviewed research-to-production speed
- Autonomous containment
- A staffed-SOC claim when the operation is oversight tooling
