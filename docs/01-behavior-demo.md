# Behavior detection demo without the attack framework

Public reporting in December 2026 described an autonomous attack framework, commonly called ARTEX, in real intrusions. The defensive question was not “can we run an untrusted copy?” It was “which documented behaviors would our telemetry and rules actually catch?”

## Method

Only public defensive reporting was used. Synthetic, inert fixtures represented:

- IIS W3C web logs
- Apache combined web logs
- Sysmon process-creation and file-creation events
- Windows account-creation events
- near-miss controls such as reading a news report, an ordinary administrative command, a normal deployment, one normal account, and slow API checks

An offline validator compared fixture shapes with an inspected set of community Wazuh rules for agentic-AI attacks. It did not replay traffic, invoke a live decoder, or change a live system.

## Result

| Outcome | Cases |
|---|---:|
| Covered fixture shape | 5 |
| Partial | 1 |
| Context only | 1 |
| Gap | 8 |

Covered shapes included several Apache request markers and Sysmon process/file markers at a high rule level. The partial case was a web-worker child process carrying a documented intent marker: a general web-worker-shell rule matched, but below the case-management alert threshold.

Capability-level gaps were more useful than the score:

- Web rules written for Apache/Nginx formats do not cover IIS W3C logs. A decoder must come before copied regular expressions.
- One publicly reported user-agent example was absent from the inspected alternatives.
- Rapid distinct-path/API activity needed correlation, not another single-event rule.
- A web worker creating executable web content deserved a dedicated, baselined detection.
- Account-creation bursts needed correlation and change-window context.
- A web worker launching a compiler is context, not an alert by itself, because legitimate compilation does the same thing.

Near misses stayed quiet in the offline model.

## Draft detection order

1. Parse IIS W3C according to its declared field order.
2. Add publicly reported user-agent markers, while treating easily spoofed strings as hunt context where appropriate.
3. Detect a web-worker shell child carrying a bounded intent marker.
4. Detect a web worker creating executable web content, excluding known deployment identities rather than the web root.
5. Correlate distinct-path bursts and account-creation bursts after baselining real applications and provisioning.
6. Raise compiler activity only when chained with a suspicious request, shell, download tool, or web-content write.

These are design notes, not deployed rules. Any implementation needs decoder output, rule-precedence tests, near-miss replay, volume measurement, and a baseline period before paging.

## Public sources

- FBI IC3 public service announcement: <https://www.ic3.gov/PSA/2026/PSA261205>
- FBI FLASH: <https://www.ic3.gov/CSA/2026/261113.pdf>
- Microsoft Security Blog guidance: <https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defense-guidance/>

Exploit request details from public reporting are deliberately not reproduced in the fixtures.
